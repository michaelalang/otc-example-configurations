# LAB-L21 — OBI basic eBPF instrumentation

Section guidance: [../../docs/EXERCISE_FORMAT.md](../../docs/EXERCISE_FORMAT.md)

## Summary

Deploy an RHBOT DaemonSet with the OBI (OpenTelemetry eBPF Instrumentation) receiver and validate that HTTP/HTTPS traces are collected from an Apache `httpd` workload without modifying its container image or deployment spec beyond a pod label.

## Feature

`obi` receiver with Kubernetes discovery (`discovery.instrument`) and `attributes.kubernetes` enrichment, running in `OpenTelemetryCollector` DaemonSet mode with eBPF-related capabilities and SCC.

## Problem

Traditional APM agents require language-specific SDKs or sidecar injection, which adds operational overhead and often forces application teams to change how workloads are built and deployed.

## Use case

A platform team needs HTTP and HTTPS request traces from an existing Apache `httpd` service on OpenShift. They opt in workloads with a pod label (`obi.instrument: "true"`) and run a cluster-wide eBPF collector DaemonSet so the application deployment stays otherwise untouched.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Cluster administrator privileges (ClusterRole, ClusterRoleBinding, SecurityContextConstraints)
- Worker nodes that allow the `obi-unprivileged` SCC (host PID, hostPath cgroup mount, and BPF-related capabilities)
- Pull access to `registry.access.redhat.com/hi/httpd:latest`

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-obi-receiver | — |
| ServiceAccount | obi-collector | otc-obi-receiver |
| OpenTelemetryCollector | obi-collector | otc-obi-receiver |
| Deployment | httpd | otc-obi-receiver |
| Service | httpd | otc-obi-receiver |
| ConfigMap | content | otc-obi-receiver |
| Secret | httpd-certificates | otc-obi-receiver |
| ClusterRole | obi | — |
| ClusterRoleBinding | obi | — |
| SecurityContextConstraints | obi-unprivileged | — |

The operator materializes a DaemonSet (typically `obi-collector-collector`) from the `OpenTelemetryCollector` CR.

### Collector configuration (`otc.yml`)

| Area | Setting | Purpose |
|------|---------|---------|
| `spec.mode` | `daemonset` | Run one collector pod per node to attach eBPF probes to local workloads |
| `spec.hostPID` | `true` | Required for process discovery and instrumentation |
| `spec.securityContext` | BPF, `SYS_PTRACE`, `NET_*`, etc. | Capabilities needed for eBPF-based instrumentation |
| `spec.volumes` | `/sys/fs/cgroup` hostPath, `/var/run/obi` emptyDir | Cgroup metadata and OBI runtime state |
| `receivers.obi.discovery` | `k8s_namespace: otc-obi-receiver`, `k8s_pod_labels: obi.instrument: "true"` | Auto-discover and instrument matching pods |
| `receivers.obi.attributes.kubernetes` | `enable: "true"` | Attach Kubernetes metadata to spans |
| `exporters.debug` | `verbosity: detailed` | Print collected traces to collector logs for lab verification |
| `service.pipelines.traces` | `obi` → `debug` | Trace pipeline used in this exercise |

### Sample workload (`deploy.yml`, `service.yml`)

- Apache `httpd` deployment with pod label `obi.instrument: "true"`.
- Service exposes ports `8080` (HTTP) and `8443` (HTTPS).
- Annotation `service.beta.openshift.io/serving-cert-secret-name: httpd-certificates` provisions a TLS secret mounted into the pod for HTTPS.

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/obi-basic
oc -n otc-obi-receiver rollout status deployment/httpd --timeout=300s
oc -n otc-obi-receiver rollout status daemonset/obi-collector-collector --timeout=300s
```

Confirm the serving certificate secret exists before generating HTTPS traffic:

```bash
oc -n otc-obi-receiver get secret httpd-certificates
```

### Generate traffic

Send HTTP and HTTPS requests to the sample `httpd` service so OBI can capture spans:

```bash
oc -n otc-obi-receiver port-forward service/httpd 8080:8080 8443:8443 & 

curl -k http://127.0.0.1:8080/plain -I
curl -k https://127.0.0.1:8443/encrypted -I
```

### Verification

Inspect the collector DaemonSet logs on the node where the `httpd` pod is scheduled:

```bash
HTTPD_NODE=$(oc -n otc-obi-receiver get pod -l app=httpd \
  -o jsonpath='{.items[0].spec.nodeName}')
echo "httpd node: ${HTTPD_NODE}"

COLLECTOR_POD=$(oc -n otc-obi-receiver get pod \
  -l app.kubernetes.io/name=obi-collector-collector \
  --field-selector spec.nodeName="${HTTPD_NODE}" \
  -o jsonpath='{.items[0].metadata.name}')
echo "collector pod: ${COLLECTOR_POD}"

