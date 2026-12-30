"""
16-bit retro arcade sprite sheet slicer, connected-component cleaner, palette
recolorer, and edge-safe renderer for fighters and the traditional Montenegrin
referee in KungFu Montenegro (v1.1.2).

Uses alpha-aware surface operations so per-pixel transparency is never replaced
by an opaque black rectangle when sprites move or recolor.
"""

from __future__ import annotations

from collections import deque
import math
import os
import pygame

from config import BASE_WIDTH, FLOOR_Y, PALETTE, resource_path
from fighter import Fighter

POSE_STANCE = 0
POSE_PUNCH = 1
POSE_DIAG_PUNCH = 2
POSE_HIGH_KICK = 3
POSE_SWEEP = 4
POSE_BLOCK = 5

REF_POSE_IDLE = 0
REF_POSE_HALF_POINT = 1
REF_POSE_FULL_POINT = 2
REF_POSE_SPREAD = 3

POSE_Y_OFFSET: dict[int, int] = {
    POSE_STANCE: 2,
    POSE_PUNCH: 2,
    POSE_DIAG_PUNCH: 2,
    POSE_HIGH_KICK: 2,
    POSE_SWEEP: 5,
    POSE_BLOCK: 2,
}


class _BaseComponentSpriteBank:
    """Alpha-safe background removal and connected-component pose slicer."""

    @staticmethod
    def _cache_dir() -> str:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".sprite_cache")
        try:
            os.makedirs(local_dir, exist_ok=True)
            probe = os.path.join(local_dir, ".write_test")
            with open(probe, "w", encoding="utf-8") as pf:
                pf.write("ok")
            os.remove(probe)
            return local_dir
        except OSError:
            xdg_cache = os.environ.get("XDG_CACHE_HOME") or os.path.expanduser("~/.cache")
            user_dir = os.path.join(xdg_cache, "kungfu-me")
            os.makedirs(user_dir, exist_ok=True)
            return user_dir

    @classmethod
    def _load_cached_poses(cls, sheet_path: str, prefix: str, expected_count: int) -> list[pygame.Surface] | None:
        # 1. Check pre-baked poses bundled inside assets/sprite_cache/ (instant startup!)
        bundled_dir = resource_path(os.path.join("assets", "sprite_cache"))
        bundled_paths = [os.path.join(bundled_dir, f"{prefix}_{i}.png") for i in range(expected_count)]
        if all(os.path.isfile(p) for p in bundled_paths):
            try:
                return [
                    pygame.image.load(p).convert_alpha() if pygame.display.get_surface() else pygame.image.load(p)
                    for p in bundled_paths
                ]
            except Exception:
                pass

        # 2. Fall back to user/local disk cache keyed by sheet size + mtime
        try:
            st = os.stat(sheet_path)
            tag = f"{prefix}_{st.st_size}_{int(st.st_mtime)}"
            cdir = cls._cache_dir()
            paths = [os.path.join(cdir, f"{tag}_{i}.png") for i in range(expected_count)]
            if not all(os.path.isfile(p) for p in paths):
                return None
            return [pygame.image.load(p).convert_alpha() if pygame.display.get_surface() else pygame.image.load(p) for p in paths]
        except Exception:
            return None

    @classmethod
    def _save_cached_poses(cls, sheet_path: str, prefix: str, poses: list[pygame.Surface]) -> None:
        try:
            st = os.stat(sheet_path)
            tag = f"{prefix}_{st.st_size}_{int(st.st_mtime)}"
            cdir = cls._cache_dir()
            for i, surf in enumerate(poses):
                pygame.image.save(surf, os.path.join(cdir, f"{tag}_{i}.png"))
        except Exception:
            pass

    @staticmethod
    def _flood_remove_white_bg(surf: pygame.Surface, threshold: int = 235) -> None:
        w, h = surf.get_size()
        if w <= 0 or h <= 0:
            return
        visited = bytearray(w * h)
        q: deque[tuple[int, int]] = deque()

        def is_bg(px: pygame.Color) -> bool:
            return px.a == 0 or (
                px.r >= threshold and px.g >= threshold and px.b >= threshold
            )

        for x in range(w):
            for y in (0, h - 1):
                if is_bg(surf.get_at((x, y))):
                    idx = y * w + x
                    if not visited[idx]:
                        visited[idx] = 1
                        surf.set_at((x, y), (0, 0, 0, 0))
                        q.append((x, y))
        for y in range(h):
            for x in (0, w - 1):
                if is_bg(surf.get_at((x, y))):
                    idx = y * w + x
                    if not visited[idx]:
                        visited[idx] = 1
                        surf.set_at((x, y), (0, 0, 0, 0))
                        q.append((x, y))

        while q:
            cx, cy = q.popleft()
            for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                if 0 <= nx < w and 0 <= ny < h:
                    nidx = ny * w + nx
                    if not visited[nidx] and is_bg(surf.get_at((nx, ny))):
                        visited[nidx] = 1
                        surf.set_at((nx, ny), (0, 0, 0, 0))
                        q.append((nx, ny))

    @staticmethod
    def _extract_components(
        rgba: pygame.Surface,
        expected_count: int,
        min_area: int = 400,
        min_w: int = 20,
        min_h: int = 30,
    ) -> list[pygame.Surface]:
        w, h = rgba.get_size()
        if w <= 0 or h <= 0:
            return []

        visited = bytearray(w * h)
        found: list[tuple[int, int, int, int, int, list[tuple[int, int]]]] = []

        fg = bytearray(w * h)
        for y in range(h):
            for x in range(w):
                if rgba.get_at((x, y)).a > 24:
                    fg[y * w + x] = 1

        bridged = bytearray(fg)
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if not fg[y * w + x]:
                    if (fg[y * w + (x - 1)] and fg[y * w + (x + 1)]) or (
                        fg[(y - 1) * w + x] and fg[(y + 1) * w + x]
                    ):
                        bridged[y * w + x] = 1

        for y in range(h):
            for x in range(w):
                idx = y * w + x
                if bridged[idx] and not visited[idx]:
                    q: deque[tuple[int, int]] = deque([(x, y)])
                    visited[idx] = 1
                    pts: list[tuple[int, int]] = []
                    minx = maxx = x
                    miny = maxy = y
                    while q:
                        cx, cy = q.popleft()
                        if fg[cy * w + cx]:
                            pts.append((cx, cy))
                            if cx < minx:
                                minx = cx
                            elif cx > maxx:
                                maxx = cx
                            if cy < miny:
                                miny = cy
                            elif cy > maxy:
                                maxy = cy
                        for dy in (-1, 0, 1):
                            for dx in (-1, 0, 1):
                                if dx == 0 and dy == 0:
                                    continue
                                nx, ny = cx + dx, cy + dy
                                if 0 <= nx < w and 0 <= ny < h:
                                    nidx = ny * w + nx
                                    if bridged[nidx] and not visited[nidx]:
                                        visited[nidx] = 1
                                        q.append((nx, ny))
                    if len(pts) >= min_area and (maxx - minx) >= min_w and (maxy - miny) >= min_h:
                        found.append((minx, miny, maxx + 1, maxy + 1, len(pts), pts))

        found.sort(key=lambda item: item[0])
        if len(found) > expected_count:
            top_n = sorted(found, key=lambda item: item[4], reverse=True)[:expected_count]
            found = sorted(top_n, key=lambda item: item[0])

        out_list: list[pygame.Surface] = []
        for x0, y0, x1, y1, _, pts in found:
            cw, ch = x1 - x0, y1 - y0
            surf = pygame.Surface((cw, ch), pygame.SRCALPHA)
            for px_x, px_y in pts:
                surf.set_at((px_x - x0, px_y - y0), rgba.get_at((px_x, px_y)))
            out_list.append(surf)
        return out_list


