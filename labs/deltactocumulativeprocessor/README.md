# LAB-L15 — Delta to cumulative Prometheus workaround

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Use count connector to derive metrics from logs when deltactocumulativeprocessor is unavailable in RHBOT image.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

count connector + prometheus exporter loopback; OTLP HTTP to Prometheus when configured.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Delta temporality metrics from connectors fail standard prometheus_remote_write without conversion.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Log-derived counters exported via embedded Prometheus and optional OTLP to central Prometheus.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen
- Prometheus OTLP receiver optional for extension


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcworkaround | otcworkaround |
| OpenTelemetryCollector | otc | otcworkaround |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/deltactocumulativeprocessor
oc -n otcworkaround create -f labs/deltactocumulativeprocessor/telemetrygen.yml
```

### Verification

```bash
oc -n otcworkaround logs deploy/otc-collector | grep -B16 -A 11 AggregationTemporality
oc -n otcworkaround port-forward service/otc-collector 8889:8889
curl localhost:8889/metrics
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] log_record_count_total metric appears with cumulative temporality
- [ ] Connector pipeline processes telemetrygen logs


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otcworkaround delete -f labs/deltactocumulativeprocessor/telemetrygen.yml
oc delete -k labs/deltactocumulativeprocessor
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-05](../new-features-3.11/UC-OTEL-05/README.md)

