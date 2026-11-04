# UC-OTEL-02 — Tail-based trace sampling

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Deploy GA tail-based sampler retaining ERROR traces and spans slower than 500 ms.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

GA `tail_sampling` processor with latency and status_code policies.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Random sampling drops rare slow and failed requests that matter most during incidents.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

E-commerce team retains error traces and requests slower than 500 ms; routine fast paths are dropped.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT OpenTelemetry Operator installed
- Pull access to `ghcr.io` for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-tail-sampling | otc-tail-sampling |
| OpenTelemetryCollector | tail-sampling | otc-tail-sampling |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-02
oc -n otc-tail-sampling wait --for=condition=Available deployment/tail-sampling-collector --timeout=300s
oc -n otc-tail-sampling create -f labs/new-features-3.11/UC-OTEL-02/telemetrygen.yml
```

### Verification

```bash
sleep 15
oc -n otc-tail-sampling logs deploy/tail-sampling-collector | grep -E 'Traces|ResourceSpans' -A20 | grep -E 'Status code'
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] tail_sampling policies for ERROR and latency 500 ms are active
- [ ] Debug exporter shows traces after decision_wait window
- [ ] Collector logs show no permanent export failures


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otc-tail-sampling delete -f labs/new-features-3.11/UC-OTEL-02/telemetrygen.yml
oc delete -k labs/new-features-3.11/UC-OTEL-02
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slide 14


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-01](../UC-OTEL-01/README.md)

