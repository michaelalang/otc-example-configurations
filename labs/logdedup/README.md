# LAB-L20 — Log deduplication

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Evaluate logdedup processor using upstream contrib collector image (not RHBOT-supported).

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

logdedup processor on opentelemetry-collector-contrib image as sidecar.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Repeated identical log lines flood backends during incident loops.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

telemetrygen emits duplicate errors; collector exports single deduped record with log_count.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed (sidecar uses contrib image)
- docker.io and ghcr.io access


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otclogdedup | otclogdedup |
| Deployment | logdedup with OTC sidecar | otclogdedup |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/logdedup
oc -n otclogdedup logs deploy/logdedup -c otc-container -f
```

### Verification

_No commands._


### Expected outcomes

- Confirm log_count attribute on deduped log records


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Single log record with log_count reflecting batch of duplicates
- [ ] Dedup processor active in sidecar logs


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/logdedup
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-01 (3.12)](../new-features-3.12/UC-OTEL-01/README.md) — syslog ingest with `log_dedup`

