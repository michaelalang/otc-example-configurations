# LAB-L11 — mTLS between collectors

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Deploy RHBOT client and server collectors with Cert-Manager mTLS on OTLP gRPC.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Collector TLS and mTLS configuration with cert rotation via Cert-Manager and Reflector.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Telemetry must be encrypted and mutually authenticated between tiers.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

otc-client sends logs to otc-server over mTLS; unauthorized curl without client cert fails.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT Operator installed
- Cert-Manager and Reflector operators


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otccerts | otccerts |
| OpenTelemetryCollector | otel-client + otel-server | otccerts |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/mtls
oc -n otccerts wait --for=condition=Available deployment/otel-server-collector --timeout=300s
```

### Verification

```bash
oc -n otccerts exec deploy/otel-client-collector -c debug -- curl https://otel-server-collector.otccerts.svc:4317/v1/logs -v -d '{}' -H 'Content-Type: application/json' --cacert /etc/certs/client/ca.crt --cert /etc/certs/client/tls.crt --key /etc/certs/client/tls.key
oc -n otccerts exec deploy/otel-client-collector -c debug -- curl https://otel-server-collector.otccerts.svc:4317/v1/logs -k
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] mTLS curl succeeds with client certificate
- [ ] curl without client cert fails with certificate required alert


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/mtls
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

