# UC-OTEL-07 — Kubernetes leader elector extension

## Summary

Deploy RHBOT as a worker-node DaemonSet that watches Kubernetes Events in one namespace and validate that only the elected leader collector exports each event once (no duplicates across replicas).

## Feature

Contrib [`k8s_leader_elector`](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/extension/k8sleaderelector) extension paired with the `k8s_events` receiver `k8s_leader_elector` setting so a single active instance handles the watch pipeline in HA DaemonSet deployments.

## Problem

Running `k8s_events` as a DaemonSet without leader election causes every collector pod on every worker to watch and export the same namespace Events, producing duplicate log records and inflated downstream cost.

## Use case

A platform team deploys event collectors on all worker nodes for resiliency but must guarantee each Kubernetes Event in a tenant namespace is forwarded exactly once to Loki or a SIEM.

## Prerequisites

- RHBOT OpenTelemetry Operator installed
- At least **two worker nodes** (`node-role.kubernetes.io/worker`) to observe multiple DaemonSet replicas and confirm deduplication
- Namespace admin (or cluster admin) to apply Role/RoleBinding in `otc-k8s-leader`

## OpenShift resources

| Kind | Name | Namespace |
|------|------|-----------|
| Namespace | otc-k8s-leader | otc-k8s-leader |
| ServiceAccount | otlp | otc-k8s-leader |
| Role / RoleBinding | k8s-events-watcher, k8s-leader-elector | otc-k8s-leader |
| OpenTelemetryCollector | k8s-leader | otc-k8s-leader |
| Lease | k8s-events-leader | otc-k8s-leader |
| Pod | event-trigger | otc-k8s-leader |

## Instructions

Run all commands from the repository root (`hackaton-rhbot/`).

### Deploy

```bash
oc create -k labs/new-features-3.11/UC-OTEL-07
oc -n otc-k8s-leader rollout status statefulset/k8s-leader-collector --timeout=300s
```

Confirm multiple collector pods are scheduled:

```bash
oc -n otc-k8s-leader get pods -l app.kubernetes.io/component=opentelemetry-collector
```

Confirm the lease is existing and hold by only one of the pods
```bash
oc -n otc-k8s-leader logs -l app.kubernetes.io/name=k8s-leader-collector --tail=-1 | grep 'Starting k8s leader elector with UUID'
oc -n otc-k8s-leader get lease k8s-events-leader
```

### Verification

Trigger a fresh Event in the watched namespace:

```bash
oc -n otc-k8s-leader create -f labs/new-features-3.11/UC-OTEL-07/event-trigger.yml
oc -n otc-k8s-leader wait --for=condition=Ready pod/event-trigger --timeout=120s
```

Inspect the leader lease and identify which pod holds it:

```bash
oc -n otc-k8s-leader get lease k8s-events-leader -o yaml
oc -n otc-k8s-leader logs -l app.kubernetes.io/name=k8s-leader-collector --tail=-1 | grep 'Starting k8s leader elector with UUID'
```

Pick the newest Event UID from the API and count how many collector pods logged it:

```bash
EVENT_UID=$(oc -n otc-k8s-leader get events \
  --field-selector involvedObject.name=event-trigger \
  --sort-by=.lastTimestamp \
  -o jsonpath='{.items[-1].metadata.uid}')
echo "Event UID: ${EVENT_UID}"

for pod in $(oc -n otc-k8s-leader get pods \
  -l app.kubernetes.io/component=opentelemetry-collector \
  -o jsonpath='{.items[*].metadata.name}'); do
  count=$(oc -n otc-k8s-leader logs "$pod" --tail=1000 2>/dev/null | grep -c "$EVENT_UID" || true)
  echo "$pod: $count"
done

TOTAL=$(oc -n otc-k8s-leader logs \
  -l app.kubernetes.io/component=opentelemetry-collector \
  --tail=1000 2>/dev/null | grep -c "$EVENT_UID" || true)
echo "Total occurrences across all collectors: $TOTAL"
```

### Expected outcomes

- DaemonSet runs one collector pod per worker node (workers only, via `nodeSelector`)
- A `coordination.k8s.io/v1` Lease named `k8s-events-leader` exists with a single `holderIdentity`
- Each triggered Event UID appears in **exactly one** collector pod log (`TOTAL=1`)
- Non-leader collector pods show `0` matches for the same Event UID
- Debug output includes `k8s.event.*` attributes and `openshift_log_type=events`

## Acceptance criteria

- [ ] Collector deploys as DaemonSet with `node-role.kubernetes.io/worker` nodeSelector
- [ ] `k8s_leader_elector` extension and receiver wiring are present in the collector config
- [ ] Leader lease is acquired and only one holder is active
- [ ] A namespace Event is exported once across all collector pods (no duplication)
- [ ] `event-trigger` pod generates observable Events in `otc-k8s-leader`

## Cleanup

```bash
oc -n otc-k8s-leader delete -f labs/new-features-3.11/UC-OTEL-07/event-trigger.yml --ignore-not-found
oc delete -k labs/new-features-3.11/UC-OTEL-07
```

## References

- [Kubernetes Leader Elector extension README](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/extension/k8sleaderelector/README.md)
- [Kubernetes Events receiver README](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/receiver/k8seventsreceiver/README.md)

## Related exercises

- [UC-OTEL-03](../UC-OTEL-03/README.md) — GA k8s_objects / k8s_events without leader election
- [LAB-L16](../../k8sevents/README.md) — k8s_events receiver basics
