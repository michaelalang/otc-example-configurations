# LAB-L1 — OTTL attribute injection

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Transform logs, metrics, and traces with OTTL to inject k8s.node.name and k8s.cluster.name on all signals.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT OpenTelemetryCollector `transform` processor with OTTL statements.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Incoming telemetry lacks cluster and node context required for multi-cluster dashboards.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Enforce semantic convention attributes on all signals regardless of application instrumentation.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcottl | otcottl |
| OpenTelemetryCollector | ottl | otcottl |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/ottl
oc -n otcottl wait --for=condition=Available deployment/ottl-collector --timeout=300s
oc -n otcottl create -f labs/ottl/telemetrygen.yml
```

### Verification

```bash
oc -n otcottl logs deploy/ottl-collector | grep k8s.cluster.name
oc -n otcottl logs deploy/ottl-collector | grep k8s.node.name
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] All three signals show injected attributes in debug exporter output
- [ ] telemetrygen pod completes successfully


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otcottl delete -f labs/ottl/telemetrygen.yml
oc delete -k labs/ottl
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- https://docs.redhat.com/en/documentation/red_hat_build_of_opentelemetry


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L2](../routing/README.md)

