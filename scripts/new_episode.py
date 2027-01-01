#!/usr/bin/env python3
"""Scaffold a new story/episode folder under episodes/<slug>/ from episodes/_template/."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODES_DIR = ROOT / "episodes"
TEMPLATE_DIR = EPISODES_DIR / "_template"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", help="Episode slug (e.g. ep01, poc_lantern)")
    parser.add_argument("--title", default="", help="Optional human-readable title")
    parser.add_argument("--fps", type=int, default=24, help="Target frame rate (default: 24)")
    parser.add_argument("--aspect", choices=("16:9", "9:16", "1:1"), default="16:9", help="Target aspect ratio")
    args = parser.parse_args()

    if not NAME_RE.match(args.episode):
        print(f"[ERROR] Invalid episode slug {args.episode!r}; use lowercase a-z, 0-9, '-', '_'.", file=sys.stderr)
        return 2

    if not TEMPLATE_DIR.is_dir():
        print(f"[ERROR] Missing template directory: {TEMPLATE_DIR}", file=sys.stderr)
        return 1

    dest = EPISODES_DIR / args.episode
    if dest.exists():
        print(f"[ERROR] Episode already exists: {dest.relative_to(ROOT)}", file=sys.stderr)
        return 1

    shutil.copytree(TEMPLATE_DIR, dest)
    title = args.title.strip() or args.episode

    (dest / "story" / "synopsis.md").write_text(
        f"# {title}\n\n"
        f"- **Episode ID:** `{args.episode}`\n"
        f"- **Format:** {args.aspect} @ {args.fps} fps\n"
        f"- **Runtime target:** TBD\n"
        f"- **Style / mood:** TBD\n\n"
        f"## Logline\n\n"
        f"One-sentence summary of the story.\n",
        encoding="utf-8",
    )

    (dest / "story" / "script.md").write_text(
        f"# {title} — Script\n\n"
        f"## Scene 1 — INT./EXT. LOCATION — TIME\n\n"
        f"Action description.\n\n"
        f"**CHARACTER**\n"
        f"Dialogue line goes here.\n",
        encoding="utf-8",
    )

    shot_list = {
        "episode": args.episode,
        "title": title,
        "fps": args.fps,
        "aspect_ratio": args.aspect,
        "shots": [
            {
                "id": "sh010",
                "scene": 1,
                "description": "Establishing shot.",
                "camera": "CAM_Main",
                "characters": [],
                "dialogue_ids": [],
                "frame_start": 1,
                "frame_end": args.fps * 5,
                "status": "planned",
            }
        ],
    }
    (dest / "story" / "shot_list.json").write_text(
        json.dumps(shot_list, indent=2) + "\n",
        encoding="utf-8",
    )

    dialogue_manifest = {
        "episode": args.episode,
        "fps": args.fps,
        "lines": [
            {
                "id": "line_001",
                "shot_id": "sh010",
                "speaker": "CHARACTER",
                "emotion": "neutral",
                "text": "Dialogue line goes here.",
                "audio_path": f"assets/audio/vo/{args.episode}/line_001.wav",
                "status": "pending",
            }
        ],
    }
    (dest / "voice" / "dialogue_manifest.json").write_text(
        json.dumps(dialogue_manifest, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"[OK] Created episode at {dest.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
