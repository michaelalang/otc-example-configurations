# UC-TEMPO-03 — Tempo cluster TLS policy

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Enable openshift.clusterTLSPolicy feature gate on Tempo Operator subscription.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Tempo Operator `openshift.clusterTLSPolicy` FEATURE_GATES reads APIServer TLS profile for all Tempo components.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Per-TempoStack TLS tuning is required when cluster moves to Modern TLS profile.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Enable feature gate once; all Tempo gateways and distributors align with cluster TLS policy automatically.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Tempo Operator subscription in openshift-operators (adjust name if different)
- Cluster admin to patch Subscription


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | tempo-cluster-tls | tempo-cluster-tls |
| TempoStack | cluster-tls | tempo-cluster-tls |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

patch your ClusterAPI to a more restrictive configuration than `Intermediate` like `Modern`.

```
oc patch apiserver cluster --type=merge -p '{"spec":{"tlsSecurityProfile":{"modern":{},"type":"Modern"}}}'
```

**NOTE** it will take some time to update the setting in your cluster depending on it's size.

```bash
oc -n openshift-tempo-operator patch subscription.operators.coreos.com tempo-product --type merge -p '{"spec":{"config":{"env":[{"name":"FEATURE_GATES","value":"openshift.clusterTLSPolicy"}]}}}'
oc create -k labs/new-features-3.11/UC-TEMPO-03
oc -n tempo-cluster-tls exec -ti deploy/minio -- /bin/bash -c 'mc alias set local http://127.0.0.1:9000 ${MINIO_ROOT_USER} ${MINIO_ROOT_PASSWORD} && mc mb local/tempo'
oc -n tempo-cluster-tls wait --for=condition=Ready tempoStack/cluster-tls --timeout=600s
```

### Verification

```bash
oc get apiserver cluster -o jsonpath='{.spec.tlsSecurityProfile.type}{"\n"}'
oc logs -n openshift-tempo-operator deployment/tempo-operator-controller | grep -i tls
```

#### ensure services do honor ClusterProfile

pick one or iterate over all services with the TLS profile checks listed below

```
oc -n tempo-cluster-tls port-forward services/tempo-cluster-tls-distributor 3200:3200 &
```

```
echo | openssl s_client -connect 127.0.0.1:3200 -tls1_2 2>&1 | grep -i -E "error|failure|protocol|session"
```

You should see a Alert error number **70**
```
00D35B592E7F0000:error:0A00042E:SSL routines:ssl3_read_bytes:tlsv1 alert protocol version:ssl/record/rec_layer_s3.c:918:SSL alert number 70
```

TLS 1.1 and TLS 1.0 shall be rejected completely in the `modern` Profile

```
echo | openssl s_client -connect 127.0.0.1:3200 -tls1_1
echo | openssl s_client -connect 127.0.0.1:3200 -tls1
```

## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] Subscription patch applied without error
- [ ] TempoStack reconciles to Ready after gate enabled
- [ ] Operator logs reference cluster TLS profile adoption
- [ ] TempoStack pods to honor the TLS profile


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-TEMPO-03
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slide 31


## Related exercises

Cross-links to labs that extend or overlap the same capability.

- [UC-OTEL-00](../UC-OTEL-00/README.md)

