# New feature exercises — Distributed Tracing 3.12

RHBOT 3.12 OpenTelemetry enablement exercises. Component configs use semantic-convention type names (`otlp_http`, `file_log`, `webhook_event`).

Each directory is a Kustomize bundle with manifests and a standardized exercise README (see [EXERCISE_FORMAT.md](../../docs/EXERCISE_FORMAT.md)).

**Full catalog:** [README.md](../../README.md)

| ID | Title | Exercise | Deploy |
|----|-------|----------|--------|
| UC-OTEL-01 | Syslog receiver with RFC 3164/5424 and log deduplication | [README](UC-OTEL-01/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-01` |
| UC-OTEL-02 | Webhook event receiver | [README](UC-OTEL-02/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-02` |
| UC-OTEL-03 | Web access log normalization | [README](UC-OTEL-03/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-03` |
| UC-OTEL-04 | CRI-O log message size metrics | [README](UC-OTEL-04/README.md) | `oc create -k labs/new-features-3.12/UC-OTEL-04` |
