# UC-OTEL-01 — Syslog receiver with RFC 3164/5424 and log deduplication

Section guidance: [../../../docs/EXERCISE_FORMAT.md](../../../docs/EXERCISE_FORMAT.md)

## Summary

Ingest RFC 3164 and RFC 5424 syslog over TCP, standardize the log body, and collapse duplicates with the `log_dedup` processor on RHBOT 3.12.

## Feature

`syslog` receiver (RFC 3164, RFC 5424, and RFC 5424 with octet counting) plus `log_dedup` and OTTL `transform` processors. Collector image `docker.io/otel/opentelemetry-collector-contrib:0.161.0`.

## Problem

Platform teams receive mixed syslog dialects from appliances and hosts. Without a collector that understands both RFC 3164 and RFC 5424 (including octet counting), messages are dropped or parsed incorrectly, and bursty identical lines flood the backend.

## Use case

A security operations team forwards firewall and auth syslog to OpenShift. The collector accepts three TCP listeners, tags each dialect, rewrites a common body, and emits one record per duplicate window with a count instead of a storm of identical lines.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Pull access to `docker.io` for the contrib collector image and `python:3.12-alpine` (traffic generator)
- Cluster permission to create namespaces and `OpenTelemetryCollector` CRs

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-syslog | otc-syslog |
| OpenTelemetryCollector | syslog | otc-syslog |
| ConfigMap | syslog-app | otc-syslog |
| Job | syslog-sender | otc-syslog |

The ConfigMap and Job are created in the traffic-generation step, not by `oc create -k`.

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.12/UC-OTEL-01
oc -n otc-syslog wait --for=condition=Available deployment/syslog-collector --timeout=300s
```

### Generate syslog

```bash
oc -n otc-syslog create configmap syslog-app --from-file=syslog-app.py=labs/new-features-3.12/UC-OTEL-01/syslog-app.py
oc -n otc-syslog create -f labs/new-features-3.12/UC-OTEL-01/syslog-sender.yml
oc -n otc-syslog wait --for=condition=complete job/syslog-sender --timeout=120s
```

Re-run traffic after the first Job completes:

```bash
oc -n otc-syslog delete job syslog-sender
oc -n otc-syslog create -f labs/new-features-3.12/UC-OTEL-01/syslog-sender.yml
```

### Verification

```bash
oc -n otc-syslog logs deploy/syslog-collector --tail=200
```

Look for RFC 3164 and RFC 5424 records, `log.formatting` attributes (`rfc3164`, `rfc5424`, `rfc5424-counting`), and `log_count` from `log_dedup` when the sender is run more than once within the 3s interval.

## Expected outcomes

- Three TCP listeners are ready: `54526` (RFC 5424 octet counting), `54527` (RFC 5424), `54528` (RFC 3164)
- Debug exporter shows parsed syslog with standardized bodies
- Duplicate bursts within `log_dedup.interval` collapse to a single log record

## Acceptance criteria

- [ ] Collector deploys with three `syslog` receivers and `log_dedup`
- [ ] Sender Job completes and collector logs show all three syslog dialects
- [ ] `log.formatting` distinguishes RFC 3164 vs RFC 5424 vs octet-counted RFC 5424
- [ ] Repeated identical messages produce a deduplicated record (`log_count`)

## Cleanup

```bash
oc -n otc-syslog delete job syslog-sender --ignore-not-found
oc -n otc-syslog delete configmap syslog-app --ignore-not-found
oc delete -k labs/new-features-3.12/UC-OTEL-01
```

## References

- [Syslog receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/syslogreceiver)
- [Log dedup processor](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/logdedupprocessor)
- RFC 3164, RFC 5424, RFC 6587 (octet counting)

## Related exercises

- [LAB-L20](../../logdedup/README.md) — log deduplication sidecar
- [UC-OTEL-02](../UC-OTEL-02/README.md) — webhook events with `log_dedup`
- [UC-OTEL-03](../UC-OTEL-03/README.md) — web access log normalization
