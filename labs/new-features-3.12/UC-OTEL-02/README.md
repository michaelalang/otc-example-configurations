# UC-OTEL-02 — Webhook event receiver

Section guidance: [../../../docs/EXERCISE_FORMAT.md](../../../docs/EXERCISE_FORMAT.md)

## Summary

Accept authenticated HTTP webhook payloads as logs with the `webhook_event` receiver and collapse noisy repeats with `log_dedup`.

## Feature

Contrib `webhook_event` receiver (`path: /otc/webhooks`, required `Authorization` header, headers copied to attributes) plus `log_dedup` on `header.X-Client-Ip` and `header.User-Agent`. Collector image `docker.io/otel/opentelemetry-collector-contrib:0.161.0`.

## Problem

SaaS and GitOps tools emit HTTP webhooks that are not syslog or OTLP. Without a dedicated receiver, teams write sidecars just to land those events in the observability pipeline, and retry storms duplicate the same payload.

## Use case

A platform team exposes a collector endpoint for GitHub or ServiceNow webhooks. Only requests with the shared bearer token are accepted; headers become log attributes; retries in a 10s window are counted instead of stored many times.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- Pull access to `docker.io` for the contrib collector image
- Pull access to `registry.access.redhat.com` for the UBI curl Job
- Cluster permission to create namespaces and `OpenTelemetryCollector` CRs

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-webhook | otc-webhook |
| OpenTelemetryCollector | webhook | otc-webhook |
| Job | webhook-event | otc-webhook |

The Job is created in the traffic-generation step, not by `oc create -k`.

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.12/UC-OTEL-02
oc -n otc-webhook wait --for=condition=Available deployment/webhook-collector --timeout=300s
```

### Generate a webhook event

The receiver requires `Authorization: Bearer ac20c43f-e0ae-40e0-a551-09dd5e736faa` (lab demo token from `otc.yml`).

```bash
oc -n otc-webhook create -f labs/new-features-3.12/UC-OTEL-02/webhook-event.yml
oc -n otc-webhook wait --for=condition=complete job/webhook-event --timeout=120s
```

Requests without the header must be rejected. Optional negative test:

```bash
oc -n otc-webhook run webhook-unauth --rm -it --image=registry.access.redhat.com/ubi9/ubi --restart=Never -- \
  curl -sS -o /dev/null -w "%{http_code}\n" -X POST http://webhook-collector:8080/otc/webhooks \
  -H "Content-Type: application/json" -d '{"event":"denied"}'
```

### Verification

```bash
oc -n otc-webhook logs deploy/webhook-collector --tail=200
```

Confirm a log record for `user.login` / `alice`, header attributes (`header.Authorization`, `header.User-Agent` when present), and `log_count` if the Job is re-run within 10s.

## Expected outcomes

- POST to `/otc/webhooks` with the required bearer token is ingested as a log
- POST without the header fails
- Webhook HTTP headers appear as log attributes
- Duplicate payloads in the `log_dedup` interval collapse to one record

## Acceptance criteria

- [ ] Collector deploys with `webhook_event` on port 8080
- [ ] Authenticated Job completes and debug logs show the JSON body
- [ ] Unauthenticated POST is rejected
- [ ] `log_dedup` is active on client IP and User-Agent header attributes

## Cleanup

```bash
oc -n otc-webhook delete job webhook-event --ignore-not-found
oc delete -k labs/new-features-3.12/UC-OTEL-02
```

## References

- [Webhook event receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/webhookeventreceiver)
- [Log dedup processor](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/logdedupprocessor)

## Related exercises

- [UC-OTEL-01](../UC-OTEL-01/README.md) — syslog ingest with `log_dedup`
- [LAB-L20](../../logdedup/README.md) — log deduplication sidecar