class _NeoGeoSpriteBank(_BaseComponentSpriteBank):
    """Loads, component-segments, scales, and alpha-safely recolors a 6-pose sheet."""

    def __init__(self, gender: str = "M") -> None:
        self.gender = gender.upper()
        self.poses: list[pygame.Surface] = []
        self._recolor_cache: dict[
            tuple[int, tuple[int, int, int], tuple[int, int, int], str, float],
            pygame.Surface,
        ] = {}
        self._loaded = False
        self._load_sheet()

    def _find_sheet_path(self) -> str | None:
        if self.gender == "F":
            candidates = [
                "assets/sprites/fighter_f1",
                "assets/sprite/fighter_f1",
                "assets/sprites/f1",
                "assets/sprite/f1",
            ]
            for stem in candidates:
                for ext in (".png", ".jpg", ".jpeg", ".webp"):
                    p = resource_path(stem + ext)
                    if os.path.isfile(p):
                        return p
            return None

        candidates = [
            "assets/sprites/fighter_p1",
            "assets/sprite/fighter_p1",
            "assets/sprites/p1",
            "assets/sprite/p1",
            "assets/sprite/fighter",
        ]
        for stem in candidates:
            for ext in (".png", ".jpg", ".jpeg", ".webp"):
                p = resource_path(stem + ext)
                if os.path.isfile(p):
                    return p
        for folder in ("assets/sprites", "assets/sprite"):
            dpath = resource_path(folder)
            if os.path.isdir(dpath):
                for fn in sorted(os.listdir(dpath)):
                    low = fn.lower()
                    if "referee" in low or "fighter_f" in low:
                        continue
                    if low.endswith((".png", ".jpg", ".jpeg", ".webp")):
                        return os.path.join(dpath, fn)
        return None

    def _load_sheet(self) -> None:
        path = self._find_sheet_path()
        if not path:
            return
        cache_prefix = "fighter_f" if self.gender == "F" else "fighter"
        cached = self._load_cached_poses(path, cache_prefix, 6)
        if cached:
            self.poses = cached
            self._loaded = len(self.poses) >= 2
            return
        try:
            raw = pygame.image.load(path)
        except pygame.error:
            return

        w, h = raw.get_size()
        if w < 60 or h < 40:
            return

        rgba = pygame.Surface((w, h), pygame.SRCALPHA)
        rgba.blit(raw, (0, 0))
        self._flood_remove_white_bg(rgba)

        raw_poses = self._extract_components(rgba, expected_count=6)
        if len(raw_poses) < 2:
            seg_w = w / 6.0
            raw_poses = [
                rgba.subsurface(
                    pygame.Rect(
                        int(i * seg_w),
                        0,
                        max(1, int((i + 1) * seg_w) - int(i * seg_w)),
                        h,
                    )
                ).copy()
                for i in range(6)
            ]

        stance_h = float(max(1, raw_poses[0].get_height()))
        base_scale = 186.0 / stance_h

        for idx, cropped in enumerate(raw_poses):
            bbox = cropped.get_bounding_rect(min_alpha=24)
            inner = (
                cropped.subsurface(bbox).copy()
                if (bbox.width > 4 and bbox.height > 4)
                else cropped
            )
            pad = 6
            padded = pygame.Surface(
                (inner.get_width() + pad * 2, inner.get_height() + pad * 2),
                pygame.SRCALPHA,
            )
            padded.blit(inner, (pad, pad))

            cw, ch = padded.get_size()
            scale = base_scale
            if idx in (POSE_HIGH_KICK, POSE_DIAG_PUNCH):
                scale *= 0.90
            elif idx in (POSE_PUNCH, POSE_SWEEP):
                scale *= 0.95

            new_w = max(24, int(round(cw * scale)))
            new_h = max(32, int(round(ch * scale)))

            fit = min(1.0, 214.0 / float(new_h), 275.0 / float(new_w))
            final_w = max(24, int(round(new_w * fit)))
            final_h = max(32, int(round(new_h * fit)))
            self.poses.append(pygame.transform.smoothscale(padded, (final_w, final_h)))

        self._loaded = len(self.poses) >= 2
        if self._loaded:
            self._save_cached_poses(path, cache_prefix, self.poses)

    def get_pose(
        self,
        pose_idx: int,
        suit_col: tuple[int, int, int],
        shade_col: tuple[int, int, int],
        auburn_hair: bool = False,
        hair_style: str | None = None,
        body_scale: float = 1.0,
    ) -> pygame.Surface | None:
        if not self._loaded:
            return None
        idx = min(pose_idx, len(self.poses) - 1)
        resolved_hair = (hair_style or ("auburn" if auburn_hair else "black")).lower()
        scale_key = round(float(body_scale), 2)
        key = (idx, suit_col, shade_col, resolved_hair, scale_key)
        if key in self._recolor_cache:
            return self._recolor_cache[key]

        hair_palettes: dict[str, tuple[int, int, int]] = {
            "auburn": (146, 68, 30),
            "chestnut": (118, 62, 34),
            "silver": (196, 202, 214),
        }
        hair_rgb = hair_palettes.get(resolved_hair)

        base = self.poses[idx].copy()
        is_default_yellow = (
            suit_col[0] > 215 and suit_col[1] > 175 and suit_col[2] < 60
        )

        if is_default_yellow and hair_rgb is None:
            out = base
        else:
            out = pygame.Surface(base.get_size(), pygame.SRCALPHA)
            w, h = base.get_size()
            for y in range(h):
                for x in range(w):
                    px = base.get_at((x, y))
                    if px.a < 24:
                        out.set_at((x, y), (0, 0, 0, 0))
                        continue

                    r, g, b, a = px.r, px.g, px.b, px.a
                    if not is_default_yellow and r > 155 and g > 115 and b < 95:
                        lum = min(1.25, max(0.45, g / 205.0))
                        if lum < 0.78:
                            nr = min(255, int(shade_col[0] * (lum / 0.75)))
                            ng = min(255, int(shade_col[1] * (lum / 0.75)))
                            nb = min(255, int(shade_col[2] * (lum / 0.75)))
                        else:
                            nr = min(255, int(suit_col[0] * lum))
                            ng = min(255, int(suit_col[1] * lum))
                            nb = min(255, int(suit_col[2] * lum))
                        out.set_at((x, y), (nr, ng, nb, a))
                    elif hair_rgb is not None and r < 68 and g < 64 and b < 72:
                        in_head_band = y < int(h * 0.30)
                        in_beard_band = int(h * 0.14) <= y <= int(h * 0.27)
                        if in_head_band or in_beard_band:
                            bright = max(0.55, (r + g + b) / 90.0)
                            nr = min(255, int(hair_rgb[0] * bright))
                            ng = min(255, int(hair_rgb[1] * bright))
                            nb = min(255, int(hair_rgb[2] * bright))
                            out.set_at((x, y), (nr, ng, nb, a))
                        else:
                            out.set_at((x, y), (r, g, b, a))
                    else:
                        out.set_at((x, y), (r, g, b, a))

        if abs(scale_key - 1.0) >= 0.01:
            sw = max(24, int(round(out.get_width() * scale_key)))
            sh = max(32, int(round(out.get_height() * scale_key)))
            out = pygame.transform.scale(out, (sw, sh))

        self._recolor_cache[key] = out
        return out


