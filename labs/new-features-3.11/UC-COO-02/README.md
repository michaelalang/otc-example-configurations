# UC-COO-02 — AI Trace Summary

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Generate traces via RHBOT collector to Tempo with MCP enabled for COO Tracing UI AI summary.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

COO 1.4 AI Trace Summary with Tempo MCP server integration.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

On-call engineers spend excessive time reading span trees during incidents.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Produce sample traces in lab; evaluate AI Trace Summary in COO Tracing UI against MCP-enabled Tempo.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- COO 1.4+ with Tracing UI (or lab stack from UC-COO-01)
- RHBOT and Tempo Operators


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | coo-ai-traces | coo-ai-traces |
| TempoStack | ai-traces | coo-ai-traces |
| OpenTelemetryCollector | trace-producer | coo-ai-traces |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-COO-02
oc -n coo-ai-traces wait --for=condition=Ready tempoStack/ai-traces --timeout=600s
oc -n coo-ai-traces wait --for=condition=Available deployment/trace-producer-collector --timeout=300s
oc -n coo-ai-traces create -f labs/new-features-3.11/UC-COO-02/telemetrygen.yml
```

### Verification

```bash
oc -n coo-ai-traces get pods -l app.kubernetes.io/component=mcp-server
oc get route -n openshift-cluster-observability-operator
```


### Expected outcomes

- Open COO Tracing UI; select trace; run AI Trace Summary


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Traces exported to Tempo distributor
- [ ] MCP server pod running when enabled on TempoStack
- [ ] AI summary generates in UI when COO AI features configured


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n coo-ai-traces delete -f labs/new-features-3.11/UC-COO-02/telemetrygen.yml
oc delete -k labs/new-features-3.11/UC-COO-02
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 35–37


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-TEMPO-05](../UC-TEMPO-05/README.md)
- [UC-TEMPO-04](../UC-TEMPO-04/README.md)

