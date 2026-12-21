#!/usr/bin/env python3
"""Sintesis BGM + SFX deterministik (numpy) untuk video RFL Starship 2026.

Output:
  assets/audio/bgm/starship-catch-bgm.mp3   (stereo 48k, 160k CBR, 481 dtk)
  assets/audio/sfx/ss-*.wav                 (mono 48k, 16-bit)

Jalankan: python3 scripts/synth-starship-audio.py
"""
from __future__ import annotations

import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 48000
DUR = 481.0
ROOT = Path(__file__).resolve().parent.parent
BGM_DIR = ROOT / "assets" / "audio" / "bgm"
SFX_DIR = ROOT / "assets" / "audio" / "sfx"
SEED = 20261221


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


def sine_phase(freq: np.ndarray | float, n: int, phase0: float = 0.0) -> np.ndarray:
    if np.isscalar(freq):
        t = np.arange(n) / SR
        return 2 * np.pi * freq * t + phase0
    return 2 * np.pi * np.cumsum(freq) / SR + phase0


# ----------------------------------------------------------------------------
# SFX
# ----------------------------------------------------------------------------
def sfx_tick(freq: float, rng: np.random.Generator, dur: float = 0.085) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.017)
    click = band_noise(n, 2800, 7500, rng) * np.exp(-t / 0.004) * 0.32
    thump = np.sin(2 * np.pi * 135 * t) * np.exp(-t / 0.011) * 0.42
    return fade_edges(norm_peak(body + click + thump, 0.28), 0.001, 0.01)


def sfx_whoosh(rng: np.random.Generator) -> np.ndarray:
    dur = 0.9
    n = int(dur * SR)
    t = np.arange(n) / SR
    a = band_noise(n, 260, 1050, rng)
    b = band_noise(n, 1100, 4200, rng)
    mix = np.clip(t / dur, 0, 1) ** 1.4
    sig = a * (1 - mix) + b * mix
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2.1
    return fade_edges(norm_peak(sig * env, 0.24), 0.012, 0.025)


def sfx_sub(rng: np.random.Generator) -> np.ndarray:
    dur = 1.15
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 70.0 * np.exp(-t * 1.4) + 31.0
    phase = sine_phase(f, n)
    sig = np.sin(phase) * np.exp(-t / 0.34) + 0.18 * np.sin(2 * phase) * np.exp(-t / 0.12)
    sig *= np.clip(t / 0.008, 0, 1)
    return fade_edges(norm_peak(sig, 0.46), 0.004, 0.05)


def sfx_chord(rng: np.random.Generator) -> np.ndarray:
    dur = 3.4
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Dm(add9) dengan warna ungu: D2 A2 D3 F3 A3 E4
    notes = [73.42, 110.0, 146.83, 174.61, 220.0, 329.63]
    sig = np.zeros(n)
    for i, f in enumerate(notes):
        det = 1.0 + (i - 2.5) * 0.00055
        sig += np.sin(2 * np.pi * f * det * t + i * 1.3) * (0.9 if i < 3 else 0.52)
        sig += 0.16 * np.sin(2 * np.pi * 2 * f * det * t + i * 1.7)
    env = np.clip(t / 0.75, 0, 1) ** 1.5 * np.exp(-np.maximum(t - 1.0, 0) / 1.05)
    return fade_edges(norm_peak(sig * env, 0.30), 0.03, 0.28)


def sfx_shimmer(rng: np.random.Generator) -> np.ndarray:
    dur = 1.45
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.zeros(n)
    for i, f in enumerate([587.33, 880.0, 1174.66, 1318.51, 1760.0]):
        sig += np.sin(2 * np.pi * f * t + i * 0.8) * (0.55 ** i)
    air = band_noise(n, 3200, 9800, rng) * 0.14
    glide = np.sin(2 * np.pi * (440.0 + 70.0 * t / dur) * t) * 0.35
    env = np.clip(t / 0.5, 0, 1) ** 2 * np.exp(-np.maximum(t - 0.8, 0) / 0.34)
    return fade_edges(norm_peak((sig + air + glide) * env, 0.20), 0.04, 0.22)


