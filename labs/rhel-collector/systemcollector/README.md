# LAB-L9 — RHEL system collector

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Install RHBOT opentelemetry-collector RPM on RHEL with custom journal and spool configuration.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector RPM on RHEL forwarding host logs and metrics via OTLP.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Legacy RHEL hosts are outside Kubernetes but must participate in centralized observability.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

RPM-based collector on RHEL VM spools to /queue and exports to central OTLP endpoint.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHEL VM with valid subscription
- Superuser on RHEL host
- OTLP receiver endpoint (debug collector optional)


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

_See manifests in this directory._


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
On RHEL host: sudo dnf install -y opentelemetry-collector
Copy labs/rhel-collector/systemcollector/otc.yml to /etc/opentelemetry-collector/configs/
sudo systemctl enable --now opentelemetry-collector
```

### Verification

```bash
sudo systemctl status opentelemetry-collector
```


### Expected outcomes

- Confirm OTLP exporter reaches your receiver endpoint


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Collector service active on RHEL host
- [ ] Host logs or metrics visible at downstream OTLP receiver


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
sudo systemctl stop opentelemetry-collector
sudo dnf remove -y opentelemetry-collector
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- RHBOT RPM documentation on docs.redhat.com


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

