#!/usr/bin/env python3
"""Sintesis BGM + SFX deterministik (numpy) untuk video Dunning-Kruger RFL.

Output:
  assets/audio/bgm/dunning-kruger-bgm.mp3   (stereo 48k, 160k CBR, 433 dtk)
  assets/audio/sfx/dk-*.wav                 (mono 48k, 16-bit)

Jalankan: python3 scripts/synth-dunning-kruger-audio.py
"""
from __future__ import annotations

import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 48000
DUR = 433.0
ROOT = Path(__file__).resolve().parent.parent
BGM_DIR = ROOT / "assets" / "audio" / "bgm"
SFX_DIR = ROOT / "assets" / "audio" / "sfx"
SEED = 7


def write_wav(path: Path, data: np.ndarray, sr: int = SR) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    x = np.asarray(data, dtype=np.float64)
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    if peak > 0.999:
        x = x / peak * 0.999
    pcm = np.clip(x * 32767.0, -32768, 32767).astype("<i2")
    if pcm.ndim == 1:
        channels = 1
        interleaved = pcm
    else:
        channels = pcm.shape[1]
        interleaved = pcm.reshape(-1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(interleaved.tobytes())


def fade_edges(x: np.ndarray, fi: float = 0.005, fo: float = 0.012) -> np.ndarray:
    x = np.array(x, dtype=np.float64, copy=True)
    ni = min(int(fi * SR), len(x))
    no = min(int(fo * SR), len(x))
    if ni > 0:
        x[:ni] *= np.linspace(0.0, 1.0, ni) ** 2
    if no > 0:
        x[-no:] *= np.linspace(1.0, 0.0, no) ** 2
    return x


def env_ad(n: int, attack: float, decay: float) -> np.ndarray:
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0.0, 1.0)
    return np.exp(-np.maximum(t - attack, 0.0) / decay) * a


def norm_peak(x: np.ndarray, peak: float) -> np.ndarray:
    m = float(np.max(np.abs(x))) or 1.0
    return x * (peak / m)


def band_noise(n: int, f_lo: float, f_hi: float, rng: np.random.Generator) -> np.ndarray:
    noise = rng.standard_normal(n)
    spec = np.fft.rfft(noise)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    mask = 0.0
    if f_lo > 0:
        mask = 1.0 / (1.0 + (f_lo / np.maximum(freqs, 1e-3)) ** 6)
    if f_hi > 0:
        mask = mask * (1.0 / (1.0 + (freqs / f_hi) ** 6))
    out = np.fft.irfft(spec * mask, n=n)
    return out / (np.std(out) + 1e-9)


# ----------------------------------------------------------------------------
# SFX
# ----------------------------------------------------------------------------
def sfx_tick(freq: float, rng: np.random.Generator, dur: float = 0.09) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.018)
    click = band_noise(n, 2500, 7000, rng) * np.exp(-t / 0.004) * 0.35
    thump = np.sin(2 * np.pi * 130 * t) * np.exp(-t / 0.012) * 0.5
    return fade_edges(norm_peak(body + click + thump, 0.30), 0.001, 0.01)


def sfx_plonk(rng: np.random.Generator) -> np.ndarray:
    n = int(0.65 * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * np.pi * 293.66 * t) * np.exp(-t / 0.16)
        + 0.45 * np.sin(2 * np.pi * 440.0 * t) * np.exp(-t / 0.09)
        + 0.18 * np.sin(2 * np.pi * 587.33 * t) * np.exp(-t / 0.05)
    )
    attack = np.clip(t / 0.006, 0, 1)
    sig = sig * attack
    return fade_edges(norm_peak(sig, 0.34), 0.002, 0.03)


def sfx_soft_plonk(rng: np.random.Generator) -> np.ndarray:
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * 220.0 * t) * np.exp(-t / 0.13)
    sig += 0.3 * np.sin(2 * np.pi * 330.0 * t) * np.exp(-t / 0.07)
    sig *= np.clip(t / 0.008, 0, 1)
    return fade_edges(norm_peak(sig, 0.26), 0.003, 0.03)


def sfx_whoosh(rng: np.random.Generator) -> np.ndarray:
    dur = 0.75
    n = int(dur * SR)
    t = np.arange(n) / SR
    a = band_noise(n, 350, 1200, rng)
    b = band_noise(n, 900, 3200, rng)
    mix = np.clip(t / dur, 0, 1)
    sig = a * (1 - mix) + b * mix
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2.2
    return fade_edges(norm_peak(sig * env, 0.26), 0.01, 0.02)


