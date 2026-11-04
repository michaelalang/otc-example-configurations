# UC-OTEL-06 — Redaction processor PCI credit card masking

## Summary

Deploy RHBOT collector with the contrib `redaction` processor and validate that telemetrygen-injected primary account numbers (PANs) for every major card-network prefix are masked before export.

## Feature

Contrib [`redaction`](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/redactionprocessor) processor with `allow_all_keys`, `redact_all_types`, and `blocked_values` regex patterns for Visa, MasterCard, Amex, Discover, JCB, Diners Club, UnionPay, and Maestro BIN prefixes.

## Problem

Payment applications can accidentally emit full credit card numbers in span attributes. PCI DSS requires masking PANs in observability backends; unfiltered export creates compliance exposure.

## Use case

A platform team routes checkout-service traces through RHBOT before Tempo. Security requires every known card-network prefix to be masked in transit, including numeric (non-string) attribute values.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Pull access to `ghcr.io` for the telemetrygen image
- Collector image includes the contrib `redaction` processor

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-redaction | otc-redaction |
| OpenTelemetryCollector | redaction | otc-redaction |
| Pod | telemetrygen | otc-redaction |

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-06
oc -n otc-redaction wait --for=condition=Available deployment/redaction-collector --timeout=300s
oc -n otc-redaction create -f labs/new-features-3.11/UC-OTEL-06/telemetrygen.yml
oc -n otc-redaction wait --for=condition=Ready pod/telemetrygen --timeout=120s
```

### Verification

```bash
# No raw test PANs should appear in collector debug output
oc -n otc-redaction logs deploy/redaction-collector | grep -E \
  '4111111111111111|5555555555554444|2223000048400011|378282246310005|6011111111111117|3530111333300000|30569309025904|6200000000000005|6759649826438459' \
  && echo FAIL: unmasked PAN found || echo PASS: no raw PANs

# Masked payment.card values and audit attributes should be present
oc -n otc-redaction logs deploy/redaction-collector | grep 'payment.card' | grep '\*\*\*\*'
oc -n otc-redaction logs deploy/redaction-collector | grep 'redaction.masked.count'
```

### Expected outcomes

- Debug exporter shows `payment.card` values replaced with `****` (or equivalent masking) for all injected networks
- `redaction.masked.count` and `redaction.masked.keys` audit attributes appear on spans (`summary: debug`)
- `payment.network` labels (visa, mastercard, amex, …) remain readable for per-network verification
- Numeric PAN attribute (`payment.card=4111111111111111` without quotes) is also masked thanks to `redact_all_types: true`

## Acceptance criteria

- [ ] Collector deploys with `redaction` processor and credit-card `blocked_values` patterns
- [ ] No raw test PAN from telemetrygen appears in collector logs
- [ ] Each of the 10 telemetrygen containers (9 string PANs + 1 numeric PAN) produces masked output
- [ ] `redaction.masked.count` audit attribute is present on redacted spans

## Cleanup

```bash
oc -n otc-redaction delete -f labs/new-features-3.11/UC-OTEL-06/telemetrygen.yml
oc delete -k labs/new-features-3.11/UC-OTEL-06
```

## References

- [Redaction processor README](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/redactionprocessor/README.md)
- OpenShift New Feature Enablement Presentation - Distributed Tracing 3.11.odp

## Related exercises

- [UC-OTEL-01](../UC-OTEL-01/README.md) — another contrib processor sampling exercise
- [LAB-L1](../../ottl/README.md) — OTTL attribute transforms