def sfx_hydraulic(rng: np.random.Generator) -> np.ndarray:
    """Servo hidraulik pendek: whine motor + hiss + klik mekanis."""
    dur = 0.58
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 190.0 + 85.0 * np.clip(t / 0.3, 0, 1) - 60.0 * np.clip((t - 0.3) / 0.28, 0, 1)
    whine = np.sin(sine_phase(f, n)) * 0.55 + 0.20 * np.sin(sine_phase(f * 2.01, n))
    hiss = band_noise(n, 1600, 5200, rng) * 0.28
    env = np.clip(t / 0.035, 0, 1) * np.clip((dur - t) / 0.10, 0, 1)
    click_t = np.maximum(t - 0.44, 0)
    click = np.sin(2 * np.pi * 1250 * click_t) * np.exp(-click_t / 0.008) * (t >= 0.44) * 0.6
    return fade_edges(norm_peak((whine + hiss) * env + click, 0.24), 0.004, 0.03)


def sfx_clamp(rng: np.random.Generator) -> np.ndarray:
    """Lengan menutup: dentum berat + logam berderit singkat."""
    dur = 0.62
    n = int(dur * SR)
    t = np.arange(n) / SR
    boom = np.sin(sine_phase(92.0 * np.exp(-t * 5.0) + 44.0, n)) * np.exp(-t / 0.11)
    metal = (
        np.sin(2 * np.pi * 410.0 * t) * 0.35
        + np.sin(2 * np.pi * 673.0 * t) * 0.22
        + np.sin(2 * np.pi * 1140.0 * t) * 0.12
    ) * np.exp(-t / 0.07)
    scrape = band_noise(n, 1400, 4200, rng) * np.exp(-((t - 0.05) ** 2) / 0.0018) * 0.5
    sig = boom + metal + scrape
    sig *= np.clip(t / 0.004, 0, 1)
    return fade_edges(norm_peak(sig, 0.38), 0.003, 0.05)


def sfx_beep(rng: np.random.Generator) -> np.ndarray:
    dur = 0.22
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * 932.33 * t) + 0.25 * np.sin(2 * np.pi * 1864.66 * t)
    sig *= np.clip(t / 0.006, 0, 1) * np.clip((dur - t) / 0.035, 0, 1)
    return fade_edges(norm_peak(sig, 0.20), 0.002, 0.012)


def sfx_alarm(rng: np.random.Generator) -> np.ndarray:
    dur = 0.72
    n = int(dur * SR)
    t = np.arange(n) / SR
    # dua nada turun lembut, bukan sirene kasar
    f = np.where(t < 0.36, 466.16, 392.0)
    phase = sine_phase(f, n)
    sig = np.sin(phase) + 0.28 * np.sin(2 * phase)
    gate = np.clip(t / 0.01, 0, 1) * np.clip((0.35 - t) / 0.025, 0, 1)
    gate += np.clip((t - 0.36) / 0.01, 0, 1) * np.clip((0.70 - t) / 0.03, 0, 1)
    return fade_edges(norm_peak(sig * gate, 0.22), 0.003, 0.02)


def sfx_abort(rng: np.random.Generator) -> np.ndarray:
    dur = 0.95
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 320.0 * np.exp(-t * 1.8) + 68.0
    phase = sine_phase(f, n)
    sig = np.sin(phase) + 0.35 * np.sin(1.5 * phase) + 0.15 * np.sin(2.02 * phase)
    env = np.clip(t / 0.02, 0, 1) * np.exp(-t / 0.38)
    return fade_edges(norm_peak(sig * env, 0.28), 0.006, 0.05)


def sfx_ignite(rng: np.random.Generator) -> np.ndarray:
    dur = 1.05
    n = int(dur * SR)
    t = np.arange(n) / SR
    rumble = band_noise(n, 45, 240, rng) * 0.9
    roar = band_noise(n, 240, 1400, rng) * 0.48
    env = np.clip(t / 0.08, 0, 1) ** 1.2 * np.exp(-np.maximum(t - 0.25, 0) / 0.38)
    crackle = band_noise(n, 1800, 5200, rng) * (rng.random(n) > 0.992) * 1.2
    sig = (rumble + roar + crackle) * env
    return fade_edges(norm_peak(sig, 0.30), 0.01, 0.08)