class _RefereeSpriteBank(_BaseComponentSpriteBank):
    """Loads and segments the traditional Montenegrin attire referee sprite sheet."""

    def __init__(self) -> None:
        self.poses: list[pygame.Surface] = []
        self._loaded = False
        self._load_sheet()

    def _find_referee_path(self) -> str | None:
        candidates = [
            "assets/sprites/referee",
            "assets/sprite/referee",
            "assets/sprites/sudija",
            "assets/sprite/sudija",
        ]
        for stem in candidates:
            for ext in (".png", ".jpg", ".jpeg", ".webp"):
                p = resource_path(stem + ext)
                if os.path.isfile(p):
                    return p
        return None

    def _load_sheet(self) -> None:
        path = self._find_referee_path()
        if not path:
            return
        cached = self._load_cached_poses(path, "referee", 4)
        if cached:
            self.poses = cached
            self._loaded = len(self.poses) >= 2
            return
        try:
            raw = pygame.image.load(path)
        except pygame.error:
            return

        w, h = raw.get_size()
        if w < 60 or h < 40:
            return

        rgba = pygame.Surface((w, h), pygame.SRCALPHA)
        rgba.blit(raw, (0, 0))
        self._flood_remove_white_bg(rgba)

        raw_poses = self._extract_components(rgba, expected_count=4)
        if len(raw_poses) < 2:
            seg_w = w / 4.0
            raw_poses = [
                rgba.subsurface(
                    pygame.Rect(
                        int(i * seg_w),
                        0,
                        max(1, int((i + 1) * seg_w) - int(i * seg_w)),
                        h,
                    )
                ).copy()
                for i in range(4)
            ]

        idle_h = float(max(1, raw_poses[0].get_height()))
        base_scale = 148.0 / idle_h

        for idx, cropped in enumerate(raw_poses):
            bbox = cropped.get_bounding_rect(min_alpha=24)
            inner = (
                cropped.subsurface(bbox).copy()
                if (bbox.width > 4 and bbox.height > 4)
                else cropped
            )
            pad = 6
            padded = pygame.Surface(
                (inner.get_width() + pad * 2, inner.get_height() + pad * 2),
                pygame.SRCALPHA,
            )
            padded.blit(inner, (pad, pad))

            cw, ch = padded.get_size()
            scale = base_scale * (0.94 if idx == REF_POSE_FULL_POINT else 1.0)
            new_w = max(20, int(round(cw * scale)))
            new_h = max(28, int(round(ch * scale)))

            fit = min(1.0, 174.0 / float(new_h), 210.0 / float(new_w))
            final_w = max(20, int(round(new_w * fit)))
            final_h = max(28, int(round(new_h * fit)))
            self.poses.append(pygame.transform.smoothscale(padded, (final_w, final_h)))

        self._loaded = len(self.poses) >= 2
        if self._loaded:
            self._save_cached_poses(path, "referee", self.poses)

    def get_pose(self, pose_idx: int) -> pygame.Surface | None:
        if not self._loaded or not self.poses:
            return None
        return self.poses[min(pose_idx, len(self.poses) - 1)]