oc -n otc-obi-receiver logs "${COLLECTOR_POD}" --tail=200 | grep -E 'Span|http\.|k8s\.'
```

Grab the trace and span ID's of an existing trace seen
```
oc -n otc-obi-receiver logs "${COLLECTOR_POD}" --tail=100 | grep -E '(Trace ID|Parent ID|ID)' | tail -3
```

Craft a new curl with following header
```
# example output from above
#    Trace ID       : b0748138e4ab4bafed5a568dbb05ec7b
#    Parent ID      : 
#    ID             : 65c7e9b003aee422
# curl -k http://127.0.0.1:8080/plain -I -H 'traceparent: 00-<trace-id>-<span-id>-01' 

curl -k http://127.0.0.1:8080/plain -I -H 'traceparent: 00-b0748138e4ab4bafed5a568dbb05ec7b-65c7e9b003aee422-01'
```

Re-evaluate the logs from the collector on the httpd pod node to see inheritance happening
```
oc -n otc-obi-receiver logs "${COLLECTOR_POD}" --tail=100 | grep -E '(Trace ID|Parent ID|ID)' | tail -3
```

This should return now
```
    Trace ID       : b0748138e4ab4bafed5a568dbb05ec7b
    Parent ID      : 65c7e9b003aee422
    ID             : ce6bb4b9bd38689c
```

indicating that, we "attached" to the same `trace-id`, inherited the `span-id` (parent-id) and caused a new span with Id `ce6bb4b9bd38689c` 

```mermaid
graph TD
    subgraph Trace["Trace ID: b0748138e4ab4bafed5a568dbb05ec7b"]
        direction TB
        Span1["Span ID: 65c7e9b003aee422<br/>(Parent Span)"]
        Span2["Span ID: ce6bb4b9bd38689c<br/>(Child Span)"]

        Span1 -->|Parent ID: 65c7e9b003aee422| Span2
    end
```

Optional: confirm discovery matched the labeled pod:

```bash
oc -n otc-obi-receiver logs "${COLLECTOR_POD}" --tail=500 | grep -i instrument
```

### Expected outcomes

- `obi-collector` DaemonSet pods are `Running` on worker nodes
- `httpd` pod carries label `obi.instrument: "true"` and serves traffic on HTTP and HTTPS
- Debug exporter output shows trace spans for requests to the `httpd` service
- Span attributes include HTTP semantics (for example `http.method`, `http.route`, or status) and Kubernetes metadata from `attributes.kubernetes`
- No changes to the `httpd` container image or process startup command are required beyond the opt-in label and TLS volume mounts already in the lab manifest

## Acceptance criteria

- [ ] Namespace, RBAC, SCC, `OpenTelemetryCollector`, `httpd` Deployment, and `httpd` Service are created successfully
- [ ] OBI collector runs as a DaemonSet with the `obi-unprivileged` SCC
- [ ] Labeled `httpd` pods are discovered via `discovery.instrument` rules in `otc.yml`
- [ ] HTTP traffic to port `8080` produces trace spans in collector logs
- [ ] HTTPS traffic to port `8443` produces trace spans in collector logs
- [ ] Kubernetes attributes are present on exported spans


## Optional exericse 

Update the RBAC and OBI OTC configuration for `distributed` eBPF traceing

```
oc -n otc-obi-receiver apply -f labs/obi-basic/rbac-extended.yml -f labs/obi-basic/otc-extended.yml
oc -n otc-obi-receiver apply -f labs/obi-basic/service-proxy.yml -f labs/obi-basic/customconf.yml -f labs/obi-basic/deploy-proxy.yml
```

### Verification

Port-forward the proxy which chains the request to the httpd service 
```
oc -n otc-obi-receiver port-forward service/proxy 8080:8080 & 
```

Generate or copy a traceparent to inject and see correlation between the services happen
```
curl -IH 'traceparent: 00-119492b9111f4cb1ba951cb91c542296-f1892765577a24f4-01' http://127.0.0.1:8080/plain
```

```
oc -n otc-obi-receiver logs obi-collector-collector-jbv9v | grep -A30 '119492b9111f4cb1ba951cb91c542296' | grep -E '(Trace ID|ID|server.address|service.peer.name)'
    Trace ID       : 119492b9111f4cb1ba951cb91c542296
    Parent ID      : f1892765577a24f4
    ID             : f8ed8a8dfe65e9e4
     -> server.address: Str(proxy)
    Trace ID       : 119492b9111f4cb1ba951cb91c542296
    Parent ID      : 81ff3bab284e1df6
    ID             : 2d29e8c6cced664c
     -> server.address: Str(httpd)
    Trace ID       : 119492b9111f4cb1ba951cb91c542296
    Parent ID      : f8ed8a8dfe65e9e4
    ID             : 81ff3bab284e1df6
     -> server.address: Str(httpd)
     -> service.peer.name: Str(httpd)
```

## Cleanup

```bash
oc delete -k labs/obi-basic
```

## References

- [OpenTelemetry eBPF Instrumentation (OBI)](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation)
- [Red Hat Build of OpenTelemetry documentation](https://docs.redhat.com/en/documentation/red_hat_build_of_opentelemetry/)

## Related exercises

- [LAB-L16](../k8sevents/README.md) — Kubernetes Events receiver
- [UC-OTEL-07](../new-features-3.11/UC-OTEL-07/README.md) — DaemonSet collector with Kubernetes discovery extensions