def sfx_scan(rng: np.random.Generator) -> np.ndarray:
    dur = 0.62
    n = int(dur * SR)
    t = np.arange(n) / SR
    pulses = np.zeros(n)
    for k, f in enumerate([587.33, 783.99, 987.77, 1174.66]):
        st = k * 0.13
        local = t - st
        seg = np.sin(2 * np.pi * f * local) * np.exp(-np.maximum(local, 0) / 0.055)
        pulses += seg * (local >= 0) * np.clip(local / 0.006, 0, 1)
    air = band_noise(n, 3500, 9000, rng) * 0.08 * np.sin(np.pi * t / dur) ** 2
    return fade_edges(norm_peak(pulses * 0.75 + air, 0.18), 0.004, 0.05)


# ----------------------------------------------------------------------------
# BGM (dark space ambient, 72 BPM, 481 s)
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
    # Progresi gelap-minimalis: Dm(add9) -> Bb maj7 -> Gm9 -> A7sus4
    chords = [
        [73.42, 110.00, 146.83, 174.61, 220.00, 329.63],   # Dm add9
        [58.27, 87.31, 116.54, 146.83, 220.00, 261.63],    # Bb maj7
        [98.00, 146.83, 174.61, 220.00, 233.08, 293.66],   # Gm9
        [55.00, 82.41, 123.47, 164.81, 196.00, 293.66],    # A7sus4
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
            w = 0.95 / (1.0 + 0.30 * i)
            lfo = 0.76 + 0.24 * np.sin(2 * np.pi * 0.075 * t + i * 1.3 + ci * 0.7)
            det = 1.0 + (0.0019 if i % 2 == 0 else -0.0017)
            left = np.zeros(seg_n)
            right = np.zeros(seg_n)
            for partial, pw in ((1.0, 1.0), (2.0, 0.22), (3.0, 0.06)):
                ph = i * 1.7 + partial * 0.9
                left += pw * np.sin(2 * np.pi * f * partial * t + ph)
                right += pw * np.sin(2 * np.pi * f * det * partial * t + ph + 0.35)
            pan = 0.5 + 0.26 * (1 if i % 2 == 0 else -1)
            seg[:, 0] += left * lfo * w * (1.0 - pan)
            seg[:, 1] += right * lfo * w * pan
            if i == 0:
                sub += np.sin(2 * np.pi * f * 0.5 * t) * 0.65 + np.sin(2 * np.pi * f * t + 0.2) * 0.35

        window = np.ones(seg_n)
        ni = min(int(xfade * SR), seg_n)
        window[:ni] = np.sin(0.5 * np.pi * np.arange(ni) / ni) ** 2
        rel_start = min(int(chord_len * SR), seg_n)
        if rel_start < seg_n:
            rn = seg_n - rel_start
            window[rel_start:] = np.cos(0.5 * np.pi * np.arange(rn) / rn) ** 2
        if start + seg_n / SR > DUR - 2.5:
            fn = min(int(4.0 * SR), seg_n)
            window[-fn:] *= np.cos(0.5 * np.pi * np.arange(fn) / fn) ** 2

        base = int(start * SR)
        end = min(base + seg_n, n_total)
        seg = seg[: end - base] * window[: end - base, None]
        mix[base:end] += (seg * 0.17).astype(np.float32)
        s = sub[: end - base] * window[: end - base] * 0.080
        mix[base:end, 0] += s.astype(np.float32)
        mix[base:end, 1] += s.astype(np.float32)

    # Deep slow "engine pulse" every two beats
    thump_n = int(0.60 * SR)
    tt = np.arange(thump_n) / SR
    thump = np.sin(2 * np.pi * np.cumsum(56.0 * np.exp(-tt * 8.0) + 36.0) / SR) * np.exp(-tt / 0.14)
    thump *= np.clip(tt / 0.007, 0, 1) * 0.095
    k = 0
    step = 2 * beat
    while k * step < DUR - 2.0:
        idx = int(k * step * SR)
        m = min(thump_n, n_total - idx)
        if m > 0:
            mid = (0.5 + 0.12 * (k % 2)) * thump[:m]
            mix[idx:idx + m, 0] += mid.astype(np.float32)
            mix[idx:idx + m, 1] += mid.astype(np.float32)
        k += 1

    # Shaker/air tick on every beat, gentle
    tick_n = int(0.07 * SR)
    tn = np.arange(tick_n) / SR
    tick = (band_noise(tick_n, 4800, 10000, rng) * np.exp(-tn / 0.013)) * 0.012
    tick[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    k = 0
    while k * beat < DUR - 2.0:
        idx = int(k * beat * SR)
        m = min(tick_n, n_total - idx)
        pan = 0.35 + 0.3 * (k % 2)
        mix[idx:idx + m, 0] += (tick[:m] * (1 - pan)).astype(np.float32)
        mix[idx:idx + m, 1] += (tick[:m] * pan).astype(np.float32)
        k += 1

    # Sparse high "signal" motif every 2 bars, D minor pentatonic-ish
    motif = [0, 3, 4, 2, 5, 1, 3, 2, 4, 0, 2, 5]
    k = 0
    pl_n = int(1.8 * SR)
    pt = np.arange(pl_n) / SR
    while k * 2 * bar < DUR - 4.0:
        ci = int((k * 2 * bar) // chord_len) % len(chords)
        notes = chords[ci]
        note = notes[motif[k % len(motif)] % len(notes)] * 2.0
        if note > 1800:
            note *= 0.5
        sig = (
            np.sin(2 * np.pi * note * pt)
            + 0.28 * np.sin(2 * np.pi * 2 * note * pt)
            + 0.10 * np.sin(2 * np.pi * 3 * note * pt)
        ) * np.exp(-pt / 0.50) * np.clip(pt / 0.014, 0, 1) * 0.032
        idx = int((k * 2 * bar + 0.02) * SR)
        m = min(pl_n, n_total - idx)
        if m > 0:
            pan = 0.3 if k % 2 == 0 else 0.7
            mix[idx:idx + m, 0] += (sig[:m] * (1 - pan)).astype(np.float32)
            mix[idx:idx + m, 1] += (sig[:m] * pan).astype(np.float32)
        k += 1

    # Faint high airy bed so there is never digital silence (kept very low)
    air = band_noise(n_total, 500, 3200, rng).astype(np.float32)
    air_mod = (0.55 + 0.25 * np.sin(2 * np.pi * 0.037 * np.arange(n_total) / SR)).astype(np.float32)
    air *= air_mod * 0.0045
    mix[:, 0] += air
    mix[:, 1] += np.roll(air, 733) * 0.92

    # Global fades
    nf_in = int(2.0 * SR)
    mix[:nf_in] *= np.linspace(0.0, 1.0, nf_in, dtype=np.float32)[:, None] ** 1.5
    nf_out = int(4.2 * SR)
    mix[-nf_out:] *= np.linspace(1.0, 0.0, nf_out, dtype=np.float32)[:, None] ** 1.5

    # Loudness normalise to target LUFS
    BGM_DIR.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="ssbgm-"))
    tmp_wav = tmp_dir / "bgm.wav"
    write_wav(tmp_wav, mix)
    measured = measure_lufs(tmp_wav)
    gain = 10 ** ((target_lufs - measured) / 20.0)
    mix = (mix * gain).astype(np.float32)
    peak = float(np.max(np.abs(mix)))
    print(f"BGM measured {measured:.2f} LUFS -> gain {gain:.3f} ({20*np.log10(gain):+.2f} dB), peak {peak:.3f}")

    write_wav(tmp_wav, mix)
    out_mp3 = BGM_DIR / "starship-catch-bgm.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(tmp_wav),
         "-codec:a", "libmp3lame", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(out_mp3)],
        check=True,
    )
    tmp_wav.unlink(missing_ok=True)
    try:
        tmp_dir.rmdir()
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


def main() -> None:
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED + 1)
    sfx = {
        "ss-tick.wav": sfx_tick(1850.0, rng),
        "ss-tick-hi.wav": sfx_tick(2550.0, rng),
        "ss-whoosh.wav": sfx_whoosh(rng),
        "ss-sub.wav": sfx_sub(rng),
        "ss-chord.wav": sfx_chord(rng),
        "ss-shimmer.wav": sfx_shimmer(rng),
        "ss-hydraulic.wav": sfx_hydraulic(rng),
        "ss-clamp.wav": sfx_clamp(rng),
        "ss-beep.wav": sfx_beep(rng),
        "ss-alarm.wav": sfx_alarm(rng),
        "ss-abort.wav": sfx_abort(rng),
        "ss-ignite.wav": sfx_ignite(rng),
        "ss-scan.wav": sfx_scan(rng),
    }
    for name, data in sfx.items():
        write_wav(SFX_DIR / name, data)
    print(f"SFX: {len(sfx)} file di {SFX_DIR.relative_to(ROOT)}")

    bgm = synth_bgm()
    print(f"BGM: {bgm.relative_to(ROOT)} ({bgm.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
