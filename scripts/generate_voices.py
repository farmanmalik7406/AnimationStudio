#!/usr/bin/env python3
"""Generate multi-voice offline WAVs from episodes/<ep>/voice/dialogue_manifest.json via Piper TTS.

Supports per-line:
  - "voice": model stem under cache/voices/ (e.g. hi_IN-rohan-medium) or manifest default
  - "length_scale": optional float override (otherwise mapped from "emotion")
  - "fx": "none" | "creepy_echo" | "behind_door" | "phone"
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VOICES_DIR = ROOT / "cache" / "voices"
DEFAULT_MODEL = VOICES_DIR / "en_US-ryan-medium.onnx"

EMOTION_LENGTH_SCALE = {
    "sleepy": 1.18,
    "sad": 1.15,
    "eerie": 1.16,
    "calm": 1.08,
    "tense": 1.05,
    "dry": 1.10,
    "neutral": 1.0,
    "curious": 0.98,
    "curious_startled": 0.96,
    "excited": 0.90,
    "panic": 0.86,
    "whisper_creepy": 1.24,
}


def read_wav_mono(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        ch = wf.getnchannels()
        sr = wf.getframerate()
        sw = wf.getsampwidth()
        n = wf.getnframes()
        raw = wf.readframes(n)
    if sw != 2:
        raise ValueError(f"Unsupported sample width {sw} in {path}")
    data = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def write_wav_mono(path: Path, data: np.ndarray, sr: int) -> None:
    peak = float(np.max(np.abs(data))) if data.size else 1.0
    if peak > 0.96:
        data = data * (0.94 / peak)
    pcm = np.clip(data * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def apply_fx(samples: np.ndarray, sr: int, fx: str) -> np.ndarray:
    fx = (fx or "none").lower()
    if fx == "none":
        return samples

    if fx == "creepy_echo":
        # Subtle pitch drop (resampling ~0.88x) + soft ghostly slapback echo
        factor = 0.88
        new_len = max(1, int(len(samples) / factor))
        idx = np.linspace(0, len(samples) - 1, new_len)
        lowered = np.interp(idx, np.arange(len(samples)), samples)
        # Add ghostly short echo taps
        out = np.zeros(len(lowered) + int(sr * 0.42), dtype=np.float32)
        out[:len(lowered)] += lowered * 0.82
        for delay_s, gain in ((0.09, 0.32), (0.19, 0.20), (0.31, 0.12)):
            d = int(sr * delay_s)
            out[d:d + len(lowered)] += lowered * gain
        return out

    if fx == "behind_door":
        # Simple low-pass moving average + lower volume feel
        kernel = np.ones(9, dtype=np.float32) / 9.0
        muffled = np.convolve(samples, kernel, mode="same")
        return muffled * 0.88

    if fx == "phone":
        # Light bandpass feel via difference + smooth
        hp = samples - np.convolve(samples, np.ones(12, dtype=np.float32) / 12.0, mode="same")
        lp = np.convolve(hp, np.ones(4, dtype=np.float32) / 4.0, mode="same")
        return lp * 1.15

    return samples


def wav_duration_seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate) if rate else 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", help="Episode slug (e.g. ep01, ep02)")
    parser.add_argument("--model", default="", help="Override default Piper .onnx voice model")
    parser.add_argument("--force", action="store_true", help="Regenerate existing WAV files")
    args = parser.parse_args()

    manifest_path = ROOT / "episodes" / args.episode / "voice" / "dialogue_manifest.json"
    if not manifest_path.is_file():
        print(f"[ERROR] Manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    fps = int(manifest.get("fps", 24))
    default_voice = manifest.get("default_voice", "")
    lines = manifest.get("lines", [])
    if not lines:
        print("[OK] No dialogue lines in manifest.")
        return 0

    for line in lines:
        line_id = line["id"]
        out_path = ROOT / line["audio_path"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        emotion = str(line.get("emotion", "neutral")).lower()
        length_scale = float(line.get("length_scale", EMOTION_LENGTH_SCALE.get(emotion, 1.0)))
        fx = str(line.get("fx", "none"))

        voice_name = str(line.get("voice") or default_voice).strip()
        if args.model:
            model_path = Path(args.model)
        elif voice_name:
            model_path = VOICES_DIR / (voice_name if voice_name.endswith(".onnx") else f"{voice_name}.onnx")
        else:
            model_path = DEFAULT_MODEL

        if not model_path.is_file():
            print(
                f"[ERROR] Voice model not found for {line_id}: {model_path}\n"
                f"Download with: py -3.13 -m piper.download_voices {model_path.stem} --download-dir cache/voices",
                file=sys.stderr,
            )
            return 2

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
                "0.16",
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

            if fx and fx != "none":
                samples, sr = read_wav_mono(out_path)
                processed = apply_fx(samples, sr, fx)
                write_wav_mono(out_path, processed, sr)

        dur_s = wav_duration_seconds(out_path)
        dur_frames = math.ceil(dur_s * fps)
        line["duration_s"] = round(dur_s, 3)
        line["duration_frames"] = dur_frames
        line["length_scale"] = length_scale
        line["resolved_voice"] = model_path.stem
        line["status"] = "generated"
        print(
            f"[OK] {line_id} [{model_path.stem} | {emotion} | fx={fx}]: "
            f"{dur_s:.2f}s ({dur_frames}f @ {fps}fps) -> {line['audio_path']}"
        )

    manifest["voice_engine"] = "piper:multi_voice"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[OK] Updated {manifest_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
