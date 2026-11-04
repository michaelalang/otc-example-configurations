# UC-TEMPO-04 — Grafana and Tempo with OpenShift OAuth

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Multi-tenant TempoStack with gateway, trace export via RHBOT collector, and Grafana OAuth pass-through.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

TempoStack tenants.mode openshift, gateway enabled; Grafana oauthPassThru for TraceQL.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Shared static tokens for Tempo access violate OpenShift RBAC and rotation policy.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Developers log into Grafana via OpenShift OAuth; bearer token forwarded to Tempo gateway for TraceQL.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- RHBOT and Tempo Operators installed
- OAuth client secret configured in grafana-oauth-secret (REPLACE_OAUTH_CLIENT_SECRET)
- Cluster domain patched into grafana-config before Grafana login test


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | tempo-grafana-oauth | tempo-grafana-oauth |
| TempoStack | grafana-oauth | tempo-grafana-oauth |
| OpenTelemetryCollector | tempo-exporter | tempo-grafana-oauth |
| Route | grafana | tempo-grafana-oauth |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

**NOTE** ensure to first adjust the basedomain in `grafana-config.yml` and `oauthclient.yml`

```bash
oc create -k labs/new-features-3.11/UC-TEMPO-04
oc -n tempo-grafana-oauth wait --for=condition=Ready tempoStack/grafana-oauth --timeout=600s
oc -n tempo-grafana-oauth wait --for=condition=Available deployment/tempo-exporter-collector --timeout=300s
oc -n tempo-grafana-oauth wait --for=condition=Ready tempoStack/grafana-oauth --timeout=600s
oc -n tempo-grafana-oauth create -f labs/new-features-3.11/UC-TEMPO-04/telemetrygen.yml
```

### Verification

```bash
oc -n tempo-grafana-oauth get route grafana -o jsonpath='https://{.spec.host}{"\n"}'
```


### Expected outcomes

- Log in via Route; run TraceQL in Tempo (Production) datasource


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Traces reach Tempo distributor via RHBOT collector
- [ ] Grafana Route accessible
- [ ] TraceQL returns telemetrygen traces after OAuth login (when OAuth client configured)
- [ ] Trace details **NOT** accessible in Grafana due to `rbac:true`


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n tempo-grafana-oauth delete -f labs/new-features-3.11/UC-TEMPO-04/telemetrygen.yml
oc delete -k labs/new-features-3.11/UC-TEMPO-04
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 32–33, 41


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-COO-02](../UC-COO-02/README.md)