def sfx_sub(rng: np.random.Generator) -> np.ndarray:
    dur = 1.0
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 62.0 * np.exp(-t * 1.1) + 34.0
    phase = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(phase) * np.exp(-t / 0.32) + 0.20 * np.sin(2 * phase) * np.exp(-t / 0.12)
    sig *= np.clip(t / 0.008, 0, 1)
    return fade_edges(norm_peak(sig, 0.48), 0.004, 0.04)


def sfx_chord(rng: np.random.Generator) -> np.ndarray:
    dur = 3.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    notes = [110.0, 146.83, 174.61, 220.0, 293.66]
    sig = np.zeros(n)
    for i, f in enumerate(notes):
        det = 1.0 + (i - 2) * 0.0007
        sig += np.sin(2 * np.pi * f * det * t + i) * (0.9 if i < 2 else 0.55)
        sig += 0.18 * np.sin(2 * np.pi * 2 * f * t + i * 1.7)
    env = np.clip(t / 0.7, 0, 1) ** 1.5 * np.exp(-np.maximum(t - 0.9, 0) / 1.0)
    return fade_edges(norm_peak(sig * env, 0.32), 0.03, 0.25)


def sfx_shimmer(rng: np.random.Generator) -> np.ndarray:
    dur = 1.5
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.zeros(n)
    for i, f in enumerate([523.25, 783.99, 1046.5, 1318.5]):
        sig += np.sin(2 * np.pi * f * t + i * 0.9) * (0.55 ** i)
    air = band_noise(n, 3000, 9000, rng) * 0.15
    glide = np.sin(2 * np.pi * (392.0 + 60.0 * t / dur) * t) * 0.4
    env = np.clip(t / 0.55, 0, 1) ** 2 * np.exp(-np.maximum(t - 0.85, 0) / 0.35)
    return fade_edges(norm_peak((sig + air + glide) * env, 0.22), 0.04, 0.2)


def sfx_flip(rng: np.random.Generator) -> np.ndarray:
    dur = 0.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    n1 = band_noise(n, 900, 4500, rng) * np.exp(-t / 0.025)
    blip = np.sin(2 * np.pi * (520 + 180 * t / dur) * t) * np.exp(-t / 0.035)
    return fade_edges(norm_peak(n1 * 0.7 + blip * 0.6, 0.28), 0.001, 0.03)


def sfx_scratch(rng: np.random.Generator) -> np.ndarray:
    dur = 0.42
    n = int(dur * SR)
    t = np.arange(n) / SR
    base = band_noise(n, 1400, 5200, rng)
    strokes = 0.55 + 0.45 * np.sin(2 * np.pi * 7.5 * t + 0.4) ** 2
    env = np.clip(t / 0.03, 0, 1) * np.exp(-np.maximum(t - 0.12, 0) / 0.09)
    return fade_edges(norm_peak(base * strokes * env, 0.18), 0.004, 0.04)


def sfx_blip(rng: np.random.Generator) -> np.ndarray:
    dur = 0.24
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 660.0 - 160.0 * (t / dur)
    sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)
    sig *= np.clip(t / 0.004, 0, 1)
    return fade_edges(norm_peak(sig, 0.24), 0.002, 0.03)


def sfx_error(rng: np.random.Generator) -> np.ndarray:
    dur = 1.0
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * np.pi * 110.0 * t)
        + 0.8 * np.sin(2 * np.pi * 116.5 * t)
        + 0.25 * np.sin(2 * np.pi * 220.0 * t)
    ) * np.exp(-t / 0.38)
    sig *= np.clip(t / 0.012, 0, 1)
    return fade_edges(norm_peak(sig, 0.30), 0.006, 0.05)


