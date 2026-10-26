"""
Generates the game's audio from scratch as 16-bit mono WAV files.

Everything here is synthesized, so there are no licensing questions and the
audio can be regenerated at any time:

    python tools/gen_audio.py

Output: assets/audio/*.wav
"""

from __future__ import annotations

import math
import os
import random
import struct
import wave

SAMPLE_RATE = 22050
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "audio")

# Equal-tempered note table, A4 = 440.
def note(name: str) -> float:
    names = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5,
             "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
    pitch, octave = name[:-1], int(name[-1])
    midi = 12 * (octave + 1) + names[pitch]
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def sine(t: float, freq: float, phase: float = 0.0) -> float:
    return math.sin(2.0 * math.pi * freq * t + phase)


def square(t: float, freq: float, duty: float = 0.5) -> float:
    return 1.0 if (t * freq) % 1.0 < duty else -1.0


def triangle(t: float, freq: float) -> float:
    x = (t * freq) % 1.0
    return 4.0 * x - 1.0 if x < 0.5 else 3.0 - 4.0 * x


def saw(t: float, freq: float) -> float:
    return 2.0 * ((t * freq) % 1.0) - 1.0


def env(t: float, dur: float, attack: float = 0.01, release: float = 0.08) -> float:
    """Simple AR envelope, 0..1."""
    if t < 0.0 or t > dur:
        return 0.0
    a = min(1.0, t / attack) if attack > 0 else 1.0
    r = min(1.0, (dur - t) / release) if release > 0 else 1.0
    return max(0.0, min(a, r))


def add(buffer: list[float], start: float, dur: float, gen) -> None:
    """Mix generator(t_in_note, i) into buffer starting at `start` seconds."""
    begin = int(start * SAMPLE_RATE)
    count = int(dur * SAMPLE_RATE)
    for i in range(count):
        idx = begin + i
        if idx >= len(buffer):
            break
        buffer[idx] += gen(i / SAMPLE_RATE, i)


def normalize(buffer: list[float], peak: float = 0.7) -> list[float]:
    hi = max((abs(v) for v in buffer), default=0.0)
    if hi < 1e-9:
        return buffer
    gain = peak / hi
    return [v * gain for v in buffer]


def write_wav(name: str, buffer: list[float], peak: float = 0.7) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    data = normalize(buffer, peak)
    frames = bytearray()
    for v in data:
        s = int(max(-1.0, min(1.0, v)) * 32767)
        frames += struct.pack("<h", s)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(bytes(frames))
    print(f"  {name:22s} {len(data) / SAMPLE_RATE:5.2f}s  {len(frames) // 1024:4d} KB")


# --------------------------------------------------------------------------
# Music: 16-second loop, 120 BPM, four-chord chiptune progression.
# --------------------------------------------------------------------------

def make_music() -> list[float]:
    bpm = 120.0
    beat = 60.0 / bpm          # 0.5 s
    bars = 8
    total = beat * 4 * bars     # 16 s
    buf = [0.0] * int(total * SAMPLE_RATE)

    # Am - F - C - G, two bars each.
    chords = [
        ("A2", ["A3", "C4", "E4"]),
        ("A2", ["A3", "C4", "E4"]),
        ("F2", ["F3", "A3", "C4"]),
        ("F2", ["F3", "A3", "C4"]),
        ("C3", ["C4", "E4", "G4"]),
        ("C3", ["C4", "E4", "G4"]),
        ("G2", ["G3", "B3", "D4"]),
        ("G2", ["G3", "B3", "D4"]),
    ]

    for bar, (bass_name, arp) in enumerate(chords):
        bar_start = bar * 4 * beat

        # Bass: one note per beat, soft square.
        for b in range(4):
            f = note(bass_name)
            add(buf, bar_start + b * beat, beat * 0.9,
                lambda t, i, f=f: square(t, f, 0.35) * env(t, beat * 0.9, 0.01, 0.12) * 0.30)

        # Arpeggio: eighth notes through the chord tones, triangle.
        for step in range(8):
            f = note(arp[step % len(arp)]) * (2.0 if step >= 6 else 1.0)
            add(buf, bar_start + step * beat * 0.5, beat * 0.46,
                lambda t, i, f=f: triangle(t, f) * env(t, beat * 0.46, 0.005, 0.10) * 0.20)

        # Kick on 1 and 3, hat on the off-beats.
        for b in (0, 2):
            add(buf, bar_start + b * beat, 0.12,
                lambda t, i: sine(t, 120.0 * math.exp(-t * 18.0)) * env(t, 0.12, 0.001, 0.10) * 0.55)
        for step in (1, 3, 5, 7):
            add(buf, bar_start + step * beat * 0.5, 0.03,
                lambda t, i: (random.random() * 2 - 1) * env(t, 0.03, 0.001, 0.02) * 0.10)

    return buf