_BANK: _NeoGeoSpriteBank | None = None
_BANK_F: _NeoGeoSpriteBank | None = None
_REF_BANK: _RefereeSpriteBank | None = None


def _get_bank(gender: str = "M") -> _NeoGeoSpriteBank:
    global _BANK, _BANK_F
    if gender.upper() == "F":
        if _BANK_F is None:
            _BANK_F = _NeoGeoSpriteBank(gender="F")
        if _BANK_F._loaded:
            return _BANK_F
    if _BANK is None:
        _BANK = _NeoGeoSpriteBank(gender="M")
    return _BANK


def _get_referee_bank() -> _RefereeSpriteBank:
    global _REF_BANK
    if _REF_BANK is None:
        _REF_BANK = _RefereeSpriteBank()
    return _REF_BANK


def preload_sprites() -> None:
    """Eagerly warm up male/female fighter and referee sprite banks."""
    _get_bank("M")
    _get_bank("F")
    _get_referee_bank()


def _select_pose_index(f: Fighter) -> int:
    if f.state == "BLOCK":
        return POSE_BLOCK
    if f.state == "ATTACK" and f.current_move:
        mv = f.current_move
        if mv == "DIAG_PUNCH":
            return POSE_DIAG_PUNCH
        if mv in ("JAB", "PALM", "LOW_PUNCH"):
            return POSE_PUNCH
        if mv in ("SIDE_KICK", "HIGH_KICK", "BACK_KICK", "JUMP_KICK"):
            return POSE_HIGH_KICK
        if mv == "SWEEP":
            return POSE_SWEEP
    if f.is_crouching:
        return POSE_SWEEP
    return POSE_STANCE


