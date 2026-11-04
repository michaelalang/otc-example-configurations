# LAB-L6 — Kafka log pipeline

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Sidecar RHBOT collector consumes Kafka topic and fans out to multiple topics.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Kafka receiver and exporters on collector injected as Kafka pod sidecar.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Logs arrive on Kafka from legacy producers; RHBOT must consume and transform in place.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Producer → otlp_logs → collector → otlp_logs2 and otlp_logs3 topics.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- docker.io and ghcr.io pull access


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otckafka | otckafka |
| Deployment | kafka | otckafka |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/kafka
oc -n otckafka exec deploy/kafka -c producer -- python producer.py
oc -n otckafka exec deploy/kafka -c producer -- python producer.py
```

### Verification

```bash
oc -n otckafka logs deploy/kafka -c otc-container
oc -n otckafka exec deploy/kafka -c consumer -- python consumer.py
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Collector debug shows decoded log after topic creation
- [ ] Consumer receives messages on otlp_logs2


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/kafka
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-04](../new-features-3.11/UC-OTEL-04/README.md)

