# Hackathon labs

OpenTelemetry Collector example configurations for the RHBOT 3.11 and 3.12 hackathons. Each subdirectory is a standalone Kustomize bundle with a standardized README (see [docs/EXERCISE_FORMAT.md](../docs/EXERCISE_FORMAT.md)). Receiver and exporter types use semantic-convention names (`otlp_http`, `file_log`, `host_metrics`, `k8s_objects`, `prometheus_remote_write`).

**Index:** [README.md](../README.md)

**New lab README draft:**

```bash
python3 tools/scaffold-lab-readme.py labs/<path> --id <ID> --title "<title>"
```

## Usage

From the repository root:

```bash
oc create -k labs/<lab-name>
```

Follow the lab-specific README for verification and cleanup steps.

## Lab directories

| Directory | Topic |
|-----------|--------|
| [additionalcontainers](additionalcontainers/README.md) | Debug sidecar on collector pod |
| [deltactocumulativeprocessor](deltactocumulativeprocessor/README.md) | Count connector + Prometheus OTLP |
| [k8sevents](k8sevents/README.md) | Kubernetes Events receiver |
| [k8sobjects](k8sobjects/README.md) | Kubernetes Objects receiver |
| [kafka](kafka/README.md) | Kafka log forwarding |
| [logdedup](logdedup/README.md) | Log deduplication (contrib image) |
| [mtls](mtls/README.md) | mTLS between collectors |
| [ottl](ottl/README.md) | OTTL attribute transforms |
| [reduce_volume](reduce_volume/README.md) | Probabilistic sampling |
| [resource-flap-detection](resource-flap-detection/README.md) | Audit log flap detection POC |
| [rhel-collector/systemcollector](rhel-collector/systemcollector/README.md) | RHEL host system collector |
| [routing](routing/README.md) | Multi-tenant routing |
| [splunk-hec](splunk-hec/README.md) | Splunk HEC integration |
| [spooling](spooling/README.md) | Spooling on exporter outage |
| [tekton-pipelines](tekton-pipelines/README.md) | OpenShift Pipelines logs |
| [troubleshooting/grpc](troubleshooting/grpc/README.md) | gRPC message size limits |
| [troubleshooting/targetallocator](troubleshooting/targetallocator/README.md) | Target Allocator RBAC |
| [ztwim](ztwim/README.md) | ZeroTrust Workload Identity Manager |
| [new-features-3.11](new-features-3.11/README.md) | **3.11 enablement — UC-OTEL-00 … UC-OTEL-08, UC-TEMPO-*, UC-COO-*** |
| [new-features-3.12](new-features-3.12/README.md) | **3.12 enablement — UC-OTEL-01 syslog, UC-OTEL-02 webhook, UC-OTEL-03 web log normalization, UC-OTEL-04 CRI-O log size** |

## New feature exercises (`new-features-3.11/`)

| ID | Exercise | Deploy |
|----|----------|--------|
| UC-OTEL-00 | [UC-OTEL-00](new-features-3.11/UC-OTEL-00/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-00` |
| UC-OTEL-01 | [UC-OTEL-01](new-features-3.11/UC-OTEL-01/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-01` |
| UC-OTEL-02 | [UC-OTEL-02](new-features-3.11/UC-OTEL-02/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-02` |
| UC-OTEL-03 | [UC-OTEL-03](new-features-3.11/UC-OTEL-03/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-03` |
| UC-OTEL-04 | [UC-OTEL-04](new-features-3.11/UC-OTEL-04/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-04` |
| UC-OTEL-05 | [UC-OTEL-05](new-features-3.11/UC-OTEL-05/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-05` |
| UC-OTEL-06 | [UC-OTEL-06](new-features-3.11/UC-OTEL-06/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-06` |
| UC-OTEL-07 | [UC-OTEL-07](new-features-3.11/UC-OTEL-07/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-07` |
| UC-OTEL-08 | [UC-OTEL-08](new-features-3.11/UC-OTEL-08/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-08` |
| UC-TEMPO-01 | [UC-TEMPO-01](new-features-3.11/UC-TEMPO-01/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-01` |
| UC-TEMPO-02 | [UC-TEMPO-02](new-features-3.11/UC-TEMPO-02/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-02` |
| UC-TEMPO-03 | [UC-TEMPO-03](new-features-3.11/UC-TEMPO-03/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-03` |
| UC-TEMPO-04 | [UC-TEMPO-04](new-features-3.11/UC-TEMPO-04/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-04` |
| UC-TEMPO-05 | [UC-TEMPO-05](new-features-3.11/UC-TEMPO-05/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-05` |
| UC-COO-01 | [UC-COO-01](new-features-3.11/UC-COO-01/README.md) | `oc create -k labs/new-features-3.11/UC-COO-01` |
| UC-COO-02 | [UC-COO-02](new-features-3.11/UC-COO-02/README.md) | `oc create -k labs/new-features-3.11/UC-COO-02` |

## New feature exercises (`new-features-3.12/`)

| ID | Exercise | Deploy |
|----|----------|--------|
| UC-OTEL-01 | [UC-OTEL-01](new-features-3.12/UC-OTEL-01/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-01` |
| UC-OTEL-02 | [UC-OTEL-02](new-features-3.12/UC-OTEL-02/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-02` |
| UC-OTEL-03 | [UC-OTEL-03](new-features-3.12/UC-OTEL-03/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-03` |
| UC-OTEL-04 | [UC-OTEL-04](new-features-3.12/UC-OTEL-04/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-04` |
