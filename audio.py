"""
Enhanced 16-bit arcade synthesizer using NumPy and pygame.mixer (v0.7.0).
Synthesizes rich FM bronze gong, dual-formant kiai shouts, metallic strike clash,
layered sub-bass + foley impact punches/kicks, wooden blocks, and a 7/8
Balkan-pentatonic bass + plucked lead groove loop in memory.
"""

from __future__ import annotations

import numpy as np
import pygame

from config import AUDIO_MODES

SAMPLE_RATE = 22050


def _to_sound(mono_wave: np.ndarray) -> pygame.mixer.Sound:
    clipped = np.clip(mono_wave, -1.0, 1.0)
    pcm = (clipped * 32767).astype(np.int16)
    stereo = np.column_stack((pcm, pcm))
    return pygame.sndarray.make_sound(stereo)


def _pluck_note(freq: float, duration: float, rng: np.random.Generator) -> np.ndarray:
    """Karplus-Strong inspired plucked string / gusle-lute harmonic voice."""
    n_samples = int(SAMPLE_RATE * duration)
    if freq <= 0:
        return np.zeros(n_samples, dtype=np.float64)
    period = max(2, int(SAMPLE_RATE / freq))
    buf = rng.uniform(-1.0, 1.0, period)
    out = np.zeros(n_samples, dtype=np.float64)
    idx = 0
    for i in range(n_samples):
        out[i] = buf[idx]
        next_idx = (idx + 1) % period
        buf[idx] = 0.992 * 0.5 * (buf[idx] + buf[next_idx])
        idx = next_idx
    env = np.exp(-np.linspace(0, duration, n_samples, False) * 3.5)
    return out * env


