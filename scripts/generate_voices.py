#!/usr/bin/env python3
"""Generate offline voiceover WAVs from episodes/<ep>/voice/dialogue_manifest.json using Piper TTS."""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = ROOT / "cache" / "voices" / "en_US-ryan-medium.onnx"

EMOTION_LENGTH_SCALE = {
    "sleepy": 1.18,
    "sad": 1.15,
    "calm": 1.08,
    "neutral": 1.0,
    "curious": 0.98,
    "curious_startled": 0.96,
    "excited": 0.90,
    "fast": 0.85,
}


def wav_duration_seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate) if rate else 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", help="Episode slug (e.g. ep01)")
    parser.add_argument("--model", default=str(DEFAULT_MODEL), help="Path to Piper .onnx voice model")
    parser.add_argument("--force", action="store_true", help="Regenerate existing WAV files")
    args = parser.parse_args()

    manifest_path = ROOT / "episodes" / args.episode / "voice" / "dialogue_manifest.json"
    if not manifest_path.is_file():
        print(f"[ERROR] Manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    model_path = Path(args.model)
    if not model_path.is_file():
        print(
            f"[ERROR] Voice model not found: {model_path}\n"
            f"Download with: py -3.13 -m piper.download_voices en_US-ryan-medium --download-dir cache/voices",
            file=sys.stderr,
        )
        return 2

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    fps = int(manifest.get("fps", 24))
    lines = manifest.get("lines", [])
    if not lines:
        print("[OK] No dialogue lines in manifest.")
        return 0

    for line in lines:
        line_id = line["id"]
        out_path = ROOT / line["audio_path"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        emotion = str(line.get("emotion", "neutral")).lower()
        length_scale = EMOTION_LENGTH_SCALE.get(emotion, 1.0)

        if args.force or not out_path.is_file():
            cmd = [
                sys.executable,
                "-m",
                "piper",
                "-m",
                str(model_path),
                "-f",
                str(out_path),
                "--length-scale",
                str(length_scale),
                "--sentence-silence",
                "0.15",
            ]
            proc = subprocess.run(
                cmd,
                input=line["text"],
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            if proc.returncode != 0:
                print(f"[FAIL] {line_id}: {proc.stderr.strip()}", file=sys.stderr)
                return proc.returncode

        dur_s = wav_duration_seconds(out_path)
        dur_frames = math.ceil(dur_s * fps)
        line["duration_s"] = round(dur_s, 3)
        line["duration_frames"] = dur_frames
        line["length_scale"] = length_scale
        line["status"] = "generated"
        print(f"[OK] {line_id} ({emotion}): {dur_s:.2f}s ({dur_frames} frames @ {fps}fps) -> {line['audio_path']}")

    manifest["voice_engine"] = f"piper:{model_path.stem}"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Updated {manifest_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
