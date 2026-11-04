# UC-TEMPO-02 — Storage TLS ca-bundle.crt

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Use OpenShift trusted CA injection (ca-bundle.crt) for Tempo S3 storage TLS.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Tempo storage TLS ConfigMaps accept `ca-bundle.crt` from `config.openshift.io/inject-trusted-cabundle` label.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Object storage behind cluster egress proxy requires custom CA; manual cert copying is error-prone.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

Label ConfigMap for cluster CA injection; reference via `spec.storage.tls.caName` on TempoStack.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Tempo Operator installed


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | tempo-ca-bundle | tempo-ca-bundle |
| ConfigMap | tempo-storage-ca | tempo-ca-bundle |
| TempoStack | ca-bundle | tempo-ca-bundle |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-TEMPO-02
oc -n tempo-ca-bundle wait --for=condition=Available deployment/minio --timeout=300s
oc -n tempo-ca-bundle exec -ti deploy/minio -- /bin/bash -c 'mc alias set local https://127.0.0.1:9000 ${MINIO_ROOT_USER} ${MINIO_ROOT_PASSWORD} && mc mb local/tempo'
oc -n tempo-ca-bundle wait --for=condition=Ready tempoStack/ca-bundle --timeout=600s
oc -n tempo-ca-bundle create -f labs/new-features-3.11/UC-TEMPO-02/telemetrygen.yml
```

### Verification

```bash
oc -n tempo-ca-bundle get configmap tempo-storage-ca  -o jsonpath='{.data.service-ca\.crt}'
```

Query the Tempo querier-frontend HTTP API

```
oc -n tempo-ca-bundle port-forward service/tempo-ca-bundle-query-frontend 3200:3200 &
curl 'localhost:3200/api/search' -s | jq -r 
```

Check the tempo compactor uploaded the data into the bucket
```
oc -n tempo-ca-bundle exec -ti deploy/minio -- /bin/bash -c 'mc ls local/tempo -r'
```

## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] ca-bundle.crt key populated in ConfigMap
- [ ] TempoStack Ready with storage TLS enabled
- [ ] Tempo pods running without TLS handshake errors to MinIO
- [ ] Tempo compactor uploads are visible in the bucket


## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-TEMPO-02
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 30–31


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

