# UC-OTEL-03 — Kubernetes Objects receiver

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Collect Kubernetes Events (watch) and Pods (pull) as logs via GA k8s_objects receiver.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

GA `k8s_objects` and `k8s_events` receivers with cluster RBAC for API watch/list.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Operators lack structured visibility into object changes without parsing audit logs manually.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Watch cluster Events in real time and poll Pod objects every 5 minutes; forward to LokiStack or debug exporter.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT OpenTelemetry Operator installed
- Cluster admin to apply ClusterRole for k8sobjects lab


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-k8objects-ga | otc-k8objects-ga |
| ServiceAccount | otlp | otc-k8objects-ga |
| ClusterRoleBinding | otc-k8objects-ga | cluster |
| OpenTelemetryCollector | k8objects | otc-k8objects-ga |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-03
oc -n otc-k8objects-ga wait --for=condition=Available deployment/k8objects-collector --timeout=300s
```

### Verification

```bash
oc -n otc-k8objects-ga logs -f deploy/k8objects-collector
```

```bash
oc -n otc-k8objects-ga create cm testing
oc -n otc-k8objects-ga logs deploy/k8objects-collector | grep testing
```

### Expected outcomes

- Trigger pod activity; confirm k8s.event.* or k8s.resource.name attributes in log records


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Events appear in collector logs in watch mode
- [ ] Pod objects appear on pull interval
- [ ] openshift_cluster_name and log_type attributes present


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-OTEL-03
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 16–17


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L16](../../k8sevents/README.md)
- [LAB-L17](../../k8sobjects/README.md)

