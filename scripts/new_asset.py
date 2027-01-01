#!/usr/bin/env python3
"""Scaffold a reusable asset folder under assets/<category>/<name>/."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ("characters", "props", "sets", "materials", "geometry_nodes")
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("category", choices=CATEGORIES, help="Asset category")
    parser.add_argument("name", help="Asset slug (e.g. hero_bot, wooden_chair)")
    args = parser.parse_args()

    if not NAME_RE.match(args.name):
        print(f"[ERROR] Invalid asset name {args.name!r}; use lowercase a-z, 0-9, '-', '_'.", file=sys.stderr)
        return 2

    dest = ROOT / "assets" / args.category / args.name
    if dest.exists():
        print(f"[ERROR] Asset already exists: {dest.relative_to(ROOT)}", file=sys.stderr)
        return 1

    subdirs = ("textures", "references") if args.category in ("characters", "props", "sets") else ("references",)
    for sub in subdirs:
        (dest / sub).mkdir(parents=True, exist_ok=True)
        (dest / sub / ".gitkeep").touch()

    prefix = {"characters": "CHR", "props": "PRP", "sets": "SET", "materials": "MAT", "geometry_nodes": "GN"}[args.category]
    (dest / "README.md").write_text(
        f"# {prefix}_{args.name}\n\n"
        f"- **Category:** `{args.category}`\n"
        f"- **Master file:** `{args.name}.blend`\n"
        f"- **Status:** WIP\n"
        f"- **Notes:**\n",
        encoding="utf-8",
    )
    print(f"[OK] Created asset at {dest.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
