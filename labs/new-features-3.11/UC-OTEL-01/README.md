# UC-OTEL-01 — Probabilistic trace sampling

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Deploy RHBOT collector with GA probabilistic sampler at 50% and validate trace volume reduction.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

GA `probabilistic_sampler` processor with `sampling_percentage` and `hash_seed` for consistent decisions across replicas.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Full trace capture at high throughput is too expensive for Tempo storage and network cost.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Platform team samples 50% of traces from a microservices mesh; SREs retain statistically useful latency views in Tempo.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT OpenTelemetry Operator installed
- Pull access to `ghcr.io` for telemetrygen image


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-prob-sampling | otc-prob-sampling |
| OpenTelemetryCollector | prob-sampling | otc-prob-sampling |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-01
oc -n otc-prob-sampling wait --for=condition=Available deployment/prob-sampling-collector --timeout=300s
oc -n otc-prob-sampling create -f labs/new-features-3.11/UC-OTEL-01/telemetrygen.yml
```

### Verification

```bash
oc -n otc-prob-sampling logs deploy/prob-sampling-collector | grep otelcol.signal | grep traces | wc -l
```


### Expected outcomes

- Expect roughly half of 20 sent traces in debug output (statistical tolerance)


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Collector deploys with probabilistic_sampler at 50%
- [ ] Approximately 50% of trace export log lines vs sent count
- [ ] No exporter errors dropping all traces


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otc-prob-sampling delete -f labs/new-features-3.11/UC-OTEL-01/telemetrygen.yml
oc delete -k labs/new-features-3.11/UC-OTEL-01
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- OpenShift New Feature Enablement Presentation - Distributed Tracing 3.11.odp (slide 13)


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L3](../../reduce_volume/README.md)
- [UC-OTEL-02](../UC-OTEL-02/README.md)

