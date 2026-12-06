# LAB-L11 — mTLS between collectors

Section guidance: [../../docs/EXERCISE_FORMAT.md](../../docs/EXERCISE_FORMAT.md)

## Summary

Deploy a client and server RHBOT collector that authenticate each other with Cert-Manager certificates issued from a shared CA, without mounting the server certificate on the client.

## Feature

Cert-Manager CA trust chain: a self-signed `Issuer` mints a CA `Certificate` (`isCA: true`); a second `Issuer` (`spec.ca.secretName`) signs the collector leaf certs. Collector TLS uses `ca_file` / `client_ca_file` from that CA (`ca.crt` in each leaf Secret), not the peer's `tls.crt`.

## Problem

Issuing leaf certificates from a `selfSigned` Issuer makes each cert its own trust anchor. The usual workaround is to copy the server Secret onto the client and treat `tls.crt` as the CA. That breaks rotation (the client must be remounted whenever the server cert renews) and is not a real PKI chain.

## Use case

A platform team terminates OTLP on a gateway collector and requires mTLS from sidecar or edge collectors. Both sides trust one CA; Cert-Manager rotates the 60-minute leaf certs independently. The client only needs its own Secret (`tls.crt`, `tls.key`, `ca.crt`).

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Cert-Manager Operator installed (Issuer / Certificate CRDs)
- Cluster permission to create namespaces, Issuers, and Certificates
- Optional: Reflector operator (leaf Secrets carry reflection-allowed annotations; this lab does not require cross-namespace copies)

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otccerts | otccerts |
| Issuer | selfsigned-issuer | otccerts |
| Certificate | mtls-ca | otccerts |
| Issuer | mtls-issuer (CA) | otccerts |
| Certificate | otc-server, otc-client | otccerts |
| Secret | mtls-ca, otc-server-certificate, otc-client-certificate | otccerts |
| OpenTelemetryCollector | otel-server, otel-client | otccerts |

Trust chain:

```
selfsigned-issuer  →  Certificate/mtls-ca (Secret/mtls-ca)
                         ↓
                    Issuer/mtls-issuer
                      ↓           ↓
            otc-server-certificate   otc-client-certificate
            (server auth)            (client auth)
            ca.crt = mtls-ca         ca.crt = mtls-ca
```

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/mtls
oc -n otccerts wait --for=condition=Ready certificate/mtls-ca --timeout=120s
oc -n otccerts wait --for=condition=Ready issuer/mtls-issuer --timeout=120s
oc -n otccerts wait --for=condition=Ready certificate/otc-server --timeout=120s
oc -n otccerts wait --for=condition=Ready certificate/otc-client --timeout=120s
oc -n otccerts wait --for=condition=Available deployment/otel-server-collector --timeout=300s
oc -n otccerts wait --for=condition=Available deployment/otel-client-collector --timeout=300s
```

### Verification

Confirm both leaf Secrets embed the same CA (not the server leaf):

```bash
oc -n otccerts get secret mtls-ca otc-server-certificate otc-client-certificate \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.data.ca\.crt}{"\n"}{end}'
oc -n otccerts get secret otc-server-certificate -o jsonpath='{.data.ca\.crt}' | base64 -d | openssl x509 -noout -subject -issuer
oc -n otccerts get secret otc-client-certificate -o jsonpath='{.data.ca\.crt}' | base64 -d | openssl x509 -noout -subject -issuer
```

`ca.crt` on both leaf Secrets must match `tls.crt` of `mtls-ca` (subject `CN=otc-mtls-ca`). The client pod must not mount `otc-server-certificate`:

```bash
oc -n otccerts exec deploy/otel-client-collector -c debug -- ls /etc/certs
```

Expect only `client/`. Authenticated OTLP HTTP (port 4318) with the client cert and CA:

```bash
oc -n otccerts exec deploy/otel-client-collector -c debug -- \
  curl -sS -o /dev/null -w "%{http_code}\n" \
  https://otel-server-collector.otccerts.svc:4318/v1/logs \
  -H 'Content-Type: application/json' -d '{}' \
  --cacert /etc/certs/client/ca.crt \
  --cert /etc/certs/client/tls.crt \
  --key /etc/certs/client/tls.key
```

Unauthenticated request (no client cert) must fail:

```bash
oc -n otccerts exec deploy/otel-client-collector -c debug -- \
  curl -sS -o /dev/null -w "%{http_code}\n" \
  https://otel-server-collector.otccerts.svc:4318/v1/logs \
  -H 'Content-Type: application/json' -d '{}' \
  --cacert /etc/certs/client/ca.crt
```

## Expected outcomes

- `Issuer/mtls-issuer` is a CA issuer (`spec.ca.secretName: mtls-ca`), not `selfSigned`
- Client exporters use `/etc/certs/client/ca.crt` to verify the server; they do not load the server Secret
- Server `client_ca_file` is the same CA, so only certs signed by `mtls-ca` are accepted
- curl with client cert + CA succeeds; curl with CA only (no client cert) fails with certificate required

## Acceptance criteria

- [ ] CA Certificate `mtls-ca` is Ready and `Issuer/mtls-issuer` references it
- [ ] Client and server leaf `ca.crt` values are identical and equal the CA cert
- [ ] Client collector mounts only `otc-client-certificate` (no `otc-server-certificate`)
- [ ] mTLS curl to OTLP HTTP 4318 succeeds with client cert and CA
- [ ] curl without a client cert is rejected

## Cleanup

```bash
oc delete -k labs/mtls
```

## References

- [cert-manager CA issuer](https://cert-manager.io/docs/configuration/ca/)
- [cert-manager CA bootstrap (selfSigned → CA)](https://cert-manager.io/docs/configuration/selfsigned/#bootstrapping-ca-issuers)
- OpenTelemetry Collector TLS / mTLS receiver and exporter settings

## Related exercises

- [LAB-L12](../ztwim/README.md) — SPIFFE/SPIRE identities instead of static Cert-Manager certs
