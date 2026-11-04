# LAB-L18 — Target Allocator RBAC

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Fix Target Allocator permissions and collector_selector for Prometheus scrape distribution.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

OpenTelemetry Target Allocator with Prometheus receiver and RBAC troubleshooting.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Target Allocator pods lack pod list permissions; collectors receive zero scrape targets.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

After RBAC and selector fix, collectors scrape assigned static targets and show target_info metrics.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otctargetallocator | otctargetallocator |
| TargetAllocator | otcta | otctargetallocator |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/troubleshooting/targetallocator
oc -n otctargetallocator apply -f labs/troubleshooting/targetallocator/rbac.yml
oc -n otctargetallocator rollout restart deploy/otcta-targetallocator
oc -n otctargetallocator rollout restart statefulset/otcta-collector
```

### Verification

```bash
oc -n otctargetallocator exec -ti otcta-collector-0 -c debug -- curl localhost:8889/metrics | grep target_info
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] target_info and TargetAllocator_total metrics present after RBAC fix
- [ ] Target Allocator logs free of pod list forbidden errors


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/troubleshooting/targetallocator
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