# --------------------------------------------------------------------------
# Sound effects
# --------------------------------------------------------------------------

def make_click() -> list[float]:
    dur = 0.055
    buf = [0.0] * int(dur * SAMPLE_RATE)
    add(buf, 0.0, dur, lambda t, i: square(t, 940.0, 0.5) * env(t, dur, 0.001, 0.04) * 0.5)
    return buf


def make_point() -> list[float]:
    dur = 0.16
    buf = [0.0] * int(dur * SAMPLE_RATE)
    add(buf, 0.0, 0.07, lambda t, i: triangle(t, note("A5")) * env(t, 0.07, 0.002, 0.05) * 0.5)
    add(buf, 0.06, 0.10, lambda t, i: triangle(t, note("E6")) * env(t, 0.10, 0.002, 0.07) * 0.45)
    return buf


def make_hit() -> list[float]:
    dur = 0.38
    buf = [0.0] * int(dur * SAMPLE_RATE)
    # Body: falling saw.
    add(buf, 0.0, dur, lambda t, i: saw(t, 220.0 * math.exp(-t * 4.5)) * env(t, dur, 0.002, 0.20) * 0.55)
    # Crack: noise burst.
    add(buf, 0.0, 0.12, lambda t, i: (random.random() * 2 - 1) * env(t, 0.12, 0.001, 0.10) * 0.45)
    # Sub thump.
    add(buf, 0.0, 0.16, lambda t, i: sine(t, 90.0 * math.exp(-t * 12.0)) * env(t, 0.16, 0.001, 0.12) * 0.6)
    return buf


def make_shield() -> list[float]:
    dur = 0.45
    buf = [0.0] * int(dur * SAMPLE_RATE)
    add(buf, 0.0, dur, lambda t, i: sine(t, 420.0 + 1400.0 * (t / dur)) * env(t, dur, 0.01, 0.25) * 0.35)
    add(buf, 0.0, dur, lambda t, i: sine(t, 640.0 + 900.0 * (t / dur)) * env(t, dur, 0.01, 0.25) * 0.18)
    add(buf, 0.02, 0.10, lambda t, i: (random.random() * 2 - 1) * env(t, 0.10, 0.001, 0.08) * 0.10)
    return buf


def make_start() -> list[float]:
    dur = 0.42
    buf = [0.0] * int(dur * SAMPLE_RATE)
    for i, n in enumerate(["C5", "E5", "G5"]):
        add(buf, i * 0.09, 0.20, lambda t, i, f=note(n): triangle(t, f) * env(t, 0.20, 0.004, 0.14) * 0.45)
    return buf


def make_gameover() -> list[float]:
    dur = 0.95
    buf = [0.0] * int(dur * SAMPLE_RATE)
    for i, n in enumerate(["G4", "E4", "C4", "G3"]):
        add(buf, i * 0.16, 0.30,
            lambda t, i, f=note(n): (triangle(t, f) * 0.6 + square(t, f * 0.5, 0.25) * 0.25)
            * env(t, 0.30, 0.005, 0.20) * 0.45)
    return buf


def make_milestone() -> list[float]:
    dur = 0.35
    buf = [0.0] * int(dur * SAMPLE_RATE)
    for i, n in enumerate(["E5", "B5"]):
        add(buf, i * 0.10, 0.22, lambda t, i, f=note(n): sine(t, f) * env(t, 0.22, 0.003, 0.16) * 0.5)
    return buf


def main() -> None:
    random.seed(7)
    print("Generating audio into", OUT_DIR)
    write_wav("music_loop.wav", make_music(), peak=0.55)
    write_wav("sfx_click.wav", make_click(), peak=0.6)
    write_wav("sfx_point.wav", make_point(), peak=0.6)
    write_wav("sfx_hit.wav", make_hit(), peak=0.85)
    write_wav("sfx_shield.wav", make_shield(), peak=0.6)
    write_wav("sfx_start.wav", make_start(), peak=0.65)
    write_wav("sfx_gameover.wav", make_gameover(), peak=0.7)
    write_wav("sfx_milestone.wav", make_milestone(), peak=0.6)
    print("Done.")


if __name__ == "__main__":
    main()
