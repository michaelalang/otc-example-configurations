# LAB-L7 — Splunk HEC integration

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Forward OTLP logs to Splunk via HEC sidecar on Splunk deployment.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector sidecar exporting OTLP to Splunk HTTP Event Collector.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Security teams require logs in Splunk while apps emit OTLP.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

telemetrygen → RHBOT sidecar → Splunk index main sourcetype otlp_clean.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcsplunkhec | otcsplunkhec |
| Deployment | splunk-hec | otcsplunkhec |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/splunk-hec
oc -n otcsplunkhec create -f labs/splunk-hec/telemetrygen.yml
```

### Verification

```bash
oc -n otcsplunkhec port-forward service/splunk-hec 8000:8000
```


### Expected outcomes

- Search Splunk: index=main sourcetype=otlp_clean


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Splunk pod reaches ready with playbook complete log
- [ ] OTLP logs searchable in Splunk UI


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otcsplunkhec delete -f labs/splunk-hec/telemetrygen.yml
oc delete -k labs/splunk-hec
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

