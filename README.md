# Use cases and exercises — RHBOT 3.11 and 3.12

Hackathon index for **Red Hat Build of OpenTelemetry (RHBOT) 3.11 and 3.12** hands-on exercises.

**RHBOT** = Red Hat Build of OpenTelemetry.

Each exercise is documented in its lab directory `README.md` (see [docs/EXERCISE_FORMAT.md](docs/EXERCISE_FORMAT.md)). To start a new lab, use [tools/scaffold-lab-readme.py](tools/scaffold-lab-readme.py) — details in [tools/README.md](tools/README.md).

**Reference material:**

- [labs/README.md](labs/README.md) — Kustomize lab tree and deploy commands
- [labs/new-features-3.12/README.md](labs/new-features-3.12/README.md) — 3.12 enablement (`UC-OTEL-01` … `UC-OTEL-04`)
- [OpenShift New Feature Enablement Presentation - Distributed Tracing 3.11.odp](OpenShift%20New%20Feature%20Enablement%20Presentation%20-%20Distributed%20Tracing%203.11.odp)
- [templates/RESULTS_TEMPLATE.md](templates/RESULTS_TEMPLATE.md) — team submission template

## Quick start

```bash
git clone <this-repo-url>
cd hackaton-rhbot
oc create -k labs/ottl
# Follow labs/ottl/README.md for verification and cleanup
```

## Index

### New features 3.12

| ID | Title | Exercise path |
|----|-------|-----------------|
| UC-OTEL-01 | Syslog receiver with RFC 3164/5424 and log deduplication | [`labs/new-features-3.12/UC-OTEL-01`](labs/new-features-3.12/UC-OTEL-01/README.md) |
| UC-OTEL-02 | Webhook event receiver | [`labs/new-features-3.12/UC-OTEL-02`](labs/new-features-3.12/UC-OTEL-02/README.md) |
| UC-OTEL-03 | Web access log normalization | [`labs/new-features-3.12/UC-OTEL-03`](labs/new-features-3.12/UC-OTEL-03/README.md) |
| UC-OTEL-04 | CRI-O log message size metrics | [`labs/new-features-3.12/UC-OTEL-04`](labs/new-features-3.12/UC-OTEL-04/README.md) |

### New features 3.11

| ID | Title | Exercise path |
|----|-------|-----------------|
| UC-OTEL-00 | Cluster TLS profile adherence | [`labs/new-features-3.11/UC-OTEL-00`](labs/new-features-3.11/UC-OTEL-00/README.md) |
| UC-OTEL-01 | Probabilistic trace sampling | [`labs/new-features-3.11/UC-OTEL-01`](labs/new-features-3.11/UC-OTEL-01/README.md) |
| UC-OTEL-02 | Tail-based trace sampling | [`labs/new-features-3.11/UC-OTEL-02`](labs/new-features-3.11/UC-OTEL-02/README.md) |
| UC-OTEL-03 | Kubernetes Objects receiver | [`labs/new-features-3.11/UC-OTEL-03`](labs/new-features-3.11/UC-OTEL-03/README.md) |
| UC-OTEL-04 | Kafka receiver | [`labs/new-features-3.11/UC-OTEL-04`](labs/new-features-3.11/UC-OTEL-04/README.md) |
| UC-OTEL-05 | Prometheus Remote Write exporter | [`labs/new-features-3.11/UC-OTEL-05`](labs/new-features-3.11/UC-OTEL-05/README.md) |
| UC-OTEL-06 | Redaction processor PCI credit card masking | [`labs/new-features-3.11/UC-OTEL-06`](labs/new-features-3.11/UC-OTEL-06/README.md) |
| UC-OTEL-07 | Kubernetes leader elector extension | [`labs/new-features-3.11/UC-OTEL-07`](labs/new-features-3.11/UC-OTEL-07/README.md) |
| UC-OTEL-08 | Headers setter with bearer token auth | [`labs/new-features-3.11/UC-OTEL-08`](labs/new-features-3.11/UC-OTEL-08/README.md) |
| UC-TEMPO-01 | Secret-backed Tempo configuration | [`labs/new-features-3.11/UC-TEMPO-01`](labs/new-features-3.11/UC-TEMPO-01/README.md) |
| UC-TEMPO-02 | Storage TLS ca-bundle.crt | [`labs/new-features-3.11/UC-TEMPO-02`](labs/new-features-3.11/UC-TEMPO-02/README.md) |
| UC-TEMPO-03 | Tempo cluster TLS policy | [`labs/new-features-3.11/UC-TEMPO-03`](labs/new-features-3.11/UC-TEMPO-03/README.md) |
| UC-TEMPO-04 | Grafana and Tempo with OpenShift OAuth | [`labs/new-features-3.11/UC-TEMPO-04`](labs/new-features-3.11/UC-TEMPO-04/README.md) |
| UC-TEMPO-05 | Tempo MCP server | [`labs/new-features-3.11/UC-TEMPO-05`](labs/new-features-3.11/UC-TEMPO-05/README.md) |
| UC-COO-01 | ObservabilityInstaller end-to-end tracing | [`labs/new-features-3.11/UC-COO-01`](labs/new-features-3.11/UC-COO-01/README.md) |
| UC-COO-02 | AI Trace Summary | [`labs/new-features-3.11/UC-COO-02`](labs/new-features-3.11/UC-COO-02/README.md) |