# ----------------------------------------------------------------------------
# BGM (dark minimal ambient, 72 BPM, 433 s)
# ----------------------------------------------------------------------------
def synth_bgm(target_lufs: float = -29.0) -> Path:
    rng = np.random.default_rng(SEED)
    n_total = int(round(DUR * SR))
    mix = np.zeros((n_total, 2), dtype=np.float32)

    bpm = 72.0
    beat = 60.0 / bpm
    bar = 4 * beat
    chord_len = 4 * bar  # 13.333 s
    xfade = 2.6
    chords = [
        [73.42, 110.00, 174.61, 220.00, 261.63],   # Dm (add9)
        [58.27, 87.31, 146.83, 220.00, 261.63],    # Bb maj7
        [98.00, 146.83, 196.00, 233.08, 293.66],   # Gm7
        [55.00, 82.41, 130.81, 196.00, 246.94],    # Am7
    ]

    n_chords = int(np.ceil(DUR / chord_len))
    for ci in range(n_chords):
        start = ci * chord_len
        if start >= DUR:
            break
        notes = chords[ci % len(chords)]
        seg_len = min(chord_len + xfade, DUR - start) + 0.001
        seg_n = int(np.ceil(seg_len * SR))
        t = np.arange(seg_n, dtype=np.float64) / SR
        seg = np.zeros((seg_n, 2), dtype=np.float64)
        sub = np.zeros(seg_n, dtype=np.float64)

        for i, f in enumerate(notes):
            w = 0.95 / (1.0 + 0.35 * i)
            lfo = 0.76 + 0.24 * np.sin(2 * np.pi * 0.08 * t + i * 1.3 + ci * 0.7)
            det = 1.0 + (0.0018 if i % 2 == 0 else -0.0016)
            left = np.zeros(seg_n)
            right = np.zeros(seg_n)
            for partial, pw in ((1.0, 1.0), (2.0, 0.24), (3.0, 0.07)):
                ph = (i * 1.7 + partial * 0.9)
                left += pw * np.sin(2 * np.pi * f * partial * t + ph)
                right += pw * np.sin(2 * np.pi * f * det * partial * t + ph + 0.35)
            pan = 0.5 + 0.28 * (1 if i % 2 == 0 else -1)
            seg[:, 0] += left * lfo * w * (1.0 - pan)
            seg[:, 1] += right * lfo * w * pan
            if i == 0:
                sub += np.sin(2 * np.pi * f * 0.5 * t) * 0.65 + np.sin(2 * np.pi * f * t + 0.2) * 0.35

        window = np.ones(seg_n)
        ni = min(int(xfade * SR), seg_n)
        window[:ni] = np.sin(0.5 * np.pi * np.arange(ni) / ni) ** 2
        if start + seg_n / SR > DUR - 4.0:
            pass
        tail_n = min(int(xfade * SR), seg_n)
        sust_end = min(int(chord_len * SR), seg_n)
        fade_n = max(0, min(tail_n, seg_n - int((chord_len - xfade) * SR)))
        # release starts at chord_len - xfade? Keep full level until chord_len, then fade into next chord
        rel_start = min(int(chord_len * SR), seg_n)
        if rel_start < seg_n:
            rn = seg_n - rel_start
            window[rel_start:] = np.cos(0.5 * np.pi * np.arange(rn) / rn) ** 2
        # also fade out at final file end
        if start + seg_n / SR > DUR - 2.5:
            end_i = seg_n
            fn = min(int(3.5 * SR), seg_n)
            window[end_i - fn:] *= np.cos(0.5 * np.pi * np.arange(fn) / fn) ** 2

        base = int(start * SR)
        end = min(base + seg_n, n_total)
        seg = seg[: end - base] * window[: end - base, None]
        mix[base:end] += (seg * 0.18).astype(np.float32)
        s = sub[: end - base] * window[: end - base] * 0.085
        mix[base:end, 0] += s.astype(np.float32)
        mix[base:end, 1] += s.astype(np.float32)

    # soft heartbeat thump every 2 beats + sub pulse
    thump_n = int(0.55 * SR)
    tt = np.arange(thump_n) / SR
    thump = np.sin(2 * np.pi * np.cumsum(58.0 * np.exp(-tt * 9.0) + 38.0) / SR) * np.exp(-tt / 0.13)
    thump *= np.clip(tt / 0.006, 0, 1)
    thump *= 0.10
    k = 0
    step = 2 * beat
    while k * step < DUR - 2.0:
        ts = k * step
        idx = int(ts * SR)
        m = min(thump_n, n_total - idx)
        if m > 0:
            mid = (0.5 + 0.12 * (k % 2)) * thump[:m]
            mix[idx:idx + m, 0] += mid.astype(np.float32)
            mix[idx:idx + m, 1] += mid.astype(np.float32)
        k += 1

    # gentle shaker tick on beats
    tick_n = int(0.06 * SR)
    tn = np.arange(tick_n) / SR
    tick = (band_noise(tick_n, 4500, 9000, rng) * np.exp(-tn / 0.012)) * 0.012
    tick[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    k = 0
    while k * beat < DUR - 2.0:
        idx = int(k * beat * SR)
        m = min(tick_n, n_total - idx)
        pan = 0.35 + 0.3 * (k % 2)
        mix[idx:idx + m, 0] += (tick[:m] * (1 - pan)).astype(np.float32)
        mix[idx:idx + m, 1] += (tick[:m] * pan).astype(np.float32)
        k += 1

    # sparse gentle pluck motif, every bar, deterministic
    motif = [1, 3, 2, 4, 0, 3, 2, 1]
    k = 0
    pl_n = int(1.6 * SR)
    pt = np.arange(pl_n) / SR
    while k * bar < DUR - 4.0:
        ci = int((k * bar) // chord_len) % len(chords)
        notes = chords[ci]
        note = notes[motif[k % len(motif)] % len(notes)] * 2.0
        if note > 1600:
            note *= 0.5
        sig = (
            np.sin(2 * np.pi * note * pt)
            + 0.3 * np.sin(2 * np.pi * 2 * note * pt)
        ) * np.exp(-pt / 0.45) * np.clip(pt / 0.012, 0, 1) * 0.036
        idx = int((k * bar + 0.02) * SR)
        m = min(pl_n, n_total - idx)
        if m > 0:
            pan = 0.3 if k % 2 == 0 else 0.7
            mix[idx:idx + m, 0] += (sig[:m] * (1 - pan)).astype(np.float32)
            mix[idx:idx + m, 1] += (sig[:m] * pan).astype(np.float32)
        k += 1

    # global fades
    nf_in = int(2.2 * SR)
    mix[:nf_in] *= np.linspace(0.0, 1.0, nf_in, dtype=np.float32)[:, None] ** 1.5
    nf_out = int(4.0 * SR)
    mix[-nf_out:] *= np.linspace(1.0, 0.0, nf_out, dtype=np.float32)[:, None] ** 1.5

    # measure loudness on temp wav, then scale to target
    BGM_DIR.mkdir(parents=True, exist_ok=True)
    tmp_wav = Path(tempfile.mkdtemp(prefix="dkbgm-")) / "bgm.wav"
    write_wav(tmp_wav, mix)
    measured = measure_lufs(tmp_wav)
    gain = 10 ** ((target_lufs - measured) / 20.0)
    mix = (mix * gain).astype(np.float32)
    peak = float(np.max(np.abs(mix)))
    print(f"BGM measured {measured:.2f} LUFS -> gain {gain:.3f} ({20*np.log10(gain):+.2f} dB), peak {peak:.3f}")

    write_wav(tmp_wav, mix)
    out_mp3 = BGM_DIR / "dunning-kruger-bgm.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(tmp_wav),
         "-codec:a", "libmp3lame", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(out_mp3)],
        check=True,
    )
    tmp_wav.unlink(missing_ok=True)
    try:
        tmp_wav.parent.rmdir()
    except OSError:
        pass
    return out_mp3


