#!/usr/bin/env python3
"""Validate vendored agent skills under .agents/skills/."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
RUNNER = SKILLS_DIR / "blender-core" / "scripts" / "run_in_blender.py"


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta


def validate_skills() -> list[str]:
    errors: list[str] = []
    if not SKILLS_DIR.is_dir():
        return [f"Missing skills directory: {SKILLS_DIR}"]
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        return [f"No skill directories found in {SKILLS_DIR}"]
    for d in skill_dirs:
        md = d / "SKILL.md"
        if not md.is_file():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        meta = parse_frontmatter(md.read_text(encoding="utf-8"))
        if meta.get("name") != d.name:
            errors.append(f"{d.name}: frontmatter name {meta.get('name')!r} != directory name")
        if not meta.get("description"):
            errors.append(f"{d.name}: missing frontmatter description")
    if not RUNNER.is_file():
        errors.append(f"Missing Blender skill runner: {RUNNER}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-runner",
        action="store_true",
        help="Also invoke run_in_blender.py --list to verify the tool registry.",
    )
    args = parser.parse_args()

    errors = validate_skills()
    count = len([p for p in SKILLS_DIR.iterdir() if p.is_dir()]) if SKILLS_DIR.is_dir() else 0
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print(f"[OK] Validated {count} skills in {SKILLS_DIR.relative_to(ROOT)}")

    if args.check_runner:
        res = subprocess.run([sys.executable, str(RUNNER), "--list"], check=False)
        if res.returncode != 0:
            return res.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
