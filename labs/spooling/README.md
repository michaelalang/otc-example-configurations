# LAB-L5 — Spooling on exporter outage

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Buffer telemetry when downstream OpenTelemetryCollector is scaled to zero; recover on restore.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector spooling exporter configuration with emptyDir queue (lab only).

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Brief exporter outages cause permanent telemetry loss without buffering.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Spooler collector queues signals until external collector returns online.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcspooling | otcspooling |
| OpenTelemetryCollector | otcspooler + otcexternal | otcspooling |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/spooling
oc -n otcspooling patch opentelemetrycollector otcexternal --type merge -p '{"spec":{"replicas":0}}'
oc -n otcspooling create -f labs/spooling/telemetrygen.yml
oc -n otcspooling patch opentelemetrycollector otcexternal --type merge -p '{"spec":{"replicas":1}}'
```

### Verification

```bash
oc -n otcspooling logs deploy/otc-spooler-collector -f
oc -n otcspooling logs deploy/otcexternal-collector -f
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Spooler shows connection errors while external collector is scaled to 0
- [ ] Signals appear on external collector after scale back to 1


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -f labs/spooling/telemetrygen.yml
oc delete -k labs/spooling
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

