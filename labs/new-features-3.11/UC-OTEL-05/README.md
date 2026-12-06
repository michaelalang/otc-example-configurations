# UC-OTEL-05 — Prometheus Remote Write exporter

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Push host metrics from RHBOT collector to Prometheus via GA prometheus_remote_write exporter.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

GA `prometheus_remote_write` exporter with `host_metrics` receiver.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Operating per-collector Prometheus scrape configs does not scale for many OpenTelemetryCollector instances.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Collector scrapes host CPU/memory and remote-writes to central Prometheus `/api/v1/write`.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT OpenTelemetry Operator installed


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-prom-remote-write | otc-prom-remote-write |
| Deployment | prometheus | otc-prom-remote-write |
| OpenTelemetryCollector | prom-remote-write | otc-prom-remote-write |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-05
oc -n otc-prom-remote-write wait --for=condition=Available deployment/prometheus --timeout=300s
oc -n otc-prom-remote-write wait --for=condition=Available deployment/prom-remote-write-collector --timeout=300s
```

### Verification

```bash
sleep 20
oc -n otc-prom-remote-write exec deploy/prometheus -- wget -qO- 'http://localhost:9090/api/v1/query?query=up' | grep success
oc -n otc-prom-remote-write logs deploy/prom-remote-write-collector | grep prometheus_remote_write
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Prometheus query API returns success
- [ ] Host metrics series visible in Prometheus (e.g. node metrics or otelcol_process_uptime)
- [ ] No persistent remote write errors in collector logs


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-OTEL-05
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 21–23
- https://prometheus.io/docs/prometheus/latest/feature_flags/#remote-write-receiver


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L15](../../deltactocumulativeprocessor/README.md)

