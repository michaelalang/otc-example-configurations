# UC-OTEL-03 — Web access log normalization

Section guidance: [../../../docs/EXERCISE_FORMAT.md](../../../docs/EXERCISE_FORMAT.md)

## Summary

Collect Apache and Nginx container access logs with the `file_log` receiver, normalize them to a common set of HTTP semantic-convention attributes, and export via `otlp_http` to LokiStack (with debug as a local fallback).

## Feature

DaemonSet collector using `file_log` (include `/var/log/pods/normalization_*`), OTTL `transform` processors (`ExtractGrokPatterns` for combined and custom Apache/Nginx formats), `filter` to drop non-HTTP lines, and `otlp_http` to the LokiStack application OTLP endpoint with `bearertokenauth`.

## Problem

Apache and Nginx emit different access-log formats (combined CLF vs custom key-value). Without normalization, log backends cannot filter on `http.request.method`, `url.path`, or `client.address` across both stacks, and shipping raw lines to LokiStack is noisy and hard to query.

## Use case

A platform team runs mixed httpd and nginx frontends on OpenShift. They want one collector DaemonSet that tails pod logs in the `normalization` namespace, maps both combined and custom formats onto the same HTTP attributes, tags `openshift.log.type=application`, and writes OTLP to LokiStack.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Cluster admin to create the `otel-clusterlogs-collector-scc` SCC and ClusterRoleBindings
- Pull access to `registry.access.redhat.com` for httpd/nginx sample images
- Optional: LokiStack in `openshift-logging` with ClusterRole `cluster-logging-write-application-logs` (debug exporter still works without Loki)

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | normalization | normalization |
| OpenTelemetryCollector | otel (DaemonSet) | normalization |
| SecurityContextConstraints | otel-clusterlogs-collector-scc | cluster |
| ClusterRole | normalization-collector-read-k8sattributes | cluster |
| ClusterRoleBinding | normalization-write-application-logs | cluster |
| ClusterRoleBinding | normalization-collector-read-k8sattributes | cluster |
| RoleBinding | system:openshift:scc:otel-clusterlogs-collector-scc | normalization |
| Deployment | apache, apache2, nginx, nginx2 | normalization |
| Service | apache, nginx | normalization |
| Route | apache, nginx | normalization |
| ConfigMap | apache-custom, apache-custom2, htpasswd, nginx-config, nginx-config2, nginx-htpasswd | normalization |

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.12/UC-OTEL-03
oc -n normalization wait --for=condition=Available deployment/apache --timeout=300s
oc -n normalization wait --for=condition=Available deployment/nginx --timeout=300s
oc -n normalization rollout status daemonset/otel-collector --timeout=300s
```

### Generate access logs

```bash
APACHE_URL=$(oc -n normalization get route apache -o jsonpath='https://{.spec.host}')
NGINX_URL=$(oc -n normalization get route nginx -o jsonpath='https://{.spec.host}')
curl -k "${APACHE_URL}/"
curl -k "${NGINX_URL}/"
```

Both apps enable HTTP basic auth (user `test` in the htpasswd ConfigMaps). Unauthenticated requests still emit access logs, which is enough to verify normalization.

### Verification

```bash
oc -n normalization logs daemonset/otel-collector --tail=200 | grep -E 'http.request.method|url.path|client.address|openshift.log.type'

oc -n normalization logs daemonset/otel-collector --tail=200 | grep -E 'Body:'
```

Optional LokiStack check (when the gateway is installed):

```bash
oc -n openshift-logging logs -l app.kubernetes.io/name=lokistack-gateway --tail=50
```

## Expected outcomes

- Combined Apache/Nginx logs and custom `[HTTPD]` / `[NGINX]` lines parse to the same attribute set: `client.address`, `http.request.method`, `url.path`, `http.response.status_code`, `http.response.body.size`, `user_agent.original`
- Records that lack `http.request.method` are dropped by `filter/weblogs`
- Remaining logs carry `openshift.log.type=application` from `transform/clf`
- `otlp_http/lokistack/application` uses service-account bearer token and cluster CA

## Acceptance criteria

- [ ] DaemonSet collector mounts `/var/log/pods` with the cluster-logs SCC
- [ ] Apache and Nginx sample apps are reachable via Routes
- [ ] Debug logs show normalized HTTP semantic-convention attributes
- [ ] Collector config uses `file_log` and `otlp_http` (not `filelog` / `otlphttp`)
- [ ] Optional: logs appear in the LokiStack application tenant

## Cleanup

```bash
oc delete -k labs/new-features-3.12/UC-OTEL-03
```

## References

- [File log receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/filelogreceiver)
- [OTLP HTTP exporter](https://github.com/open-telemetry/opentelemetry-collector/tree/main/exporter/otlphttpexporter)
- OpenTelemetry HTTP semantic conventions for logs

## Related exercises

- [LAB-L1](../../ottl/README.md) — OTTL attribute transforms
- [LAB-L8](../../tekton-pipelines/README.md) — `file_log` pipeline logs to LokiStack
- [UC-OTEL-01](../UC-OTEL-01/README.md) — syslog ingest and body standardization
- [UC-OTEL-04](../UC-OTEL-04/README.md) — `file_log` DaemonSet, count connector, Prometheus buckets
