# Lab README scaffold

Optional helper for new exercises. **Documentation lives in each `labs/.../README.md`** — there is no central catalog to maintain.

Section definitions: [docs/EXERCISE_FORMAT.md](../docs/EXERCISE_FORMAT.md)

## Scaffold a new lab README

After adding Kustomize manifests under `labs/`, create a draft README with empty sections:

```bash
python3 tools/scaffold-lab-readme.py labs/my-lab --id LAB-L99 --title "Short exercise title"
```

Preview without writing a file:

```bash
python3 tools/scaffold-lab-readme.py labs/my-lab --id LAB-L99 --title "Short exercise title" --dry-run
```

Replace an existing README (destructive):

```bash
python3 tools/scaffold-lab-readme.py labs/my-lab --id LAB-L99 --title "Short exercise title" --force
```

The draft includes:

- All standard sections from [EXERCISE_FORMAT.md](../docs/EXERCISE_FORMAT.md)
- Placeholder text (`_TODO_`, checklists) to replace
- Starter `oc create -k` / `oc delete -k` blocks using your lab path

## After scaffolding

1. Fill in every section in the lab README.
2. Add a row to the index in [README.md](../README.md) (and [labs/README.md](../labs/README.md) if appropriate).
3. Test deploy, verification, and cleanup commands from the repository root.

No Python dependencies beyond the standard library.
