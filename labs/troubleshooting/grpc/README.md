# LAB-L19 — gRPC message size limits

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Diagnose and fix grpc max message size errors between RHBOT collectors.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

max_recv_msg_size_mib and batch processor tuning on OTLP gRPC pipelines.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Large batched telemetry exceeds default 4 MB gRPC limit and is dropped permanently.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Adjust receiver limit and batch sizes so telemetrygen large payloads succeed end-to-end.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- ghcr.io access for telemetrygen


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otcdebuggrpc | otcdebuggrpc |
| OpenTelemetryCollector | otc-sender + otc-receiver | otcdebuggrpc |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/troubleshooting/grpc
oc -n otcdebuggrpc create -f labs/troubleshooting/grpc/telemetrygen1.yml
oc -n otcdebuggrpc apply -f labs/troubleshooting/grpc/otc-sender-batch-limited.yml
oc -n otcdebuggrpc apply -f labs/troubleshooting/grpc/otc-receiver-grpc-sized.yml
```

### Verification

```bash
oc -n otcdebuggrpc logs deploy/otc-sender-collector | tail -20
oc -n otcdebuggrpc logs deploy/otc-receiver-collector
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Initial run shows ResourceExhausted errors at 4 MB default
- [ ] After tuning, receiver logs show successful trace/log export counts


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n otcdebuggrpc delete -f labs/troubleshooting/grpc/telemetrygen1.yml
oc -n otcdebuggrpc delete -f labs/troubleshooting/grpc/telemetrygen2.yml
oc delete -k labs/troubleshooting/grpc
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

