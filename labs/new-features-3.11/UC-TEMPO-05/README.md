# UC-TEMPO-05 — Tempo MCP server

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Enable MCP server template on TempoStack for AI and automation clients.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

TempoStack `spec.template.mcpServer.enabled` (Tempo Operator).

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

AI assistants need a standard protocol to query trace backends without custom integrations.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Enable MCP sidecar for COO AI Trace Summary and external MCP tooling.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Tempo Operator installed


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | tempo-mcp | tempo-mcp |
| TempoStack | mcp | tempo-mcp |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-TEMPO-05
oc -n tempo-mcp wait --for=condition=Available deployment/minio --timeout=300s
oc -n tempo-mcp wait --for=condition=Ready tempoStack/mcp --timeout=600s
```

### Verification

```bash
oc -n tempo-mcp get pods -l app.kubernetes.io/component=mcp-server
oc -n tempo-mcp get pods -o wide
```


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] TempoStack reconciles with mcpServer.enabled true
- [ ] MCP server pod or container present and Running


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-TEMPO-05
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slide 38


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-COO-02](../UC-COO-02/README.md)

