"""
Persistent high-score and tour progression storage for KungFu Montenegro (v1.1.0).
Stores records in ~/.local/share/kungfu-me/highscores.json with safe fallback.
"""

from __future__ import annotations

import json
import os
from typing import Any


def default_scores_path() -> str:
    base = os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share")
    folder = os.path.join(base, "kungfu-me")
    try:
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, "highscores.json")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".kungfu_scores.json")
        return fallback


class ScoreTracker:
    """Tracks run points and persists best points, cycle, and belt rank."""

    def __init__(self, path: str | None = None) -> None:
        self.path = path or default_scores_path()
        self.best_points: int = 0
        self.best_cycle: int = 1
        self.best_belt: str = "WHITE BELT"
        self.load()

    def load(self) -> None:
        if not os.path.isfile(self.path):
            return
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data: dict[str, Any] = json.load(f)
            self.best_points = max(0, int(data.get("best_points", 0)))
            self.best_cycle = max(1, int(data.get("best_cycle", 1)))
            belt = str(data.get("best_belt", "WHITE BELT")).strip()
            if belt:
                self.best_belt = belt
        except Exception:
            pass

    def save(self) -> None:
        try:
            parent = os.path.dirname(self.path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            payload = {
                "best_points": self.best_points,
                "best_cycle": self.best_cycle,
                "best_belt": self.best_belt,
            }
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
        except Exception:
            pass

    def record_progress(self, points: int, cycle: int = 1, belt: str = "") -> bool:
        """Update persistent records if any metric improved. Returns True if updated."""
        changed = False
        if points > self.best_points:
            self.best_points = int(points)
            changed = True
        if cycle > self.best_cycle:
            self.best_cycle = int(cycle)
            changed = True
        if belt and cycle >= self.best_cycle and belt != self.best_belt:
            self.best_belt = belt
            changed = True
        if changed:
            self.save()
        return changed
