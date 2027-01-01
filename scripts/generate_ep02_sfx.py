#!/usr/bin/env python3
"""Synthesize original ambient music bed and horror-comedy SFX for ep02 (numpy + wave only)."""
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


def make_music_bed(shot_list: dict) -> np.ndarray:
    fps = int(shot_list["fps"])
    total_s = float(shot_list["total_frames"]) / fps
    n = int(total_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, dtype=np.float32)

    S = {s["id"]: (s["frame_start"] / fps, s["frame_end"] / fps) for s in shot_list["shots"]}

    # Eerie low minor-second horror drone (C2 + Db2 + slow shimmer)
    lfo = 0.5 + 0.5 * np.sin(2 * math.pi * 0.14 * t)
    drone = (
        0.38 * np.sin(2 * math.pi * 55.0 * t)
        + 0.24 * np.sin(2 * math.pi * 58.27 * t)
        + 0.14 * np.sin(2 * math.pi * 110.0 * t) * lfo
    ).astype(np.float32)

    # Gentle heartbeat pulse every 1.15s
    hb_phase = (t % 1.15)
    hb = (
        np.exp(-((hb_phase - 0.08) / 0.035) ** 2) * np.sin(2 * math.pi * 52 * t) * 0.50
        + np.exp(-((hb_phase - 0.26) / 0.045) ** 2) * np.sin(2 * math.pi * 46 * t) * 0.36
    ).astype(np.float32)

    # Cheerful morning warm chord (C4 + E4 + G4) for sh070 twist
    morning = (
        0.26 * np.sin(2 * math.pi * 261.63 * t)
        + 0.20 * np.sin(2 * math.pi * 329.63 * t)
        + 0.18 * np.sin(2 * math.pi * 392.00 * t)
        + 0.10 * np.sin(2 * math.pi * 523.25 * t)
    ).astype(np.float32)

    # Build shot-level gain envelopes
    env_drone = np.zeros(n, dtype=np.float32)
    env_hb = np.zeros(n, dtype=np.float32)
    env_morning = np.zeros(n, dtype=np.float32)

    def set_range(arr, t0, t1, val, fade=0.6):
        i0 = max(0, int(t0 * SR))
        i1 = min(n, int(t1 * SR))
        seg = np.full(i1 - i0, val, dtype=np.float32)
        fl = min(len(seg) // 2, int(fade * SR))
        if fl > 1:
            seg[:fl] *= np.linspace(0, 1, fl)
            seg[-fl:] *= np.linspace(1, 0, fl)
        arr[i0:i1] = np.maximum(arr[i0:i1], seg)

    set_range(env_drone, *S["sh010"], 0.10, 1.0)
    set_range(env_drone, *S["sh020"], 0.28, 0.8)
    set_range(env_drone, *S["sh030"], 0.34, 0.6)
    set_range(env_drone, *S["sh040"], 0.42, 0.5)
    set_range(env_drone, *S["sh050"], 0.40, 0.4)
    set_range(env_drone, *S["sh060"], 0.46, 0.4)
    set_range(env_drone, *S["sh080"], 0.44, 0.5)

    set_range(env_hb, *S["sh020"], 0.14, 0.6)
    set_range(env_hb, *S["sh030"], 0.22, 0.5)
    set_range(env_hb, *S["sh040"], 0.30, 0.5)
    set_range(env_hb, *S["sh050"], 0.36, 0.4)
    set_range(env_hb, *S["sh060"], 0.28, 0.4)

    set_range(env_morning, *S["sh070"], 0.24, 0.7)

    out = drone * env_drone + hb * env_hb + morning * env_morning
    # Gentle overall bed level so Hindi dialogue always leads cleanly
    return out * 0.55


def make_phone_buzz() -> np.ndarray:
    dur = 1.15
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    # Double vibration buzz + soft SMS ping
    buzz_env = (
        np.exp(-((t - 0.18) / 0.10) ** 4)
        + np.exp(-((t - 0.48) / 0.10) ** 4)
    )
    buzz = buzz_env * np.sin(2 * math.pi * 145 * t) * 0.35
    ping_t = np.maximum(0.0, t - 0.55)
    ping = (t >= 0.55) * np.exp(-ping_t * 7.5) * (
        0.45 * np.sin(2 * math.pi * 880 * ping_t) + 0.25 * np.sin(2 * math.pi * 1320 * ping_t)
    )
    return (buzz + ping).astype(np.float32)


def make_door_pound() -> np.ndarray:
    dur = 2.4
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(7)
    for hit_t in (0.12, 0.48, 0.86, 1.32, 1.66, 2.02):
        i0 = int(hit_t * SR)
        l = min(n - i0, int(0.24 * SR))
        lt = np.arange(l, dtype=np.float32) / SR
        thump = np.exp(-lt * 22.0) * np.sin(2 * math.pi * (88.0 - 30.0 * lt) * lt)
        wood = np.exp(-lt * 45.0) * rng.normal(0, 0.22, l).astype(np.float32)
        out[i0:i0 + l] += thump * 0.72 + wood
    return out


def make_bed_creak() -> np.ndarray:
    dur = 1.8
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    rng = np.random.default_rng(11)
    freq = 175.0 + 55.0 * np.sin(2 * math.pi * 2.2 * t) - 35.0 * t
    phase = 2 * math.pi * np.cumsum(freq) / SR
    creak = np.sin(phase) * (0.5 + 0.5 * np.sin(2 * math.pi * 19.0 * t))
    env = np.sin(math.pi * t / dur) ** 1.4
    return (creak * env * 0.40 + rng.normal(0, 0.02, len(t)) * env).astype(np.float32)


def make_bone_cracks() -> np.ndarray:
    dur = 2.0
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(23)
    for hit_t in (0.15, 0.80, 1.42):
        i0 = int(hit_t * SR)
        l = min(n - i0, int(0.09 * SR))
        lt = np.arange(l, dtype=np.float32) / SR
        noise = rng.normal(0, 1.0, l).astype(np.float32)
        # Sharp woody crack transient
        crack = np.exp(-lt * 85.0) * (0.7 * np.sin(2 * math.pi * 920 * lt) + 0.6 * noise)
        out[i0:i0 + l] += crack * 0.75
    return out


def make_final_sting() -> np.ndarray:
    dur = 2.6
    t = np.arange(int(dur * SR), dtype=np.float32) / SR
    env = np.exp(-t * 1.45) * np.minimum(1.0, t / 0.03)
    hit = (
        0.55 * np.sin(2 * math.pi * 65.4 * t)
        + 0.42 * np.sin(2 * math.pi * 69.3 * t)
        + 0.25 * np.sin(2 * math.pi * 196.0 * t)
        + 0.20 * np.sin(2 * math.pi * 207.7 * t)
    )
    return (hit * env).astype(np.float32)


def main() -> int:
    shot_list = json.loads((ROOT / "episodes/ep02/story/shot_list.json").read_text(encoding="utf-8"))
    save_wav(ROOT / "assets/audio/music/ep02_horror_bed.wav", make_music_bed(shot_list))
    save_wav(ROOT / "assets/audio/sfx/ep02_phone_buzz.wav", make_phone_buzz())
    save_wav(ROOT / "assets/audio/sfx/ep02_door_pound.wav", make_door_pound())
    save_wav(ROOT / "assets/audio/sfx/ep02_bed_creak.wav", make_bed_creak())
    save_wav(ROOT / "assets/audio/sfx/ep02_bone_cracks.wav", make_bone_cracks())
    save_wav(ROOT / "assets/audio/sfx/ep02_final_sting.wav", make_final_sting())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
