# UC-TEMPO-01 — Secret-backed Tempo configuration

## Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

Inject Redis cache password via TempoStack spec.envFrom and ${REDIS_PASSWORD} in extraConfig.

## Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 enablement scope.

Tempo Operator `spec.env` / `spec.envFrom` with `-config.expand-env=true` for secret placeholders in generated config.

## Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

Cache passwords in plaintext TempoStack CRs violate security policy and leak in GitOps repos.

## Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

External Redis for parquet-footer cache; password lives in Secret, CR shows `${REDIS_PASSWORD}` only.

## Prerequisites

Cluster permissions, installed operators, registry access, optional external systems, and any namespace or SCC constraints.

- Tempo Operator installed
- MinIO and Redis deployed by this lab (included)


## OpenShift resources

Namespaces, OpenTelemetryCollector, TempoStack, ObservabilityInstaller, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | tempo-env-injection | tempo-env-injection |
| Secret | tempo-cache-auth | tempo-env-injection |
| TempoStack | env-injection | tempo-env-injection |


## Instructions

Step-by-step commands using OpenShift CLI syntax (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness.

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-TEMPO-01
oc -n tempo-env-injection wait --for=condition=Available deployment/minio --timeout=300s
oc -n tempo-env-injection exec -ti deploy/minio -- /bin/bash -c 'mc alias set local http://127.0.0.1:9000 ${MINIO_ROOT_USER} ${MINIO_ROOT_PASSWORD} && mc mb local/tempo'
oc -n tempo-env-injection wait --for=condition=Available deployment/redis --timeout=300s
oc -n tempo-env-injection wait --for=condition=Ready tempoStack/env-injection --timeout=600s
oc -n tempo-env-injection create -f labs/new-features-3.11/UC-TEMPO-01/telemetrygen.yml
```

### Verification

```bash
oc -n tempo-env-injection get cm -l app.kubernetes.io/instance=env-injection,app.kubernetes.io/managed-by=tempo-operator -o yaml  | grep REDIS_PASSWORD
oc -n tempo-env-injection exec deploy/redis -- printenv REDIS_PASSWORD
oc -n tempo-env-injection exec deploy/redis -- redis-cli -a redis-hackathon-secret ping
oc -n tempo-env-injection exec deployments/tempo-env-injection-query-frontend -- printenv REDIS_PASSWORD
```

#### Query the Tempo querier-frontend HTTP API

```bash
oc -n tempo-env-injection port-forward service/tempo-env-injection-query-frontend 3200:3200 &
curl 'localhost:3200/api/search' -s | jq -r 
```

re-execute the Tempo HTTP API until redis shows some key/value

```
$ oc -n tempo-env-injection exec -ti deploy/redis -- redis-cli -a redis-hackathon-secret keys "*"
Warning: Using a password with '-a' or '-u' option on the command line interface may not be safe.
1) "single-tenant:4880312f-f38a-4209-aa97-bbc6720dd31a:bloom-0"
```

## Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master test matrix.

- [ ] ConfigMap shows ${REDIS_PASSWORD} placeholder not plaintext password
- [ ] Redis PING succeeds with lab password
- [ ] TempoStack reaches Ready
- [ ] Tempo HTTP API responses with telemetrygen injected traces

## Cleanup

`oc delete -k` and any extra deletes for pods or subscriptions patched during the exercise.

```bash
oc delete -k labs/new-features-3.11/UC-TEMPO-01
```


## References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

- Enablement deck slides 28–29


## Related exercises

Cross-links to labs that extend or overlap the same capability.

_None._

