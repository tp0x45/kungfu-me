"""
Procedural 16-bit arcade synthesizer using NumPy and pygame.mixer.
Generates all sound effects (gong, whooshes, impacts, block, kiai shout,
round fanfare) and an optional Balkan/pentatonic kung-fu groove loop in memory.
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

        t = np.linspace(0, 0.14, int(SAMPLE_RATE * 0.14), False)
        noise = rng.uniform(-1.0, 1.0, len(t))
        env = np.sin(np.pi * (t / 0.14)) ** 1.4
        kernel = np.ones(14) / 14.0
        whoosh = np.convolve(noise, kernel, mode="same") * env * 0.55
        self.sounds["whoosh"] = _to_sound(whoosh)

        t = np.linspace(0, 0.16, int(SAMPLE_RATE * 0.16), False)
        freq = 165.0 * np.exp(-t * 16.0) + 48.0
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        body = np.sin(phase) * np.exp(-t * 20.0)
        snap = rng.uniform(-1.0, 1.0, len(t)) * np.exp(-t * 48.0) * 0.55
        self.sounds["hit_light"] = _to_sound((body * 0.8 + snap) * 0.85)

        t = np.linspace(0, 0.26, int(SAMPLE_RATE * 0.26), False)
        freq = 140.0 * np.exp(-t * 12.0) + 36.0
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        body = np.tanh(2.2 * np.sin(phase)) * np.exp(-t * 13.0)
        crunch = rng.uniform(-1.0, 1.0, len(t)) * np.exp(-t * 28.0) * 0.65
        self.sounds["hit_heavy"] = _to_sound((body * 0.85 + crunch) * 0.9)

        t = np.linspace(0, 0.11, int(SAMPLE_RATE * 0.11), False)
        clack = (
            np.sin(2 * np.pi * 520 * t) * 0.5
            + np.sin(2 * np.pi * 890 * t) * 0.4
            + np.sign(np.sin(2 * np.pi * 240 * t)) * 0.2
        ) * np.exp(-t * 36.0)
        self.sounds["block"] = _to_sound(clack * 0.75)

        t = np.linspace(0, 0.24, int(SAMPLE_RATE * 0.24), False)
        pitch = 310.0 + 95.0 * np.sin(np.pi * (t / 0.24)) - 70.0 * (t / 0.24)
        phase = 2 * np.pi * np.cumsum(pitch) / SAMPLE_RATE
        saw = 2.0 * ((phase / (2 * np.pi)) % 1.0) - 1.0
        formant1 = np.sin(2 * np.pi * 780 * t)
        formant2 = np.sin(2 * np.pi * 1240 * t)
        vocal = np.tanh((saw * 0.6 + formant1 * 0.35 + formant2 * 0.25) * 1.6)
        env = np.sin(np.pi * (t / 0.24)) ** 0.7
        self.sounds["kiai"] = _to_sound(vocal * env * 0.6)

        t = np.linspace(0, 1.35, int(SAMPLE_RATE * 1.35), False)
        carrier = 112.0
        mod1 = np.sin(2 * np.pi * 168.0 * t) * 2.4 * np.exp(-t * 2.6)
        mod2 = np.sin(2 * np.pi * 293.0 * t) * 1.3 * np.exp(-t * 4.5)
        gong = (
            np.sin(2 * np.pi * carrier * t + mod1 + mod2) * np.exp(-t * 1.9)
            + 0.35 * np.sin(2 * np.pi * 224.0 * t) * np.exp(-t * 2.8)
        )
        self.sounds["gong"] = _to_sound(gong * 0.85)

        notes = [293.66, 311.13, 369.99, 440.0, 587.33]
        segments = []
        for idx, f in enumerate(notes):
            dur = 0.09 if idx < len(notes) - 1 else 0.28
            tn = np.linspace(0, dur, int(SAMPLE_RATE * dur), False)
            sq = np.sign(np.sin(2 * np.pi * f * tn)) * 0.35
            tri = (2 * np.abs(2 * ((f * tn) % 1.0) - 1) - 1) * 0.45
            env = np.exp(-tn * (8.0 if idx < len(notes) - 1 else 4.0))
            segments.append((sq + tri) * env)
        self.sounds["point"] = _to_sound(np.concatenate(segments) * 0.75)

        t = np.linspace(0, 0.06, int(SAMPLE_RATE * 0.06), False)
        blip = np.sign(np.sin(2 * np.pi * 660 * t)) * np.exp(-t * 28.0) * 0.45
        self.sounds["menu"] = _to_sound(blip)

        beat_dur = 0.165
        pattern = [
            146.83, 0, 146.83, 155.56, 185.00, 155.56, 146.83,
            130.81, 0, 130.81, 146.83, 155.56, 185.00, 220.00,
            146.83, 0, 220.00, 185.00, 155.56, 146.83, 130.81,
            110.00, 130.81, 146.83, 0, 185.00, 155.56, 146.83,
        ]
        loop_parts = []
        for step, freq in enumerate(pattern):
            ts = np.linspace(0, beat_dur, int(SAMPLE_RATE * beat_dur), False)
            if freq > 0:
                tri = 2 * np.abs(2 * ((freq * ts) % 1.0) - 1) - 1
                bass = tri * np.exp(-ts * 7.2) * 0.42
            else:
                bass = np.zeros_like(ts)
            bar_pos = step % 7
            if bar_pos in (0, 3, 5):
                perc = rng.uniform(-1.0, 1.0, len(ts)) * np.exp(-ts * 58.0) * 0.16
            else:
                perc = np.zeros_like(ts)
            loop_parts.append(bass + perc)
        self.music_sound = _to_sound(np.concatenate(loop_parts))
