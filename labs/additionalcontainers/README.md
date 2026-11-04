# LAB-L4 — Debug sidecar container

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Run OpenShift CLI debug container alongside RHBOT collector for connectivity tests.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

OpenTelemetryCollector `additionalContainers` for operational debugging.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Troubleshooting exporter connectivity from inside collector network namespace is difficult without tooling.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Exec into debug container to curl OTLP HTTP endpoint and external URLs from collector pod.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcaddcontainers | otcaddcontainers |
| OpenTelemetryCollector | otc | otcaddcontainers |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/additionalcontainers
oc -n otcaddcontainers wait --for=condition=Available deployment/otc-collector --timeout=300s
```

### Verification

```bash
oc -n otcaddcontainers exec deploy/otc-collector -c debug -- curl -I https://www.redhat.com
oc -n otcaddcontainers exec deploy/otc-collector -c debug -- curl http://127.0.0.1:4318/v1/logs -X POST -d '{}' -H 'Content-Type: application/json'
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] curl returns HTTP 200 for external URL
- [ ] OTLP HTTP returns partialSuccess JSON for local POST


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/additionalcontainers
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