### Labs

| ID | Title | Exercise path |
|----|-------|-----------------|
| LAB-L1 | OTTL attribute injection | [`labs/ottl`](labs/ottl/README.md) |
| LAB-L2 | Multi-tenant routing | [`labs/routing`](labs/routing/README.md) |
| LAB-L3 | Probabilistic volume reduction | [`labs/reduce_volume`](labs/reduce_volume/README.md) |
| LAB-L4 | Debug sidecar container | [`labs/additionalcontainers`](labs/additionalcontainers/README.md) |
| LAB-L5 | Spooling on exporter outage | [`labs/spooling`](labs/spooling/README.md) |
| LAB-L6 | Kafka log pipeline | [`labs/kafka`](labs/kafka/README.md) |
| LAB-L7 | Splunk HEC integration | [`labs/splunk-hec`](labs/splunk-hec/README.md) |
| LAB-L8 | Tekton pipeline log capture | [`labs/tekton-pipelines`](labs/tekton-pipelines/README.md) |
| LAB-L9 | RHEL system collector | [`labs/rhel-collector/systemcollector`](labs/rhel-collector/systemcollector/README.md) |
| LAB-L11 | mTLS between collectors | [`labs/mtls`](labs/mtls/README.md) |
| LAB-L12 | ZTWIM SPIFFE identity | [`labs/ztwim`](labs/ztwim/README.md) |
| LAB-L13 | Resource flap detection POC | [`labs/resource-flap-detection`](labs/resource-flap-detection/README.md) |
| LAB-L14 | Multi-cluster flap detection | [`labs/resource-flap-detection/multi-cluster`](labs/resource-flap-detection/multi-cluster/README.md) |
| LAB-L15 | Delta to cumulative Prometheus workaround | [`labs/deltactocumulativeprocessor`](labs/deltactocumulativeprocessor/README.md) |
| LAB-L16 | Kubernetes Events receiver | [`labs/k8sevents`](labs/k8sevents/README.md) |
| LAB-L17 | Kubernetes Objects receiver | [`labs/k8sobjects`](labs/k8sobjects/README.md) |
| LAB-L18 | Target Allocator RBAC | [`labs/troubleshooting/targetallocator`](labs/troubleshooting/targetallocator/README.md) |
| LAB-L19 | gRPC message size limits | [`labs/troubleshooting/grpc`](labs/troubleshooting/grpc/README.md) |
| LAB-L20 | Log deduplication | [`labs/logdedup`](labs/logdedup/README.md) |
| LAB-L21 | OBI Basic eBPF instrumentation | [`labs/obi-basic`](labs/obi-basic/README.md) |

Open any **Exercise path** link for the full instructions, acceptance criteria, and cleanup steps.
