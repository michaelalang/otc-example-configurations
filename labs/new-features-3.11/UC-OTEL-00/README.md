# UC-OTEL-00 — Cluster TLS profile adherence

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Validate that the RHBOT OpenTelemetry Operator and collectors honor the cluster APIServer TLS security profile.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Cluster TLS profile adherence (TRACING-5846). Operator propagates min TLS version and cipher suites to operands and collector TLS settings.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Collectors and operators that ignore cluster TLS policy fail compliance audits and may negotiate weak ciphers on OTLP and metrics endpoints.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

A regulated customer sets APIServer `tlsSecurityProfile` to Modern; all RHBOT collectors must use TLS 1.3 ciphers without per-collector manual TLS tuning.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- OpenShift cluster with RHBOT OpenTelemetry Operator installed
- Cluster admin for reading APIServer CR and operator logs
- oc CLI authenticated as cluster-admin or sufficient read access


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-tls-profile | otc-tls-profile |
| OpenTelemetryCollector | tls-profile | otc-tls-profile |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-00
oc -n otc-tls-profile annotate service/tls-profile-collector service.beta.openshift.io/serving-cert-secret-name=tls-profile-collector
oc -n otc-tls-profile wait --for=condition=Available deployment/tls-profile-collector --timeout=300s
```

Manual annotation of the service is necessary until [TRACING-6716](https://redhat.atlassian.net/browse/TRACING-6716) is released.

### Cluster profile change

Set the Cluster profile to `Modern` **NOTE** will reconcile the cluster and node reboots are expected
```
oc patch apiserver cluster --type merge -p '{"spec":{"tlsSecurityProfile":{"type":"Modern","modern":{}}}}' 
```

### Verification

```bash
oc get apiserver cluster -o jsonpath='{.spec.tlsSecurityProfile}{"\n"}'
oc logs -n openshift-opentelemetry-operator deployment/opentelemetry-operator-controller-manager | grep -i tls-cluster-profile
oc -n otc-tls-profile get opentelemetrycollector tls-profile -o yaml | grep -E 'min_version|cipher_suites|tls:'
```


### Client Verification

```bash
oc -n otc-tls-profile exec -ti deploy/tls-profile-collector -c debug -- /bin/bash
ciphers-test.sh
```

## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Operator logs show resolved TLS cluster profile (min version, cipher suites)
- [ ] OpenTelemetryCollector spec or effective config reflects injected TLS settings where applicable
- [ ] Metrics or OTLP TLS endpoints negotiate ciphers consistent with cluster profile when TLS is enabled


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-OTEL-00
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- https://docs.redhat.com/en/documentation/red_hat_build_of_opentelemetry
- TRACING-5846


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-TEMPO-03](../UC-TEMPO-03/README.md)