def _select_referee_pose(call_state: str, callout_text: str) -> int:
    st = (call_state or "").upper()
    txt = (callout_text or "").upper()
    if "HALF" in st or "0.5" in txt:
        return REF_POSE_HALF_POINT
    if st in ("FULL_POINT", "WINNER") or "FULL" in st or "WIN" in txt or "IPPON" in txt:
        return REF_POSE_FULL_POINT
    if st in ("BEGIN", "FIGHT", "STOP") or "FIGHT" in txt or "STOP" in txt:
        return REF_POSE_SPREAD
    return REF_POSE_IDLE


def render_referee_hd(
    target: pygame.Surface,
    x: int,
    y: int,
    gaze_dir: int,
    call_state: str,
    callout_text: str,
    elapsed: float,
    font_small: pygame.font.Font,
) -> None:
    ref_bank = _get_referee_bank()
    pose_idx = _select_referee_pose(call_state, callout_text)
    pose_surf = ref_bank.get_pose(pose_idx)

    if pose_surf is not None:
        sh_surf = pygame.Surface((64, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(sh_surf, (10, 10, 16, 145), (0, 0, 64, 12))
        target.blit(sh_surf, (x - 32, y - 5))

        bob = int(math.sin(elapsed * 4.5) * 1.5)
        flipped = pygame.transform.flip(pose_surf, gaze_dir < 0, False)
        rect = flipped.get_rect(midbottom=(x, y + bob))
        target.blit(flipped, rect.topleft)

        if callout_text:
            outline = PALETTE["outline"]
            lbl = font_small.render(callout_text, True, (20, 18, 26))
            bw = lbl.get_width() + 20
            bh = 28
            bx = x - bw // 2
            by = rect.top - 34
            pygame.draw.rect(target, (255, 248, 224), (bx, by, bw, bh), border_radius=6)
            pygame.draw.rect(target, outline, (bx, by, bw, bh), 2, border_radius=6)
            target.blit(lbl, (bx + 10, by + 4))
        return

    outline = PALETTE["outline"]
    vest = PALETTE["ref_vest"]
    gold = PALETTE["ref_gold"]
    shirt = PALETTE["ref_shirt"]
    trousers = PALETTE["ref_trousers"]
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]

    bob = int(math.sin(elapsed * 4.5) * 1.5)
    hip_y = y - 66 + bob
    sh_y = y - 116 + bob
    head_y = y - 134 + bob

    sh_surf = pygame.Surface((64, 12), pygame.SRCALPHA)
    pygame.draw.ellipse(sh_surf, (10, 10, 16, 145), (0, 0, 64, 12))
    target.blit(sh_surf, (x - 32, y - 5))

    for sx, ex in ((-8, -12), (8, 12)):
        pts = [(sx - 8, hip_y), (sx + 8, hip_y), (ex + 6, y - 4), (ex - 6, y - 4)]
        pygame.draw.polygon(target, outline, [(x + px - 2, py) for px, py in pts])
        pygame.draw.polygon(target, outline, [(x + px + 2, py) for px, py in pts])
        pygame.draw.polygon(target, trousers, [(x + px, py) for px, py in pts])
        pygame.draw.rect(target, (26, 28, 36), (x + ex - 7, y - 7, 15, 5))

    torso = [(x - 17, sh_y), (x + 17, sh_y), (x + 14, hip_y + 4), (x - 14, hip_y + 4)]
    pygame.draw.polygon(target, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(target, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(target, vest, torso)
    pygame.draw.polygon(target, shirt, [(x - 6, sh_y), (x + 6, sh_y), (x, sh_y + 24)])
    pygame.draw.line(target, gold, (x - 7, sh_y + 1), (x - 2, hip_y - 4), 2)
    pygame.draw.line(target, gold, (x + 7, sh_y + 1), (x + 2, hip_y - 4), 2)
    pygame.draw.rect(target, gold, (x - 14, hip_y - 4, 28, 7))

    hx = x + gaze_dir * 2
    pygame.draw.circle(target, outline, (hx, head_y), 12)
    pygame.draw.circle(target, skin_sh, (hx, head_y), 10)
    pygame.draw.circle(target, skin, (hx + gaze_dir, head_y - 1), 9)
    pygame.draw.line(target, (48, 36, 32), (hx - 5, head_y + 3), (hx + 5, head_y + 3), 2)
    pygame.draw.rect(target, outline, (hx + gaze_dir * 4 - 2, head_y - 3, 3, 2))
    pygame.draw.rect(target, (20, 20, 24), (hx - 11, head_y - 14, 22, 5))
    pygame.draw.rect(target, vest, (hx - 10, head_y - 18, 20, 5))
    pygame.draw.line(target, gold, (hx - 10, head_y - 14), (hx + 10, head_y - 14), 1)

    left_hand = (x - 18, hip_y - 6)
    right_hand = (x + 18, hip_y - 6)
    if call_state == "HALF_POINT":
        if gaze_dir >= 0:
            right_hand = (x + 36, sh_y - 14)
        else:
            left_hand = (x - 36, sh_y - 14)
    elif call_state in ("FULL_POINT", "WINNER"):
        if gaze_dir >= 0:
            right_hand = (x + 20, sh_y - 42)
        else:
            left_hand = (x - 20, sh_y - 42)

    pygame.draw.line(target, outline, (x - 14, sh_y + 4), left_hand, 11)
    pygame.draw.line(target, shirt, (x - 14, sh_y + 4), left_hand, 7)
    pygame.draw.line(target, outline, (x + 14, sh_y + 4), right_hand, 11)
    pygame.draw.line(target, shirt, (x + 14, sh_y + 4), right_hand, 7)

    if callout_text:
        lbl = font_small.render(callout_text, True, (20, 18, 26))
        bw = lbl.get_width() + 20
        bh = 28
        bx = x - bw // 2
        by = head_y - 54
        pygame.draw.rect(target, (255, 248, 224), (bx, by, bw, bh), border_radius=6)
        pygame.draw.rect(target, outline, (bx, by, bw, bh), 2, border_radius=6)
        target.blit(lbl, (bx + 10, by + 4))


def render_fighter_hd(
    target: pygame.Surface, f: Fighter, is_reflection: bool = False
) -> None:
    bank = _get_bank(getattr(f, "gender", "M"))
    pose_idx = _select_pose_index(f)
    hair_style = getattr(f, "hair_style", None)
    if not hair_style:
        hair_style = "auburn" if (f.is_ai or "P2" in f.name.upper()) else "black"
    body_scale = float(getattr(f, "body_scale", 1.0))
    pose_surf = bank.get_pose(
        pose_idx,
        f.suit_color,
        f.shade_color,
        hair_style=hair_style,
        body_scale=body_scale,
    )

    if pose_surf is not None:
        strike_reverse = bool(
            f.state == "ATTACK" and f.current_move and f.current_move == "BACK_KICK"
        )
        effective_facing = -f.facing if strike_reverse else f.facing
        flipped = pygame.transform.flip(pose_surf, effective_facing == -1, False)

        if f.state == "KNOCKDOWN":
            flipped = pygame.transform.rotate(flipped, 82.0 * f.facing)
        elif f.state == "FLIP" and abs(f.flip_angle) > 1.0:
            flipped = pygame.transform.rotate(flipped, f.flip_angle)

        x = int(f.x)
        y = int(f.y)
        y_off = POSE_Y_OFFSET.get(pose_idx, 2)
        if is_reflection:
            refl = pygame.transform.flip(flipped, False, True)
            refl.set_alpha(46)
            rect = refl.get_rect(midtop=(x, FLOOR_Y + y_off))
            target.blit(refl, rect.topleft)
            return

        if f.state == "FLIP" and abs(f.flip_angle) > 1.0:
            rect = flipped.get_rect(center=(x, y - 92))
        else:
            rect = flipped.get_rect(midbottom=(x, y + y_off))

        if rect.top < 80:
            rect.top = 80
        if rect.left < 16:
            rect.left = 16
        elif rect.right > BASE_WIDTH - 16:
            rect.right = BASE_WIDTH - 16

        target.blit(flipped, rect.topleft)
        return

    _render_fallback_fighter(target, f, is_reflection)


def _render_fallback_fighter(
    target: pygame.Surface, f: Fighter, is_reflection: bool
) -> None:
    box_w, box_h = 280, 230
    canvas = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
    cx = box_w // 2
    foot_y = box_h - 14
    d = f.facing
    suit = f.suit_color
    shade = f.shade_color
    belt = f.belt_color
    skin = PALETTE["skin"]
    hair = PALETTE["hair"]
    outline = PALETTE["outline"]

    crouch = 46 if f.is_crouching else 0
    hip = (cx, foot_y - 82 + crouch)
    shoulder = (cx + d * 4, foot_y - 140 + crouch)
    head = (cx + d * 6, foot_y - 162 + crouch)

    for leg_dx in (-14, 14):
        pts = [
            (hip[0] + leg_dx - 10, hip[1]),
            (hip[0] + leg_dx + 10, hip[1]),
            (cx + leg_dx + 8, foot_y - 6),
            (cx + leg_dx - 8, foot_y - 6),
        ]
        pygame.draw.polygon(canvas, outline, [(px - 2, py) for px, py in pts])
        pygame.draw.polygon(canvas, outline, [(px + 2, py) for px, py in pts])
        pygame.draw.polygon(canvas, suit, pts)
        pygame.draw.rect(canvas, (30, 32, 42), (int(cx + leg_dx - 8), foot_y - 8, 18, 8))

    torso = [
        (shoulder[0] - d * 18, shoulder[1]),
        (shoulder[0] + d * 20, shoulder[1]),
        (hip[0] + d * 15, hip[1] + 6),
        (hip[0] - d * 15, hip[1] + 6),
    ]
    pygame.draw.polygon(canvas, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(canvas, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(canvas, suit, torso)
    pygame.draw.polygon(
        canvas,
        shade,
        [
            (shoulder[0] - d * 17, shoulder[1]),
            (shoulder[0] - d * 3, shoulder[1]),
            (hip[0] - d * 3, hip[1] + 4),
            (hip[0] - d * 14, hip[1] + 4),
        ],
    )
    pygame.draw.rect(canvas, belt, (int(hip[0] - 16), int(hip[1] - 4), 32, 8))

    hx, hy = int(head[0]), int(head[1])
    pygame.draw.circle(canvas, outline, (hx, hy), 13)
    pygame.draw.circle(canvas, skin, (hx, hy), 11)
    pygame.draw.arc(canvas, hair, (hx - 11, hy - 12, 22, 18), 0, math.pi, 6)

    hand_x = shoulder[0] + d * (86 if f.state == "ATTACK" else 34)
    hand_y = shoulder[1] + (-28 if f.current_move == "DIAG_PUNCH" else 14)
    pygame.draw.line(canvas, outline, shoulder, (hand_x, hand_y), 14)
    pygame.draw.line(canvas, suit, shoulder, (hand_x, hand_y), 10)
    pygame.draw.circle(canvas, skin, (int(hand_x), int(hand_y)), 7)

    x, y = int(f.x), int(f.y)
    if is_reflection:
        refl = pygame.transform.flip(canvas, False, True)
        refl.set_alpha(42)
        target.blit(refl, refl.get_rect(midtop=(x, FLOOR_Y - 10)).topleft)
    else:
        target.blit(canvas, canvas.get_rect(midbottom=(x, y + 14)).topleft)


def bake_bundled_sprite_cache() -> None:
    """Export pre-sliced poses into assets/sprite_cache/ so packaged builds load instantly."""
    out_dir = resource_path(os.path.join("assets", "sprite_cache"))
    os.makedirs(out_dir, exist_ok=True)
    for gender, prefix in (("M", "fighter"), ("F", "fighter_f")):
        bank = _get_bank(gender)
        if bank._loaded:
            for i, surf in enumerate(bank.poses):
                pygame.image.save(surf, os.path.join(out_dir, f"{prefix}_{i}.png"))
    ref_bank = _get_referee_bank()
    if ref_bank._loaded:
        for i, surf in enumerate(ref_bank.poses):
            pygame.image.save(surf, os.path.join(out_dir, f"referee_{i}.png"))
