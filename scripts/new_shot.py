#!/usr/bin/env python3
"""Scaffold a new shot folder under shots/<sequence>/<shot>/ from shots/_template/."""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOTS_DIR = ROOT / "shots"
TEMPLATE_DIR = SHOTS_DIR / "_template"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sequence", help="Sequence/episode slug (e.g. ep01, seq01)")
    parser.add_argument("shot", help="Shot slug (e.g. sh010, sh020)")
    args = parser.parse_args()

    for label, value in (("sequence", args.sequence), ("shot", args.shot)):
        if not NAME_RE.match(value):
            print(f"[ERROR] Invalid {label} name {value!r}; use lowercase a-z, 0-9, '-', '_'.", file=sys.stderr)
            return 2

    if not TEMPLATE_DIR.is_dir():
        print(f"[ERROR] Missing template directory: {TEMPLATE_DIR}", file=sys.stderr)
        return 1

    dest = SHOTS_DIR / args.sequence / args.shot
    if dest.exists():
        print(f"[ERROR] Shot already exists: {dest.relative_to(ROOT)}", file=sys.stderr)
        return 1

    shutil.copytree(TEMPLATE_DIR, dest)
    notes = dest / "README.md"
    if not notes.exists():
        notes.write_text(
            f"# {args.sequence} / {args.shot}\n\n"
            f"- **Main animation file:** `anim/{args.sequence}_{args.shot}_anim.blend`\n"
            f"- **Lighting file:** `lighting/{args.sequence}_{args.shot}_lighting.blend`\n"
            f"- **Compositing file:** `comp/{args.sequence}_{args.shot}_comp.blend`\n"
            f"- **Frame range:** TBD\n"
            f"- **Notes:**\n",
            encoding="utf-8",
        )
    print(f"[OK] Created shot at {dest.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
