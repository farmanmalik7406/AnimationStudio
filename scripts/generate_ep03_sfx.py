#!/usr/bin/env python3
"""Synthesize original atmospheric horror SFX for ep03 (Teesri Saans) with numpy + wave."""
from __future__ import annotations

import json
import math
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SR = 22050


def save_wav(path: Path, data: np.ndarray, sr: int = SR) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = float(np.max(np.abs(data))) if data.size else 1.0
    if peak > 0.96:
        data = data * (0.94 / peak)
    pcm = np.clip(data * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"[OK] {path.relative_to(ROOT)} ({len(data)/sr:.2f}s)")


def make_room_fan_bed(total_s: float) -> np.ndarray:
    n = int(total_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(42)
    # Soft filtered brown-ish room tone + gentle ceiling fan blade whoosh (~1.4 Hz)
    white = rng.normal(0, 1.0, n).astype(np.float32)
    smooth = np.convolve(white, np.ones(24, dtype=np.float32) / 24.0, mode="same")
    fan_mod = 0.72 + 0.28 * np.sin(2 * math.pi * 1.38 * t)
    hum = 0.08 * np.sin(2 * math.pi * 60.0 * t) + 0.05 * np.sin(2 * math.pi * 120.0 * t)
    drone = 0.09 * np.sin(2 * math.pi * 52.0 * t) + 0.06 * np.sin(2 * math.pi * 55.0 * t)
    return (smooth * 0.28 * fan_mod + hum + drone).astype(np.float32) * 0.65


def make_diwan_creak() -> np.ndarray:
    dur = 2.6
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    rng = np.random.default_rng(13)
    freq = 148.0 + 42.0 * np.sin(2 * math.pi * 1.9 * t) - 24.0 * (t / dur)
    phase = 2 * math.pi * np.cumsum(freq) / SR
    creak = np.sin(phase) * (0.45 + 0.55 * np.sin(2 * math.pi * 23.0 * t))
    env = np.sin(math.pi * t / dur) ** 1.3
    return (creak * env * 0.52 + rng.normal(0, 0.025, len(t)) * env).astype(np.float32)


def make_bare_footsteps() -> np.ndarray:
    dur = 5.2
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(19)
    for st in (0.2, 1.15, 2.05, 3.0, 3.85, 4.65):
        i0 = int(st * SR)
        l = min(n - i0, int(0.16 * SR))
        lt = np.arange(l, dtype=np.float32) / SR
        pad = np.exp(-lt * 26.0) * np.sin(2 * math.pi * 78.0 * lt) * 0.55
        skin = np.exp(-lt * 40.0) * rng.normal(0, 0.14, l).astype(np.float32)
        out[i0:i0 + l] += pad + skin
    return out


def make_fridge_open() -> np.ndarray:
    dur = 1.6
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    rng = np.random.default_rng(7)
    pop = np.exp(-((t - 0.12) / 0.025) ** 2) * np.sin(2 * math.pi * 180 * t) * 0.5
    seal = (t > 0.10) * (t < 0.45) * np.exp(-(t - 0.10) * 6.0) * rng.normal(0, 0.18, len(t))
    hum = (t > 0.15) * 0.08 * np.sin(2 * math.pi * 110 * t)
    return (pop + seal + hum).astype(np.float32)


def make_close_breath() -> np.ndarray:
    dur = 3.8
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    rng = np.random.default_rng(31)
    raw = rng.normal(0, 1.0, len(t)).astype(np.float32)
    air = np.convolve(raw, np.ones(14, dtype=np.float32) / 14.0, mode="same")
    # Slow exhale right next to phone mic
    env = (
        0.55 * np.exp(-((t - 0.9) / 0.42) ** 2)
        + 0.72 * np.exp(-((t - 2.6) / 0.50) ** 2)
    )
    return (air * env * 0.65).astype(np.float32)


def make_sms_ping() -> np.ndarray:
    dur = 1.0
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    buzz = np.exp(-((t - 0.14) / 0.08) ** 4) * np.sin(2 * math.pi * 140 * t) * 0.30
    pt = np.maximum(0.0, t - 0.30)
    ping = (t >= 0.30) * np.exp(-pt * 7.0) * (0.45 * np.sin(2 * math.pi * 920 * pt) + 0.25 * np.sin(2 * math.pi * 1380 * pt))
    return (buzz + ping).astype(np.float32)


def make_end_drone_hit() -> np.ndarray:
    dur = 3.2
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    env = np.exp(-t * 1.15) * np.minimum(1.0, t / 0.08)
    hit = 0.5 * np.sin(2 * math.pi * 55 * t) + 0.4 * np.sin(2 * math.pi * 58.3 * t) + 0.22 * np.sin(2 * math.pi * 164.8 * t)
    return (hit * env).astype(np.float32)


def main() -> int:
    sl_path = ROOT / "episodes/ep03/story/shot_list.json"
    total_s = 135.0
    if sl_path.is_file():
        sl = json.loads(sl_path.read_text(encoding="utf-8"))
        total_s = max(60.0, float(sl.get("total_frames", 3240)) / float(sl.get("fps", 24)))
    save_wav(ROOT / "assets/audio/music/ep03_fan_room_bed.wav", make_room_fan_bed(total_s))
    save_wav(ROOT / "assets/audio/sfx/ep03_diwan_creak.wav", make_diwan_creak())
    save_wav(ROOT / "assets/audio/sfx/ep03_bare_footsteps.wav", make_bare_footsteps())
    save_wav(ROOT / "assets/audio/sfx/ep03_fridge_open.wav", make_fridge_open())
    save_wav(ROOT / "assets/audio/sfx/ep03_close_breath.wav", make_close_breath())
    save_wav(ROOT / "assets/audio/sfx/ep03_sms_ping.wav", make_sms_ping())
    save_wav(ROOT / "assets/audio/sfx/ep03_end_hit.wav", make_end_drone_hit())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
