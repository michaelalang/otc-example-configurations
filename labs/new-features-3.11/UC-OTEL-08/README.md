# UC-OTEL-08 — Headers setter extension with bearer token auth

## Summary

Deploy RHBOT with three `headers_setter` extensions that map client metadata `tenant_id` to the `X-Scope-OrgID` header, each chained with `bearertokenauth` as the exporter authenticator, and validate per-tenant routing to isolated tenant backends.

## Feature

Contrib [`headers_setter`](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/extension/headerssetterextension) extension with `from_context: tenant_id` → `X-Scope-OrgID`, `additional_auth: bearertokenauth`, and three named instances (`headers_setter/tenant1`, `headers_setter/tenant2`, `headers_setter/tenant3`) wired to `otlp_http` exporters.

## Problem

Multi-tenant observability backends (Tempo, Mimir, Loki) require the `X-Scope-OrgID` header plus bearer authentication on every export. Without the headers setter extension, operators must run separate collectors per tenant or hard-code tenant headers in exporter configs.

## Use case

A platform team receives OTLP from many tenants on one collector, routes by `tenant_id`, and forwards each tenant's telemetry to the correct backend with both `Authorization: Bearer …` and `X-Scope-OrgID: <tenant>` applied automatically.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Pull access to `ghcr.io` for telemetrygen
- Collector image includes `headers_setter`, `bearertokenauth`, and `routing` connector

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-headers-setter | otc-headers-setter |
| Secret | headers-setter-auth | otc-headers-setter |
| OpenTelemetryCollector | headers-setter | otc-headers-setter |
| OpenTelemetryCollector | tenant1, tenant2, tenant3 | otc-headers-setter |
| Pod | telemetrygen-tenant1 … tenant3 | otc-headers-setter |

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-08
oc -n otc-headers-setter wait --for=condition=Available deployment/headers-setter-collector --timeout=300s
oc -n otc-headers-setter wait --for=condition=Available deployment/tenant1-collector --timeout=300s
oc -n otc-headers-setter wait --for=condition=Available deployment/tenant2-collector --timeout=300s
oc -n otc-headers-setter wait --for=condition=Available deployment/tenant3-collector --timeout=300s
```

Confirm the chained auth and header mapping in the running config:

```bash
oc -n otc-headers-setter get opentelemetrycollector headers-setter -o yaml | \
  grep -E 'headers_setter/tenant|additional_auth|X-Scope-OrgID|from_context|bearertokenauth|authenticator'
```

### Verification

Send tenant1 telemetry (resource attribute + OTLP metadata header `tenant_id`):

```bash
oc -n otc-headers-setter create -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant1.yml
oc -n otc-headers-setter wait --for=condition=Ready pod/telemetrygen-tenant1 --timeout=120s
```

Tenant1 traffic must land only on the tenant1 backend:

```bash
oc -n otc-headers-setter logs deploy/tenant1-collector --tail=50 | grep -E 'tenant1|ResourceSpans|ResourceLogs'
oc -n otc-headers-setter logs deploy/tenant2-collector --tail=50 | grep -E 'tenant1|ResourceSpans' && echo FAIL || echo PASS: tenant2 silent
oc -n otc-headers-setter logs deploy/tenant3-collector --tail=50 | grep -E 'tenant1|ResourceSpans' && echo FAIL || echo PASS: tenant3 silent
```

Repeat for tenant2 and tenant3:

```bash
oc -n otc-headers-setter create -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant2.yml
oc -n otc-headers-setter wait --for=condition=Ready pod/telemetrygen-tenant2 --timeout=120s
oc -n otc-headers-setter logs deploy/tenant2-collector --tail=50 | grep tenant2

oc -n otc-headers-setter create -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant3.yml
oc -n otc-headers-setter wait --for=condition=Ready pod/telemetrygen-tenant3 --timeout=120s
oc -n otc-headers-setter logs deploy/tenant3-collector --tail=50 | grep tenant3
```

Confirm the gateway collector exported without auth errors:

```bash
oc -n otc-headers-setter logs deploy/headers-setter-collector --tail=100 | grep -iE 'error|unauth|401|403' && echo CHECK || echo PASS: no export auth errors
```

### Expected outcomes

- `headers_setter/tenant1`, `/tenant2`, `/tenant3` each declare `additional_auth: bearertokenauth` and map `from_context: tenant_id` to `X-Scope-OrgID`
- `otlp_http/tenant1`, `/tenant2`, `/tenant3` exporters use the matching `headers_setter/tenantN` as `auth.authenticator`
- OTLP receiver has `include_metadata: true`; batch processor preserves `metadata_keys: [tenant_id]`
- telemetrygen sends both `--otlp-attributes tenant_id=…` (routing) and `--otlp-header tenant_id=…` (header source)
- Each tenant's signals appear only on the matching tenant backend collector

## Acceptance criteria

- [ ] Three `headers_setter/tenantN` extensions chain `bearertokenauth` via `additional_auth`
- [ ] Each tenant exporter uses its matching `headers_setter/tenantN` authenticator
- [ ] Config maps `tenant_id` client metadata to `X-Scope-OrgID`
- [ ] tenant1 traffic reaches tenant1 backend only; tenant2/tenant3 backends silent for that run
- [ ] Same isolation holds when repeating for tenant2 and tenant3
- [ ] No bearer-token or export errors in headers-setter collector logs

## Cleanup

```bash
oc -n otc-headers-setter delete -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant1.yml --ignore-not-found
oc -n otc-headers-setter delete -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant2.yml --ignore-not-found
oc -n otc-headers-setter delete -f labs/new-features-3.11/UC-OTEL-08/telemetrygen-tenant3.yml --ignore-not-found
oc delete -k labs/new-features-3.11/UC-OTEL-08
```

## References

- [Headers Setter extension README](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/extension/headerssetterextension/README.md)
- [Bearer Token Auth extension README](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/extension/bearertokenauthextension/README.md)

## Related exercises

- [LAB-L2](../../routing/README.md) — multi-tenant routing without headers_setter
- [UC-TEMPO-04](../UC-TEMPO-04/README.md) — Tempo multi-tenant `X-Scope-OrgID`
