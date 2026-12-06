# LAB-L17 — Kubernetes Objects receiver

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Poll Running pods and export object JSON as logs via k8s_objects receiver.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

`k8s_objects` receiver with transform processor for cluster metadata.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Object state snapshots are needed for compliance without direct API scripting.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Periodic pod object pull flattened into log attributes for Loki or SIEM.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- Cluster admin for ClusterRole


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otck8sobjects | otck8sobjects |
| OpenTelemetryCollector | k8sobjects | otck8sobjects |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/k8sobjects
oc -n otck8sobjects logs -f deploy/k8sobjects-collector
```

### Verification

_No commands._


### Expected outcomes

- Confirm k8s.resource.name pods and object fields in log output


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Pod objects appear in debug exporter output
- [ ] openshift_cluster_name attribute injected


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/k8sobjects
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-03](../new-features-3.11/UC-OTEL-03/README.md)
- [LAB-L16](../k8sevents/README.md)