def measure_lufs(path: Path) -> float:
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    vals = [float(m) for m in __import__("re").findall(r"I:\s+(-?[\d.]+)\s+LUFS", p.stderr)]
    if not vals:
        raise RuntimeError("LUFS not measured")
    return vals[-1]


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------
def main() -> None:
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED + 1)
    sfx = {
        "dk-tick.wav": sfx_tick(1850.0, rng),
        "dk-tick-hi.wav": sfx_tick(2450.0, rng),
        "dk-plonk.wav": sfx_plonk(rng),
        "dk-plonk-soft.wav": sfx_soft_plonk(rng),
        "dk-whoosh.wav": sfx_whoosh(rng),
        "dk-sub.wav": sfx_sub(rng),
        "dk-chord.wav": sfx_chord(rng),
        "dk-shimmer.wav": sfx_shimmer(rng),
        "dk-flip.wav": sfx_flip(rng),
        "dk-scratch.wav": sfx_scratch(rng),
        "dk-blip.wav": sfx_blip(rng),
        "dk-error.wav": sfx_error(rng),
    }
    for name, data in sfx.items():
        write_wav(SFX_DIR / name, data)
    print(f"SFX: {len(sfx)} file di {SFX_DIR.relative_to(ROOT)}")

    bgm = synth_bgm()
    print(f"BGM: {bgm.relative_to(ROOT)} ({bgm.stat().st_size} bytes)")


if __name__ == "__main__":
    main()



