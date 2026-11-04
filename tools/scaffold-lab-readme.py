#!/usr/bin/env python3
"""Create a draft labs/.../README.md from the standard exercise sections."""

import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]

SECTIONS = (
    ("Summary", "_One sentence: what you validate and which RHBOT / Tempo / COO capability is exercised._"),
    ("Feature", "_Component, processor, receiver, exporter, operator gate, or CR field._"),
    ("Problem", "_Operational pain without this feature._"),
    ("Use case", "_Concrete production scenario on OpenShift._"),
    ("Prerequisites", "- _List cluster permissions, operators, registry access, and constraints._"),
    (
        "OpenShift resources",
        "| Kind | Name | Namespace |\n|------|------|-----------|\n| _TODO_ | | |",
    ),
    (
        "Instructions",
        "Run from the repository root (`hackaton-rhbot/`).\n\n"
        "### Deploy\n\n"
        "{deploy_block}\n\n"
        "### Verification\n\n"
        "```bash\n"
        "# oc -n <namespace> logs deploy/<collector-deployment>\n"
        "```\n\n"
        "### Expected outcomes\n\n"
        "- _Describe log patterns, queries, or UI checks._",
    ),
    (
        "Acceptance criteria",
        "- [ ] _Criterion 1_\n- [ ] _Criterion 2_",
    ),
    ("Cleanup", "{cleanup_block}"),
    ("References", "- _Red Hat docs, JIRA, enablement deck slides._"),
    ("Related exercises", "- _Links to related labs, e.g. `[LAB-L1](../ottl/README.md)`._"),
)


def normalize_lab_path(lab_path: str) -> pathlib.Path:
    path = pathlib.Path(lab_path)
    if path.is_absolute():
        try:
            path = path.relative_to(ROOT)
        except ValueError as exc:
            raise SystemExit(f"Lab path must be inside {ROOT}: {lab_path}") from exc
    path_str = path.as_posix()
    if not path_str.startswith("labs/"):
        raise SystemExit(f"Lab path must start with labs/: {path_str}")
    return path


def format_path(from_dir: pathlib.Path, to_parts: tuple[str, ...]) -> str:
    ups = [".."] * len(from_dir.parts)
    down = list(to_parts)
    return "/".join(ups + down)


def render_draft(exercise_id: str, title: str, lab_path: pathlib.Path) -> str:
    lab_posix = lab_path.as_posix()
    format_link = format_path(lab_path, ("docs", "EXERCISE_FORMAT.md"))
    deploy_block = f"```bash\noc create -k {lab_posix}\n```"
    cleanup_block = f"```bash\noc delete -k {lab_posix}\n```"

    lines = [
        f"# {exercise_id} — {title}",
        "",
        f"Section guidance: [{format_link}]({format_link})",
        "",
    ]
    for heading, body in SECTIONS:
        if "{deploy_block}" in body or "{cleanup_block}" in body:
            body = body.format(deploy_block=deploy_block, cleanup_block=cleanup_block)
        lines.extend([f"## {heading}", "", body, ""])
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a draft README.md in a lab directory (does not overwrite by default)."
    )
    parser.add_argument(
        "lab_path",
        help="Path under labs/, e.g. labs/ottl or labs/new-features-3.11/UC-OTEL-99",
    )
    parser.add_argument("--id", required=True, help="Exercise ID, e.g. LAB-L99 or UC-OTEL-99")
    parser.add_argument("--title", required=True, help="Short exercise title for the README heading")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing README.md in the lab directory",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the draft to stdout instead of writing a file",
    )
    args = parser.parse_args()

    lab_path = normalize_lab_path(args.lab_path)
    readme_path = ROOT / lab_path / "README.md"
    draft = render_draft(args.id.strip(), args.title.strip(), lab_path)

    if args.dry_run:
        sys.stdout.write(draft)
        return 0

    if readme_path.exists() and not args.force:
        print(
            f"Refusing to overwrite {readme_path.relative_to(ROOT)} "
            f"(use --force to replace)",
            file=sys.stderr,
        )
        return 1

    readme_path.parent.mkdir(parents=True, exist_ok=True)
    readme_path.write_text(draft)
    print(f"Wrote {readme_path.relative_to(ROOT)}")
    print("Fill in each section, then add a row to the index in README.md if this is a new exercise.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