class RetroSoundEngine:
    """Self-contained procedural synth engine with 3-state audio toggle."""

    def __init__(self, enabled: bool = True) -> None:
        self.enabled = enabled
        self.mode_index = 0
        self.sounds: dict[str, pygame.mixer.Sound] = {}
        self.music_channel: pygame.mixer.Channel | None = None
        self.music_sound: pygame.mixer.Sound | None = None

        if not self.enabled:
            return

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=2, buffer=512)
            self._build_bank()
        except pygame.error:
            self.enabled = False

    @property
    def mode_label(self) -> str:
        return AUDIO_MODES[self.mode_index]

    def cycle_mode(self) -> str:
        self.mode_index = (self.mode_index + 1) % len(AUDIO_MODES)
        self._update_music_state()
        return self.mode_label

    def _update_music_state(self) -> None:
        if not self.enabled or self.music_sound is None:
            return
        if self.mode_index == 0:
            if self.music_channel is None or not self.music_channel.get_busy():
                self.music_channel = self.music_sound.play(loops=-1)
            if self.music_channel:
                self.music_channel.set_volume(0.24)
        else:
            if self.music_channel:
                self.music_channel.stop()

    def start_music(self) -> None:
        self._update_music_state()

    def stop_music(self) -> None:
        if self.music_channel:
            self.music_channel.stop()

    def play(self, name: str, volume: float = 0.75) -> None:
        if not self.enabled or self.mode_index == 2:
            return
        snd = self.sounds.get(name)
        if snd:
            snd.set_volume(volume)
            snd.play()

    def _build_bank(self) -> None:
        rng = np.random.default_rng(42)

        # 1. Air Whoosh
        t = np.linspace(0, 0.15, int(SAMPLE_RATE * 0.15), False)
        noise = rng.uniform(-1.0, 1.0, len(t))
        env = np.sin(np.pi * (t / 0.15)) ** 1.3
        kernel = np.ones(12) / 12.0
        whoosh = np.convolve(noise, kernel, mode="same") * env * 0.58
        self.sounds["whoosh"] = _to_sound(whoosh)

        # 2. Light Hit
        t = np.linspace(0, 0.17, int(SAMPLE_RATE * 0.17), False)
        freq = 175.0 * np.exp(-t * 18.0) + 52.0
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        body = np.sin(phase) * np.exp(-t * 19.0)
        snap = rng.uniform(-1.0, 1.0, len(t)) * np.exp(-t * 45.0) * 0.62
        self.sounds["hit_light"] = _to_sound((body * 0.8 + snap) * 0.88)

        # 3. Heavy Hit
        t = np.linspace(0, 0.28, int(SAMPLE_RATE * 0.28), False)
        freq = 148.0 * np.exp(-t * 12.5) + 34.0
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        sub = np.tanh(2.5 * np.sin(phase)) * np.exp(-t * 12.0)
        crunch = rng.uniform(-1.0, 1.0, len(t)) * np.exp(-t * 26.0) * 0.72
        self.sounds["hit_heavy"] = _to_sound((sub * 0.88 + crunch) * 0.92)

        # 4. Block / Parry
        t = np.linspace(0, 0.12, int(SAMPLE_RATE * 0.12), False)
        clack = (
            np.sin(2 * np.pi * 540 * t) * 0.52
            + np.sin(2 * np.pi * 920 * t) * 0.42
            + np.sign(np.sin(2 * np.pi * 250 * t)) * 0.22
        ) * np.exp(-t * 34.0)
        self.sounds["block"] = _to_sound(clack * 0.78)

        # 5. Simultaneous Strike Clash (high-energy metallic ring)
        t = np.linspace(0, 0.22, int(SAMPLE_RATE * 0.22), False)
        clash = (
            np.sin(2 * np.pi * 780 * t) * 0.45
            + np.sin(2 * np.pi * 1175 * t) * 0.40
            + np.sin(2 * np.pi * 1640 * t) * 0.30
        ) * np.exp(-t * 18.0)
        self.sounds["clash"] = _to_sound(clash * 0.85)

        # 6. Kiai ("WATAA!" dual-formant vocal shout)
        t = np.linspace(0, 0.25, int(SAMPLE_RATE * 0.25), False)
        pitch = 320.0 + 105.0 * np.sin(np.pi * (t / 0.25)) - 75.0 * (t / 0.25)
        phase = 2 * np.pi * np.cumsum(pitch) / SAMPLE_RATE
        saw = 2.0 * ((phase / (2 * np.pi)) % 1.0) - 1.0
        formant1 = np.sin(2 * np.pi * 760 * t)
        formant2 = np.sin(2 * np.pi * 1280 * t)
        vocal = np.tanh((saw * 0.58 + formant1 * 0.36 + formant2 * 0.26) * 1.75)
        env = np.sin(np.pi * (t / 0.25)) ** 0.65
        self.sounds["kiai"] = _to_sound(vocal * env * 0.64)

        # 7. Bronze Temple Gong
        t = np.linspace(0, 1.45, int(SAMPLE_RATE * 1.45), False)
        carrier = 110.0
        mod1 = np.sin(2 * np.pi * 165.0 * t) * 2.5 * np.exp(-t * 2.4)
        mod2 = np.sin(2 * np.pi * 289.0 * t) * 1.4 * np.exp(-t * 4.2)
        gong = (
            np.sin(2 * np.pi * carrier * t + mod1 + mod2) * np.exp(-t * 1.8)
            + 0.38 * np.sin(2 * np.pi * 220.0 * t) * np.exp(-t * 2.6)
            + 0.20 * np.sin(2 * np.pi * 330.0 * t) * np.exp(-t * 3.4)
        )
        self.sounds["gong"] = _to_sound(gong * 0.88)

        # 8. Point / Victory Fanfare
        notes = [293.66, 311.13, 369.99, 440.0, 587.33]
        segments = []
        for idx, f in enumerate(notes):
            dur = 0.09 if idx < len(notes) - 1 else 0.30
            tn = np.linspace(0, dur, int(SAMPLE_RATE * dur), False)
            sq = np.sign(np.sin(2 * np.pi * f * tn)) * 0.32
            tri = (2 * np.abs(2 * ((f * tn) % 1.0) - 1) - 1) * 0.48
            env = np.exp(-tn * (8.0 if idx < len(notes) - 1 else 3.8))
            segments.append((sq + tri) * env)
        self.sounds["point"] = _to_sound(np.concatenate(segments) * 0.78)

        # 9. Menu select blip
        t = np.linspace(0, 0.06, int(SAMPLE_RATE * 0.06), False)
        blip = np.sign(np.sin(2 * np.pi * 660 * t)) * np.exp(-t * 28.0) * 0.45
        self.sounds["menu"] = _to_sound(blip)

        # 10. Background 7/8 Montenegrin-KungFu Groove Loop
        beat_dur = 0.165
        bass_pattern = [
            146.83, 0, 146.83, 155.56, 185.00, 155.56, 146.83,
            130.81, 0, 130.81, 146.83, 155.56, 185.00, 220.00,
            146.83, 0, 220.00, 185.00, 155.56, 146.83, 130.81,
            110.00, 130.81, 146.83, 0, 185.00, 155.56, 146.83,
        ]
        lead_pattern = [
            587.33, 0, 0, 622.25, 0, 739.99, 0,
            523.25, 0, 0, 587.33, 0, 622.25, 0,
            587.33, 0, 880.00, 0, 739.99, 0, 622.25,
            587.33, 0, 0, 440.00, 0, 587.33, 0,
        ]
        loop_parts = []
        for step, (bfreq, lfreq) in enumerate(zip(bass_pattern, lead_pattern)):
            ts = np.linspace(0, beat_dur, int(SAMPLE_RATE * beat_dur), False)
            if bfreq > 0:
                tri = 2 * np.abs(2 * ((bfreq * ts) % 1.0) - 1) - 1
                bass = tri * np.exp(-ts * 7.0) * 0.38
            else:
                bass = np.zeros_like(ts)

            lead = _pluck_note(lfreq, beat_dur, rng) * 0.26 if lfreq > 0 else np.zeros_like(ts)

            bar_pos = step % 7
            if bar_pos == 0:
                drum = np.sin(2 * np.pi * 78.0 * np.exp(-ts * 14.0) * ts) * np.exp(-ts * 22.0) * 0.32
            elif bar_pos in (3, 5):
                drum = rng.uniform(-1.0, 1.0, len(ts)) * np.exp(-ts * 56.0) * 0.16
            else:
                drum = np.zeros_like(ts)

            loop_parts.append(bass + lead + drum)
        self.music_sound = _to_sound(np.concatenate(loop_parts))
