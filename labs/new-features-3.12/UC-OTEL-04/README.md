# UC-OTEL-04 — CRI-O log message size metrics

Section guidance: [../../../docs/EXERCISE_FORMAT.md](../../../docs/EXERCISE_FORMAT.md)

## Summary

Tail node CRI-O container logs with `file_log`, bucket message sizes in OTTL, and export histogram-like metrics through the `count` connector to Prometheus (`prometheus` scrape and `prometheus_remote_write`).

## Feature

DaemonSet collector (`file_log` on `/host/var/log/pods`) plus `transform/bucketize` (`le` buckets from 64 B to +Inf), `count` connector metric `crio.log.message.size.bucket`, `convert_sum_to_gauge` for Prometheus, and exporters `prometheus` (8889) and `prometheus_remote_write`. Optional Perses dashboard via Cluster Observability Operator.

## Problem

Oversized container log lines (JSON stack traces, dumped payloads) inflate Loki/Elastic cost and hide which namespace or container is responsible. Operators cannot see log *volume by message size* from raw lines alone.

## Use case

A platform team runs a privileged log collector on every node, measures CRI-O log line sizes, and charts per-namespace volume and “oversized” (> 8 KiB) messages so application owners can fix noisy workloads before they hit the logging backend.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Cluster admin (SCC `otel-clusterlogs-collector-scc`, ClusterRoleBinding)
- Pull access to `quay.io/prometheus/prometheus`
- **Do not** apply this lab on a cluster that already uses `openshift-logging` for Cluster Logging / LokiStack unless you accept sharing that namespace
- Optional: Cluster Observability Operator with the Monitoring UIPlugin (Perses) for the dashboard

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | openshift-logging | openshift-logging |
| ServiceAccount | clfotlp | openshift-logging |
| ServiceAccount | prometheus | openshift-logging |
| SecurityContextConstraints | otel-clusterlogs-collector-scc | cluster |
| ClusterRole | system:openshift:scc:otel-clusterlogs-collector-scc | cluster |
| RoleBinding | system:openshift:scc:otel-clusterlogs-collector-scc | openshift-logging |
| OpenTelemetryCollector | crio-log-size-rhbot (DaemonSet) | openshift-logging |
| Deployment | prometheus | openshift-logging |
| Service | prometheus | openshift-logging |
| ConfigMap | prometheus-config | openshift-logging |
| PersesDatasource | prometheus | openshift-logging |
| PersesDashboard | crio-log-size-overview | openshift-logging |

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.12/UC-OTEL-04
oc -n openshift-logging wait --for=condition=Available deployment/prometheus --timeout=300s
oc -n openshift-logging rollout status daemonset/crio-log-size-rhbot-collector --timeout=300s
```

Cluster log traffic is continuous; wait about 30s after the DaemonSet is ready so buckets populate.

### Verification

```bash
oc -n openshift-logging exec deploy/prometheus -- \
  wget -qO- 'http://localhost:9090/api/v1/query?query=crio_log_message_size_bucket' | grep -E 'success|k8s_namespace_name'
```

Optional Perses UI (COO Monitoring plugin): **Observe → Dashboards (Perses) → CRI-O Log Size & Large Messages**.

### Expected outcomes

- `file_log` tails `/host/var/log/pods/*/*/*.log` (CRI-O files) from `start_at: end`
- Each log line gets `msg_bytes` and a Prometheus-style `le` bucket (64, 256, 1024, …, +Inf)
- `count` connector emits `crio.log.message.size.bucket` labeled by namespace, pod, container, iostream, and `le`
- Prometheus has series `crio_log_message_size_bucket` via remote write (and scrape of collector port 8889)
- Dashboard panels show namespace volume rate and oversized messages (`le` in 16384…+Inf)

## Acceptance criteria

- [ ] DaemonSet collector is Ready with SCC `otel-clusterlogs-collector-scc` and hostPath `/var/log`
- [ ] Prometheus query `crio_log_message_size_bucket` returns success with `k8s_namespace_name` labels
- [ ] Collector config uses `file_log` and `prometheus_remote_write` (not `filelog` / `prometheusremotewrite`)
- [ ] Optional: Perses dashboard `crio-log-size-overview` loads against datasource `prometheus`

## Cleanup

If Cluster Logging already owns `openshift-logging`, do **not** delete the namespace. Remove only this lab’s objects, or skip cleanup.

```bash
oc delete -k labs/new-features-3.12/UC-OTEL-04
```

## References

- [File log receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/filelogreceiver)
- [Count connector](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/connector/countconnector)
- [Prometheus remote write exporter](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/exporter/prometheusremotewriteexporter)

## Related exercises

- [LAB-L15](../../deltactocumulativeprocessor/README.md) — count connector + Prometheus when delta-to-cumulative is unavailable
- [LAB-L13](../../resource-flap-detection/README.md) — hostPath logs to metrics and Perses in `openshift-logging`
- [UC-OTEL-03](../UC-OTEL-03/README.md) — `file_log` DaemonSet for application access logs
- [UC-OTEL-05 (3.11)](../../new-features-3.11/UC-OTEL-05/README.md) — `prometheus_remote_write` + `host_metrics`
