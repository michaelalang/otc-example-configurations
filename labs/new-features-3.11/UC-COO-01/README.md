# UC-COO-01 — ObservabilityInstaller end-to-end tracing

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Provision tracing stack with COO ObservabilityInstaller CR and lab MinIO storage.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

COO `ObservabilityInstaller` with `capabilities.tracing.enabled` and operator install.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Manual assembly of RHBOT, Tempo, and UI operators is slow and error-prone for customers.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Single CR provisions operators, storage, and tracing components for a namespace-scoped stack.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Cluster Observability Operator installed
- Sufficient cluster resources for tracing stack


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | observability-nf | observability-nf |
| ObservabilityInstaller | tracing | observability-nf |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-COO-01
oc -n observability-nf wait --for=condition=Available deployment/minio --timeout=300s
oc -n observability-nf wait --for=condition=Ready observabilityinstaller/tracing --timeout=900s
```

### Verification

```bash
oc get observabilityinstaller -n observability-nf
oc get tempoStack -A
oc get opentelemetrycollector -A
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] ObservabilityInstaller reaches Ready or progressing without fatal errors
- [ ] Tempo or RHBOT resources appear in cluster after reconciliation


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-COO-01
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- https://docs.redhat.com/en/documentation/red_hat_openshift_cluster_observability_operator/1-latest/html/installing_red_hat_openshift_cluster_observability_operator/installing-end-to-end-observability-services


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-COO-02](../UC-COO-02/README.md)

