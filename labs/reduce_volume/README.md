# LAB-L3 — Probabilistic volume reduction

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Sample 25% of logs and traces with probabilistic_sampler processor.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT probabilistic_sampler at 25% on logs and traces pipelines.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Debug and staging environments generate excessive telemetry volume.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Reduce volume by 75% while preserving representative signal for pipeline testing.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcreducevolume | otcreducevolume |
| OpenTelemetryCollector | otc | otcreducevolume |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/reduce_volume
oc -n otcreducevolume create -f labs/reduce_volume/telemetrygen.yml
```

### Verification

```bash
oc -n otcreducevolume logs deploy/otc-collector | grep otelcol.signal | wc -l
```


### Expected outcomes

- Expect ~4 export lines for 8 logs + 8 traces sent


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Approximately 25% of signals appear in debug output


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -f labs/reduce_volume/telemetrygen.yml
oc delete -k labs/reduce_volume
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-01](../new-features-3.11/UC-OTEL-01/README.md)

