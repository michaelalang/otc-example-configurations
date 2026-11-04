# LAB-L2 — Multi-tenant routing

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Route telemetry by tenant attribute to dedicated destination collectors.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector routing connectors/processors based on `tenant` attribute.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Multi-tenant platforms must isolate telemetry per tenant at collection tier.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

tenant1 → dest1, tenant2 → dest2, tenant3 → dest3 with no cross-tenant leakage.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcrouting | otcrouting |
| OpenTelemetryCollector | routing + dest1/2/3 | otcrouting |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/routing
oc -n otcrouting create -f labs/routing/telemetrygen1.yml
```

### Verification

```bash
oc -n otcrouting logs deploy/dest1-collector
oc -n otcrouting logs deploy/dest2-collector
oc -n otcrouting logs deploy/dest3-collector
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] tenant1 traffic only on dest1; other dest collectors silent for that run
- [ ] Repeat for telemetrygen2 and telemetrygen3


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otcrouting delete -f labs/routing/telemetrygen1.yml
oc -n otcrouting delete -f labs/routing/telemetrygen2.yml
oc -n otcrouting delete -f labs/routing/telemetrygen3.yml
oc delete -k labs/routing
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L1](../ottl/README.md)
- [UC-OTEL-08](../new-features-3.11/UC-OTEL-08/README.md)

