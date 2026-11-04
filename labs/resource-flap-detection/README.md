# LAB-L13 — Resource flap detection POC

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Convert audit logs to metrics for detecting API resource flapping (unsupported POC).

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

RHBOT collector reading audit logs with elevated SCC (lab POC only).

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Competing automation controllers cause rapid create/update/delete on the same resources.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Metrics from audit logs show user and resource involved in flapping API calls.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Cluster admin
- No openshift-logging deployed (explicit lab requirement)
- Prometheus OTLP endpoint configured in otc.yml


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | openshift-logging | openshift-logging |
| OpenTelemetryCollector | flap detection | openshift-logging |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/resource-flap-detection
oc -n openshift-cluster-observability-operator wait --for=condition=Available deployment.apps/monitoring --timeout=300s
oc -n openshift-logging create -f labs/resource-flap-detection/datasource.yml -f labs/resource-flap-detection/FlapDashboard.yml
oc -n openshift-logging create -f labs/resource-flap-detection/client.yml
```

### Verification

```bash
oc -n openshift-logging logs daemonset/flapper-collector --tail 1
```

* Open your OpenShift UI and navigate to:
    * **Observe**
        * **Dashboards(Perses)
            * select **Resource flapping** Dashboard

* Select in the **resource** field **shared-secret**

![Flap Dashboard screenshot](FlapDashboard.png)

### Expected outcomes

- Query Prometheus for audit-derived metrics


## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Collector runs with elevated permissions without crash loop
- [ ] Metrics or logs show API audit activity


## Cleanup

**NOTE** If you are running an openshift-logging stack already **DO NOT** execute the below statements

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc -n openshift-logging create -f labs/resource-flap-detection/datasource.yml -f labs/resource-flap-detection/FlapDashboard.yml
oc -n openshift-logging create -f labs/resource-flap-detection/client.yml
oc delete -k labs/resource-flap-detection
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

_None beyond cluster defaults._


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [LAB-L14](multi-cluster/README.md)

