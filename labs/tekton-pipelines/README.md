# LAB-L8 — Tekton pipeline log capture

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Capture ephemeral OpenShift Pipelines pod logs via RHBOT for Loki and Splunk paths.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector in openshift-logging namespace with Tekton enrichment pattern.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Ephemeral build pods destroy logs before long-term retention.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Fork enriched pipeline logs to local Loki and remote Splunk for compliance.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- OpenShift Pipelines optional for full scenario


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | openshift-logging | openshift-logging |
| OpenTelemetryCollector | tekton pipeline OTC | openshift-logging |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/tekton-pipelines
oc apply -f labs/tekton-pipelines/tekton-config.yml --server-side=true
```

### Verification

```bash
oc get pods -n openshift-logging
oc logs -n openshift-logging -l app.kubernetes.io/component=opentelemetry-collector --tail=50
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Tekton config applied server-side without error
- [ ] Collector pods running in openshift-logging


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/tekton-pipelines
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

