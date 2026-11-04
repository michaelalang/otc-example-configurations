# UC-OTEL-04 — Kafka receiver

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Consume logs from Kafka topic otlp_logs with GA Kafka receiver and fan-out to debug and second topic.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

GA Kafka receiver and exporter on RHBOT collector (sidecar on Kafka broker pod).

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Telemetry already flows through Kafka from edge or legacy agents; teams need RHBOT in the pipeline.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Central collector consumes `otlp_logs`, transforms, and forwards to `otlp_logs2` for downstream analytics.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT OpenTelemetry Operator installed
- Pull access to `docker.io` (Apache Kafka image) and `ghcr.io` (telemetrygen)


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-kafka-ga | otc-kafka-ga |
| Deployment | kafka | otc-kafka-ga |
| OpenTelemetryCollector | kafka-receiver | otc-kafka-ga |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-04
oc -n otc-kafka-ga wait --for=condition=Available deployment/kafka --timeout=300s
oc -n otc-kafka-ga exec deploy/kafka -c producer -- python producer.py
oc -n otc-kafka-ga exec deploy/kafka -c producer -- python producer.py
```

### Verification

```bash
oc -n otc-kafka-ga logs deploy/kafka -c otc-container
oc -n otc-kafka-ga exec deploy/kafka -c consumer -- python consumer.py
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] First message may be lost until topic exists; second producer run shows OTLP log in collector
- [ ] Consumer receives forwarded messages on otlp_logs2 when producer runs again


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-OTEL-04
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 18–20


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L6](../../kafka/README.md)

