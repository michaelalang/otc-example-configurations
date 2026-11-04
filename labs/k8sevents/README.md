# LAB-L16 — Kubernetes Events receiver

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Stream cluster Events into logs via RHBOT k8s_events receiver.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

k8s_events receiver with cluster RBAC.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Kubernetes Events are ephemeral and hard to correlate in central logging.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

All namespace Events exported as logs with openshift cluster metadata attributes.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- Cluster admin for ClusterRole


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otck8sevents | otck8sevents |
| OpenTelemetryCollector | k8sevents | otck8sevents |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/k8sevents
oc -n otck8sevents logs -f deploy/k8sevents-collector
```

### Verification

_No commands._


### Expected outcomes

- Create pod or deployment change; observe Event log records


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] k8s.event.* attributes on log records
- [ ] openshift_log_type events present


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/k8sevents
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-03](../new-features-3.11/UC-OTEL-03/README.md)
- [UC-OTEL-07](../new-features-3.11/UC-OTEL-07/README.md)
- [LAB-L17](../k8sobjects/README.md)

