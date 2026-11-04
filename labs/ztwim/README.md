# LAB-L12 — ZTWIM SPIFFE identity

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Propagate peer SPIFFE ID attributes on telemetry between ZTWIM-authenticated collectors.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collectors integrated with ZeroTrust Workload Identity Manager.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Zero-trust environments require workload identity on telemetry attributes.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Client collector sends traces; server collector logs peer.spiffe_id on signals.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ZTWIM configured on cluster
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | ztwim-otc | ztwim-otc |
| OpenTelemetryCollector | client + server | ztwim-otc |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/ztwim
oc -n ztwim-otc create -f labs/ztwim/telemetrygen.yml
```

### Verification

```bash
oc -n ztwim-otc logs deploy/server-collector | grep peer.spiffe_id
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] peer.spiffe_id attribute present on logs, metrics, or traces


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n ztwim-otc delete -f labs/ztwim/telemetrygen.yml
oc delete -k labs/ztwim
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

