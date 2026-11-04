# New feature exercises — Distributed Tracing 3.11

RHBOT 3.11, Tempo Operator, and COO enablement exercises from the Distributed Tracing 3.11 deck.

Each directory is a Kustomize bundle with manifests and a standardized exercise README (see [EXERCISE_FORMAT.md](../../docs/EXERCISE_FORMAT.md)).

**Full catalog:** [README.md](../../README.md)

| ID | Title | Exercise | Deploy |
|----|-------|----------|--------|
| UC-OTEL-00 | Cluster TLS profile adherence | [README](UC-OTEL-00/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-00` |
| UC-OTEL-01 | Probabilistic trace sampling (GA) | [README](UC-OTEL-01/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-01` |
| UC-OTEL-02 | Tail-based trace sampling (GA) | [README](UC-OTEL-02/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-02` |
| UC-OTEL-03 | Kubernetes Objects receiver (GA) | [README](UC-OTEL-03/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-03` |
| UC-OTEL-04 | Kafka receiver (GA) | [README](UC-OTEL-04/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-04` |
| UC-OTEL-05 | Prometheus Remote Write exporter (GA) | [README](UC-OTEL-05/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-05` |
| UC-OTEL-06 | Redaction processor PCI credit card masking | [README](UC-OTEL-06/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-06` |
| UC-OTEL-07 | Kubernetes leader elector extension | [README](UC-OTEL-07/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-07` |
| UC-OTEL-08 | Headers setter with bearer token auth | [README](UC-OTEL-08/README.md) | `oc create -k labs/new-features-3.11/UC-OTEL-08` |
| UC-TEMPO-01 | Tempo spec.env / envFrom secrets | [README](UC-TEMPO-01/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-01` |
| UC-TEMPO-02 | Storage TLS ca-bundle.crt | [README](UC-TEMPO-02/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-02` |
| UC-TEMPO-03 | Tempo openshift.clusterTLSPolicy | [README](UC-TEMPO-03/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-03` |
| UC-TEMPO-04 | Grafana + OpenShift OAuth + TraceQL | [README](UC-TEMPO-04/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-04` |
| UC-TEMPO-05 | Tempo MCP server | [README](UC-TEMPO-05/README.md) | `oc create -k labs/new-features-3.11/UC-TEMPO-05` |
| UC-COO-01 | ObservabilityInstaller tracing | [README](UC-COO-01/README.md) | `oc create -k labs/new-features-3.11/UC-COO-01` |
| UC-COO-02 | AI Trace Summary (COO 1.4) | [README](UC-COO-02/README.md) | `oc create -k labs/new-features-3.11/UC-COO-02` |
