# Exercise format specification

Every use case and hands-on lab in this repository follows the same document structure. **The exercise body lives in the lab directory `README.md`** — that file is the source of truth.

The repository root [README.md](../README.md) is an index of links; it does not duplicate full exercise text.

**New lab:** scaffold a draft README with placeholders:

```bash
python3 tools/scaffold-lab-readme.py labs/<path> --id <ID> --title "<title>"
```

See [tools/README.md](../tools/README.md).

**Product name:** Red Hat Build of OpenTelemetry is abbreviated **RHBOT** (not RHBO).

---

## Standard sections

### Summary

One sentence stating what the participant validates and which RHBOT / Tempo / COO capability is exercised.

### Feature

Names the specific component, processor, receiver, exporter, operator feature gate, or CR field introduced or promoted to GA in the 3.11 or 3.12 enablement scope. Tie the feature to the OpenTelemetry Collector or Tempo Operator version delivered with RHBOT where applicable. Use semantic-convention component type names (`otlp_http`, `file_log`, `k8s_objects`, not `otlphttp` / `filelog` / `k8sobjects`).

### Problem

Describes the customer or operational pain without the feature: cost, compliance risk, data loss, manual toil, or missing observability.

### Use case

A concrete scenario (team, workload, policy) that motivates deploying this configuration in production on OpenShift.

### Prerequisites

Cluster permissions, installed operators, registry access, optional external systems (Prometheus OTLP flags, Cert-Manager, COO, ZTWIM), and any namespace or SCC constraints.

### OpenShift resources

Table or list of Namespaces, `OpenTelemetryCollector`, `TempoStack`, `ObservabilityInstaller`, Deployments, Secrets, Routes, ClusterRoles, and other objects created by `oc create -k`.

### Instructions

Step-by-step commands using **OpenShift CLI syntax** (`oc`). Run from the repository root unless noted. Use `oc wait` for readiness. Separate deploy, optional traffic generation, and verification substeps.

### Verification

Commands and expected outcomes (log patterns, query results, UI checks) that prove the feature works.

### Acceptance criteria

Checklist used for hackathon scoring and pass/fail in the master CSV.

### Cleanup

`oc delete -k` and any extra `oc delete -f` for pods or subscriptions patched during the exercise.

### References

Red Hat docs, JIRA, enablement deck slides, and related exercises in this repo.

### Related exercises

Cross-links to labs that extend or overlap the same capability.

---

## Exercise ID conventions

| Prefix | Meaning | Example |
|--------|---------|---------|
| `UC-OTEL-*` | RHBOT / OpenTelemetry enablement use case | `UC-OTEL-01` |
| `UC-TEMPO-*` | Tempo Operator enablement use case | `UC-TEMPO-04` |
| `UC-COO-*` | Cluster Observability Operator use case | `UC-COO-01` |
| `LAB-L*` | General hackathon lab from `labs/` | `LAB-L1` |

---

## Deploy pattern

```bash
git clone <this-repo-url>
cd hackaton-rhbot
oc create -k <path-to-lab>
```

Optional traffic:

```bash
oc -n <namespace> create -f <path-to-lab>/telemetrygen.yml
```

Cleanup:

```bash
oc delete -k <path-to-lab>
```
