#!/usr/bin/env python3
"""Render 14 crisp 16/32-bit High-Bit JRPG 2D pixel-art APNGs into assets/rpg/.

All assets use fresh paths under assets/rpg/ to guarantee zero stale GitHub Camo cache.
Produces dual-theme lossless animated PNGs (4x nearest-neighbor upscale, zero blur):
  1. hero-{dark,light}.png                 (1200x392, 24f) Observatory + Scholar + Cute Pixel Cat
  2. dialog-{dark,light}.png               (1200x192, 81f) SUTAN · GUILD ARCHITECT 3-slide RPG Dialog
  3. architecture-{dark,light}.png         (1200x416, 24f) Animated Mana Conduits: Grimoire -> Astrolabe -> Lantern
  4. project-maus-kitchen-{dark,light}.png (1200x284, 24f) Animated Pixel Tavern-Kitchen & Hearth
  5. project-skill-path-{dark,light}.png   (684x296,  24f) Animated Ascending Pixel Skill Crystal Spire
  6. project-solar-ar-{dark,light}.png     (500x296,  24f) Animated Orbiting Pixel Celestial Orrery
  7. footer-{dark,light}.png               (1200x240, 24f) Animated Castle Parapet, Fireflies & Stargazing Cat
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "rpg"
SCALE = 4

# ---------------------------------------------------------------------------
# Crisp proportional 5x7 & 3x5 pixel bitmap fonts
# ---------------------------------------------------------------------------
FONT_5X7: dict[str, list[str]] = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#..##", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#...#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "a": [".....", ".....", ".###.", "....#", ".####", "#...#", ".####"],
    "b": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    "c": [".....", ".....", ".####", "#....", "#....", "#....", ".####"],
    "d": ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"],
    "e": [".....", ".....", ".###.", "#...#", "#####", "#....", ".####"],
    "f": ["..##.", ".#...", "####.", ".#...", ".#...", ".#...", ".#..."],
    "g": [".....", ".....", ".####", "#...#", ".####", "....#", ".###."],
    "h": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "i": [".#.", "...", "##.", ".#.", ".#.", ".#.", "###"],
    "j": ["..#.", "....", "..#.", "..#.", "..#.", "#.#.", ".#.."],
    "k": ["#...", "#...", "#..#", "#.#.", "##..", "#.#.", "#..#"],
    "l": ["##.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "m": [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#...#", "#...#"],
    "n": [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    "p": [".....", ".....", "####.", "#...#", "####.", "#....", "#...."],
    "q": [".....", ".....", ".####", "#...#", ".####", "....#", "....#"],
    "r": [".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."],
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
    "t": [".#..", ".#..", "####", ".#..", ".#..", ".#..", "..##"],
    "u": [".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####"],
    "v": [".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."],
    "x": [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    "y": [".....", ".....", "#...#", "#...#", ".####", "....#", ".###."],
    "z": [".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"],
    "0": [".###.", "#..##", "#.#.#", "#.#.#", "##..#", "#...#", ".###."],
    "1": [".#.", "##.", ".#.", ".#.", ".#.", ".#.", "###"],
    "2": [".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#...#", "#...#", "#...#", "#####", "....#", "....#", "....#"],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "####.", "#...#", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
    ".": ["..", "..", "..", "..", "..", "##", "##"],
    ",": ["..", "..", "..", "..", "..", ".#", "#."],
    ":": ["..", "##", "##", "..", "##", "##", ".."],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    "-": ["...", "...", "...", "###", "...", "...", "..."],
    "&": [".##..", "#..#.", ".##..", "#.#.#", "#..#.", "#..#.", ".##.#"],
    "/": ["...#", "..#.", "..#.", ".#..", ".#..", "#...", "#..."],
    "·": ["..", "..", "..", "##", "..", "..", ".."],
}

FONT_3X5: dict[str, list[str]] = {
    "A": [".#.", "#.#", "###", "#.#", "#.#"],
    "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": [".##", "#..", "#..", "#..", ".##"],
    "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"],
    "F": ["###", "#..", "##.", "#..", "#.."],
    "G": [".##", "#..", "#.#", "#.#", ".##"],
    "H": ["#.#", "#.#", "###", "#.#", "#.#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "J": ["..#", "..#", "..#", "#.#", ".#."],
    "K": ["#.#", "#.#", "##.", "#.#", "#.#"],
    "L": ["#..", "#..", "#..", "#..", "###"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"],
    "N": ["###", "#.#", "#.#", "#.#", "#.#"],
    "O": [".#.", "#.#", "#.#", "#.#", ".#."],
    "P": ["##.", "#.#", "##.", "#..", "#.."],
    "Q": [".##.", "#..#", "#..#", "#.##", ".##."],
    "R": ["##.", "#.#", "##.", "#.#", "#.#"],
    "S": [".##", "#..", ".#.", "..#", "##."],
    "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"],
    "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#...#", "#...#", "#.#.#", "##.##", "#...#"],
    "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    "Y": ["#.#", "#.#", ".#.", ".#.", ".#."],
    "Z": ["###", "..#", ".#.", "#..", "###"],
    "0": ["###", "#.#", "#.#", "#.#", "###"],
    "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["###", "..#", "###", "#..", "###"],
    "3": ["###", "..#", ".##", "..#", "###"],
    "4": ["#.#", "#.#", "###", "..#", "..#"],
    "5": ["###", "#..", "###", "..#", "###"],
    "6": ["###", "#..", "###", "#.#", "###"],
    "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"],
    "9": ["###", "#.#", "###", "..#", "###"],
    " ": ["..", "..", "..", "..", ".."],
    ".": [".", ".", ".", ".", "#"],
    "-": ["...", "...", "###", "...", "..."],
    "&": [".#.", "#.#", ".#.", "#.#", ".##"],
    "·": [".", ".", "#", ".", "."],
    "'": ["#", ".", ".", ".", "."],
}


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def blend(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def put(px, w: int, h: int, x: int, y: int, c: tuple[int, int, int]) -> None:
    if 0 <= x < w and 0 <= y < h:
        px[x, y] = c


def rect(px, w: int, h: int, x0: int, y0: int, rw: int, rh: int, c: tuple[int, int, int]) -> None:
    for yy in range(max(0, y0), min(h, y0 + rh)):
        for xx in range(max(0, x0), min(w, x0 + rw)):
            px[xx, yy] = c


def draw_sprite(px, w: int, h: int, x0: int, y0: int, rows: list[str], pal: dict[str, tuple[int, int, int]]) -> None:
    for ry, row in enumerate(rows):
        for rx, ch in enumerate(row):
            if ch in pal:
                put(px, w, h, x0 + rx, y0 + ry, pal[ch])


def measure_5x7(text: str, scale: int = 1) -> int:
    w = 0
    for ch in text:
        g = FONT_5X7.get(ch, FONT_5X7[" "])
        w += (len(g[0]) + 1) * scale
    return max(0, w - scale)


def draw_5x7(
    px, w: int, h: int, x: int, y: int, text: str,
    color: tuple[int, int, int], shadow: tuple[int, int, int] | None = None,
    scale: int = 1, bevel: tuple[int, int, int] | None = None,
) -> int:
    cx = x
    for ch in text:
        g = FONT_5X7.get(ch, FONT_5X7[" "])
        gw = len(g[0])
        for ry, row in enumerate(g):
            for rx, cell in enumerate(row):
                if cell != "#":
                    continue
                for sy in range(scale):
                    for sx in range(scale):
                        tx, ty = cx + rx * scale + sx, y + ry * scale + sy
                        if shadow is not None and 0 <= tx + scale < w and 0 <= ty + scale < h:
                            px[tx + scale, ty + scale] = shadow
                        if 0 <= tx < w and 0 <= ty < h:
                            px[tx, ty] = bevel if (bevel is not None and ry == 0 and sy == 0) else color
        cx += (gw + 1) * scale
    return cx - x


def measure_3x5(text: str) -> int:
    w = 0
    for ch in text.upper():
        g = FONT_3X5.get(ch, FONT_3X5[" "])
        w += len(g[0]) + 1
    return max(0, w - 1)


def draw_3x5(
    px, w: int, h: int, x: int, y: int, text: str,
    color: tuple[int, int, int], shadow: tuple[int, int, int] | None = None,
) -> int:
    cx = x
    for ch in text.upper():
        g = FONT_3X5.get(ch, FONT_3X5[" "])
        gw = len(g[0])
        for ry, row in enumerate(g):
            for rx, cell in enumerate(row):
                if cell != "#":
                    continue
                tx, ty = cx + rx, y + ry
                if shadow is not None and 0 <= tx + 1 < w and 0 <= ty + 1 < h:
                    px[tx + 1, ty + 1] = shadow
                if 0 <= tx < w and 0 <= ty < h:
                    px[tx, ty] = color
        cx += gw + 1
    return cx - x


def draw_jrpg_frame(px, w: int, h: int, p: dict[str, tuple[int, int, int]], outer_bg: tuple[int, int, int]) -> None:
    """Signature 16/32-bit double-bezel stone/walnut & brass pixel frame (matches SUTAN · GUILD ARCHITECT)."""
    rect(px, w, h, 0, 0, w, h, outer_bg)
    rect(px, w, h, 2, 1, w - 4, h - 2, p["bg"])
    rect(px, w, h, 1, 2, w - 2, h - 4, p["bg"])

    for x in range(3, w - 3):
        put(px, w, h, x, 0, p["frame_out"])
        put(px, w, h, x, h - 1, p["frame_out"])
        put(px, w, h, x, 1, p["frame_hi"])
        put(px, w, h, x, h - 2, p["frame_lo"])
    for y in range(3, h - 3):
        put(px, w, h, 0, y, p["frame_out"])
        put(px, w, h, w - 1, y, p["frame_out"])
        put(px, w, h, 1, y, p["frame_hi"])
        put(px, w, h, w - 2, y, p["frame_lo"])
    for cx, cy in ((2, 1), (1, 2), (w - 3, 1), (w - 2, 2), (2, h - 2), (1, h - 3), (w - 3, h - 2), (w - 2, h - 3)):
        put(px, w, h, cx, cy, p["frame_out"])

    for x in range(4, w - 4):
        put(px, w, h, x, 2, p["frame_in"])
        put(px, w, h, x, h - 3, p["frame_in"])
        put(px, w, h, x, 3, p["inner_hi"])
        put(px, w, h, x, h - 4, p["inner_lo"])
    for y in range(4, h - 4):
        put(px, w, h, 2, y, p["frame_in"])
        put(px, w, h, w - 3, y, p["frame_in"])
        put(px, w, h, 3, y, p["inner_hi"])
        put(px, w, h, w - 4, y, p["inner_lo"])

    for cx, cy, dx, dy in ((2, 2, 1, 1), (w - 3, 2, -1, 1), (2, h - 3, 1, -1), (w - 3, h - 3, -1, -1)):
        put(px, w, h, cx, cy, p["brass_hi"])
        put(px, w, h, cx + dx, cy, p["brass"])
        put(px, w, h, cx, cy + dy, p["brass"])
        put(px, w, h, cx + 2 * dx, cy, p["brass_lo"])
        put(px, w, h, cx, cy + 2 * dy, p["brass_lo"])
        put(px, w, h, cx + dx, cy + dy, p["brass_hi"])
        put(px, w, h, cx + 2 * dx, cy + dy, p["brass"])
        put(px, w, h, cx + dx, cy + 2 * dy, p["brass"])


def apply_bayer_glow(
    px, w: int, h: int, cx: float, cy: float, radius: float,
    glow_col: tuple[int, int, int], strength: float, clip_box: tuple[int, int, int, int],
) -> None:
    x0, y0, x1, y1 = clip_box
    bayer = ((0.0, 0.5), (0.75, 0.25))
    r2 = radius * radius
    for yy in range(max(y0, int(cy - radius)), min(y1, int(cy + radius) + 1)):
        for xx in range(max(x0, int(cx - radius)), min(x1, int(cx + radius) + 1)):
            d2 = (xx - cx) ** 2 + (yy - cy) ** 2
            if d2 >= r2:
                continue
            falloff = (1.0 - math.sqrt(d2) / radius) ** 1.45
            amt = falloff * strength
            step = amt * 4.0
            q = (int(step) + (1 if (step - int(step)) > bayer[yy & 1][xx & 1] else 0)) / 4.0
            if q > 0.01:
                px[xx, yy] = blend(px[xx, yy], glow_col, min(0.72, q))


def palettes(mode: str) -> dict[str, tuple[int, int, int]]:
    if mode == "dark":
        return {
            "canvas": hex_rgb("#0d1117"),
            "bg": hex_rgb("#141824"),
            "bg_deep": hex_rgb("#0f121b"),
            "bg_panel": hex_rgb("#181d2c"),
            "frame_out": hex_rgb("#080a10"),
            "frame_hi": hex_rgb("#485370"),
            "frame_lo": hex_rgb("#262d40"),
            "frame_in": hex_rgb("#0c0f17"),
            "inner_hi": hex_rgb("#242b3e"),
            "inner_lo": hex_rgb("#10141f"),
            "brass_hi": hex_rgb("#fae09b"),
            "brass": hex_rgb("#d9a245"),
            "brass_lo": hex_rgb("#875c1d"),
            "text": hex_rgb("#f5eedc"),
            "text_sub": hex_rgb("#c4bba7"),
            "text_mut": hex_rgb("#9a9384"),
            "text_sh": hex_rgb("#0a0c14"),
            "gold": hex_rgb("#f0b954"),
            "gold_hi": hex_rgb("#fff0ba"),
            "ember": hex_rgb("#e57a52"),
            "crimson": hex_rgb("#c9533e"),
            "emerald": hex_rgb("#68c992"),
            "emerald_bg": hex_rgb("#162c24"),
            "tag_bg": hex_rgb("#1b2133"),
            "tag_bd": hex_rgb("#39435e"),
            "wall_0": hex_rgb("#111521"),
            "wall_1": hex_rgb("#171c2b"),
            "wall_2": hex_rgb("#20273b"),
            "sky_top": hex_rgb("#0a0e1d"),
            "sky_mid": hex_rgb("#141d38"),
            "sky_bot": hex_rgb("#222d52"),
            "hill_1": hex_rgb("#0b0f1a"),
            "hill_2": hex_rgb("#131a2e"),
            "moon": hex_rgb("#f7e8b5"),
            "star": hex_rgb("#f5eedc"),
            "wood_0": hex_rgb("#241512"),
            "wood_1": hex_rgb("#3e251b"),
            "wood_2": hex_rgb("#5e3824"),
            "wood_3": hex_rgb("#855233"),
            "wood_4": hex_rgb("#ad7045"),
            "cloak_0": hex_rgb("#111929"),
            "cloak_1": hex_rgb("#1d2c47"),
            "cloak_2": hex_rgb("#2c4369"),
            "cloak_3": hex_rgb("#456594"),
            "scarf": hex_rgb("#c95a38"),
            "scarf_hi": hex_rgb("#e8805a"),
            "skin_0": hex_rgb("#7a4a38"),
            "skin_1": hex_rgb("#b57a5c"),
            "skin_2": hex_rgb("#dfa986"),
            "skin_3": hex_rgb("#f5cbb0"),
            "hair_0": hex_rgb("#0d0f18"),
            "hair_1": hex_rgb("#1c2030"),
            "hair_2": hex_rgb("#31384f"),
            "cat_0": hex_rgb("#542818"),
            "cat_1": hex_rgb("#a85428"),
            "cat_2": hex_rgb("#de813b"),
            "cat_3": hex_rgb("#f5b162"),
            "cat_cr": hex_rgb("#faebd0"),
            "cat_nose": hex_rgb("#eb8c8c"),
            "cat_eye": hex_rgb("#68c992"),
            "page": hex_rgb("#eee3c8"),
            "glow_rune": hex_rgb("#6be0cf"),
            "lantern_glow": hex_rgb("#f5b547"),
            "steel_0": hex_rgb("#1f2638"),
            "steel_1": hex_rgb("#3b4763"),
            "steel_2": hex_rgb("#68789c"),
            "steel_3": hex_rgb("#a9b7d4"),
        }
    return {
        "canvas": hex_rgb("#ffffff"),
        "bg": hex_rgb("#f6efe0"),
        "bg_deep": hex_rgb("#ebe1cc"),
        "bg_panel": hex_rgb("#faf4e8"),
        "frame_out": hex_rgb("#4a331d"),
        "frame_hi": hex_rgb("#a88358"),
        "frame_lo": hex_rgb("#694a2b"),
        "frame_in": hex_rgb("#3d2916"),
        "inner_hi": hex_rgb("#fffbf2"),
        "inner_lo": hex_rgb("#dfd2b8"),
        "brass_hi": hex_rgb("#f5d482"),
        "brass": hex_rgb("#c2892b"),
        "brass_lo": hex_rgb("#784e14"),
        "text": hex_rgb("#1b1611"),
        "text_sub": hex_rgb("#473c30"),
        "text_mut": hex_rgb("#615344"),
        "text_sh": hex_rgb("#dfd2b8"),
        "gold": hex_rgb("#8c5611"),
        "gold_hi": hex_rgb("#c78524"),
        "ember": hex_rgb("#ad3f18"),
        "crimson": hex_rgb("#b53f2a"),
        "emerald": hex_rgb("#1c6940"),
        "emerald_bg": hex_rgb("#dfede3"),
        "tag_bg": hex_rgb("#ede3cf"),
        "tag_bd": hex_rgb("#bfa986"),
        "wall_0": hex_rgb("#d1c2a5"),
        "wall_1": hex_rgb("#ded1b6"),
        "wall_2": hex_rgb("#ebe0c8"),
        "sky_top": hex_rgb("#6999c7"),
        "sky_mid": hex_rgb("#9ec3de"),
        "sky_bot": hex_rgb("#f2dfb8"),
        "hill_1": hex_rgb("#bfa984"),
        "hill_2": hex_rgb("#d4c3a1"),
        "moon": hex_rgb("#fff5cf"),
        "star": hex_rgb("#ffffff"),
        "wood_0": hex_rgb("#382216"),
        "wood_1": hex_rgb("#543421"),
        "wood_2": hex_rgb("#784d30"),
        "wood_3": hex_rgb("#9e6b43"),
        "wood_4": hex_rgb("#c48e5e"),
        "cloak_0": hex_rgb("#172338"),
        "cloak_1": hex_rgb("#263b5c"),
        "cloak_2": hex_rgb("#385580"),
        "cloak_3": hex_rgb("#5578a8"),
        "scarf": hex_rgb("#b84723"),
        "scarf_hi": hex_rgb("#db6840"),
        "skin_0": hex_rgb("#804f3c"),
        "skin_1": hex_rgb("#ba7e60"),
        "skin_2": hex_rgb("#e3ad8a"),
        "skin_3": hex_rgb("#f7cfb5"),
        "hair_0": hex_rgb("#17151c"),
        "hair_1": hex_rgb("#292633"),
        "hair_2": hex_rgb("#423e52"),
        "cat_0": hex_rgb("#542818"),
        "cat_1": hex_rgb("#a85428"),
        "cat_2": hex_rgb("#de813b"),
        "cat_3": hex_rgb("#f5b162"),
        "cat_cr": hex_rgb("#fff3db"),
        "cat_nose": hex_rgb("#e07a7a"),
        "cat_eye": hex_rgb("#1c6940"),
        "page": hex_rgb("#fffaf0"),
        "glow_rune": hex_rgb("#22857a"),
        "lantern_glow": hex_rgb("#f5c25b"),
        "steel_0": hex_rgb("#3d4659"),
        "steel_1": hex_rgb("#5e6a82"),
        "steel_2": hex_rgb("#8694b0"),
        "steel_3": hex_rgb("#c4cedf"),
    }


def load_font(names: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for d in (Path("C:/Windows/Fonts"), Path("/usr/share/fonts")):
        for n in names:
            fp = d / n
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=size)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# 1. HERO OBSERVATORY DIORAMA WITH SCHOLAR & CUTE PIXEL CAT FAMILIAR
# ---------------------------------------------------------------------------
def draw_pixel_cat_desk(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    tail_phase = (frame // 4) % 4
    ear_twitch = frame in (6, 7, 19)
    happy_blink = frame in (13, 14, 15, 16)
    bob = 1 if (frame % 12) >= 8 else 0

    rect(px, w, h, x0 + 1, y0 + 12, 14, 3, p["scarf"])
    rect(px, w, h, x0 + 2, y0 + 11, 12, 1, p["scarf_hi"])
    put(px, w, h, x0 + 1, y0 + 13, p["gold"])
    put(px, w, h, x0 + 14, y0 + 13, p["gold"])

    pal = {
        "0": p["cat_0"], "1": p["cat_1"], "2": p["cat_2"], "3": p["cat_3"],
        "c": p["cat_cr"], "n": p["cat_nose"], "e": p["cat_eye"], "w": p["page"],
        "g": p["gold"], "h": p["gold_hi"],
    }
    ear_l = ".02." if not ear_twitch else "..02"
    eyes_row = "...02we2n2ew20.." if not happy_blink else "...02002n20020.."
    sprite = [
        f"...{ear_l}....020...",
        "...02300000230..",
        "...02232123220..",
        "...02322222320..",
        eyes_row,
        "...022ccccc220..",
        "....012ghg210...",
        "...023ccccc320..",
        "..0223ccccc3220.",
        "..0212ccccc2120.",
        "...01cc000cc10..",
        "...00000000000..",
    ]
    draw_sprite(px, w, h, x0, y0 + bob, sprite, pal)
    tail_coords = {
        0: [(14, 9), (15, 8), (16, 7), (16, 6), (15, 5)],
        1: [(14, 9), (15, 9), (16, 8), (17, 7), (17, 6)],
        2: [(14, 9), (15, 8), (16, 8), (17, 7), (16, 6)],
        3: [(14, 9), (15, 8), (15, 7), (16, 6), (15, 5)],
    }[tail_phase]
    for idx, (tx, ty) in enumerate(tail_coords):
        col = p["cat_cr"] if idx == len(tail_coords) - 1 else (p["cat_3"] if idx % 2 else p["cat_2"])
        put(px, w, h, x0 + tx, y0 + ty + bob, p["cat_0"])
        put(px, w, h, x0 + tx, y0 + ty - 1 + bob, col)

    if frame in (13, 14, 15, 16, 17, 18):
        sy = y0 - 2 - (frame - 13) // 2
        sx = x0 + 9
        put(px, w, h, sx, sy, p["gold_hi"])
        if frame in (14, 15, 16):
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                put(px, w, h, sx + dx, sy + dy, p["gold"])


def draw_scholar_desk(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    blink = frame in (10, 11, 22)
    hand_tap = (frame % 6) < 3
    breath = 1 if (frame % 16) >= 10 else 0
    pal = {
        "h": p["hair_0"], "H": p["hair_1"], "i": p["hair_2"],
        "s": p["skin_1"], "S": p["skin_2"], "k": p["skin_3"],
        "c": p["cloak_0"], "C": p["cloak_1"], "b": p["cloak_2"], "B": p["cloak_3"],
        "r": p["scarf"], "R": p["scarf_hi"], "g": p["gold"], "G": p["gold_hi"], "e": p["hair_0"],
    }
    eye_line = "...hHSSSeSeS...." if not blink else "...hHSSSsSsS...."
    rows = [
        "....hhHHHh......",
        "...hHHiHHHh.....",
        "..hHHiHHHHHh....",
        "..hHHhSskSSh....",
        eye_line,
        "...hHSSSSSSh....",
        "....hHsSSSh.....",
        "...crrRRRRrc....",
        "..cCbrrRRrbCc...",
        ".cCbbCgGGgbbCc..",
        ".cCbbbCggCbbBCc.",
        ".cCbbbCbbCbbBCc.",
        ".cCbbbCbbCbbbCc.",
        "..cCCbCCCCbCCc..",
    ]
    draw_sprite(px, w, h, x0, y0 + breath, rows, pal)
    hx = x0 + 13 + (1 if hand_tap else 0)
    hy = y0 + 13 + breath
    rect(px, w, h, hx, hy, 3, 2, p["skin_2"])
    put(px, w, h, hx + 2, hy, p["gold_hi"] if hand_tap else p["skin_3"])


def render_hero(mode: str) -> None:
    w, h = 300, 98
    p = palettes(mode)
    frames: list[Image.Image] = []
    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])
        rect(px, w, h, 152, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 153, 6, 1, h - 12, p["inner_hi"])

        dx0, dy0, dx1, dy1 = 154, 6, 294, 92
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        for row_i, by in enumerate(range(dy0, 66, 6)):
            offset = 6 if (row_i % 2) else 0
            for bx in range(dx0 - offset, dx1, 14):
                xs, xe = max(dx0, bx), min(dx1, bx + 13)
                if xe > xs:
                    rect(px, w, h, xs, by, xe - xs, 5, p["wall_1"])
                    if (row_i + bx // 14) % 3 == 0:
                        rect(px, w, h, xs + 1, by + 1, max(1, xe - xs - 2), 3, p["wall_2"])

        wx0, wy0, wx1, wy1 = 178, 12, 226, 56
        rect(px, w, h, wx0 - 2, wy0 + 4, (wx1 - wx0) + 4, (wy1 - wy0) - 2, p["frame_in"])
        rect(px, w, h, wx0 - 1, wy0 + 4, (wx1 - wx0) + 2, (wy1 - wy0) - 3, p["frame_hi"])
        for yy in range(wy0, wy1):
            inset = int((((wy0 + 10) - yy) ** 2) / 7.5) if yy < wy0 + 10 else 0
            rt = (yy - wy0) / max(1, wy1 - wy0 - 1)
            sky_col = blend(p["sky_top"], p["sky_mid"], min(1.0, rt * 1.6)) if rt < 0.6 else blend(p["sky_mid"], p["sky_bot"], (rt - 0.6) / 0.4)
            for xx in range(wx0 + inset, wx1 - inset):
                put(px, w, h, xx, yy, sky_col)
            if yy < wy0 + 10:
                put(px, w, h, wx0 + inset - 1, yy, p["frame_hi"])
                put(px, w, h, wx1 - inset, yy, p["frame_hi"])

        if mode == "dark":
            draw_sprite(px, w, h, 211, 18, ["..###.", ".####.", "####..", "###...", "####..", ".####.", "..###."], {"#": p["moon"]})
            for sx, sy, ph in ((185, 19, 0), (196, 16, 1), (205, 23, 2), (188, 29, 2), (201, 31, 0), (218, 30, 1), (183, 38, 1)):
                tw = (f // 3 + ph) % 4
                put(px, w, h, sx, sy, p["gold_hi"] if tw == 0 else (p["star"] if tw in (1, 2) else p["sky_bot"]))
            if 7 <= f <= 12:
                k = f - 7
                put(px, w, h, 186 + k * 5, 18 + k * 2, p["gold_hi"])
                put(px, w, h, 185 + k * 5, 18 + k * 2, p["star"])
            sil = hex_rgb("#0c1020")
            rect(px, w, h, 179, 46, 46, 10, sil)
            rect(px, w, h, 184, 39, 7, 8, sil)
            rect(px, w, h, 186, 35, 3, 4, sil)
            rect(px, w, h, 208, 41, 8, 6, sil)
            rect(px, w, h, 211, 37, 2, 4, sil)
            put(px, w, h, 187, 42, p["gold"])
            put(px, w, h, 211, 44, p["gold"])
        else:
            cs = (f // 3) % 12
            for cx, cy in ((182 + cs // 2, 20), (204 - cs // 3, 28)):
                rect(px, w, h, cx, cy, 12, 3, p["star"])
                rect(px, w, h, cx + 2, cy - 2, 7, 2, p["star"])
            cit = hex_rgb("#7e8ea3")
            rect(px, w, h, 179, 46, 46, 10, cit)
            rect(px, w, h, 185, 39, 7, 8, cit)
            rect(px, w, h, 187, 35, 3, 4, cit)
            rect(px, w, h, 209, 41, 8, 6, cit)

        rect(px, w, h, 202, wy0 + 1, 2, wy1 - wy0 - 1, p["frame_lo"])
        rect(px, w, h, wx0, 36, wx1 - wx0, 2, p["frame_lo"])
        rect(px, w, h, wx0 - 3, wy1, (wx1 - wx0) + 6, 3, p["wood_2"])
        rect(px, w, h, wx0 - 3, wy1, (wx1 - wx0) + 6, 1, p["wood_4"])

        rect(px, w, h, 236, 11, 52, 52, p["wood_0"])
        rect(px, w, h, 238, 13, 48, 48, p["wood_1"])
        bcols = [hex_rgb(c) for c in ("#a83e32", "#2e6171", "#c28a36", "#486947", "#6e4473", "#b85d38", "#355078", "#8c6239")]
        for si, sy in enumerate((15, 30, 45)):
            rect(px, w, h, 237, sy + 12, 50, 3, p["wood_3"])
            rect(px, w, h, 237, sy + 12, 50, 1, p["wood_4"])
            bx, k = 240, si * 5
            while bx < 282:
                if si == 1 and 264 <= bx <= 274:
                    rect(px, w, h, 267, sy + 5, 5, 7, p["emerald"])
                    rect(px, w, h, 268, sy + 3, 3, 2, p["page"])
                    put(px, w, h, 268, sy + 7, p["gold_hi"] if (f % 8) < 4 else p["emerald"])
                    bx = 275
                    continue
                bw, bh = 3 + (k % 2), 9 + ((k * 3) % 3)
                bc = bcols[k % len(bcols)]
                rect(px, w, h, bx, sy + 12 - bh, bw, bh, bc)
                put(px, w, h, bx, sy + 12 - bh + 2, p["gold"])
                rect(px, w, h, bx + bw - 1, sy + 12 - bh, 1, bh, blend(bc, p["wood_0"], 0.45))
                bx += bw + 1
                k += 1

        rect(px, w, h, 154, 64, 140, 2, p["wood_4"])
        rect(px, w, h, 154, 66, 140, 3, p["wood_3"])
        rect(px, w, h, 154, 69, 140, 2, p["wood_0"])
        rect(px, w, h, 154, 71, 140, 21, p["wood_1"])
        for px0 in (162, 206, 250):
            rect(px, w, h, px0, 74, 36, 13, p["wood_2"])
            rect(px, w, h, px0 + 1, 75, 34, 11, p["wood_1"])
            rect(px, w, h, px0 + 15, 79, 6, 2, p["brass"])
            put(px, w, h, px0 + 17, 79, p["brass_hi"])

        sway = -1 if (f % 24) < 6 else (1 if 12 <= (f % 24) < 18 else 0)
        lx = 166 + sway
        rect(px, w, h, 166, 6, 1, 13, p["brass_lo"])
        put(px, w, h, lx, 19, p["brass"])
        rect(px, w, h, lx - 3, 20, 7, 2, p["brass"])
        rect(px, w, h, lx - 2, 22, 5, 7, p["gold"])
        rect(px, w, h, lx - 1, 23, 3, 5, p["gold_hi"] if (f % 4) < 2 else p["ember"])
        put(px, w, h, lx, 24 + (f % 2), p["star"])
        rect(px, w, h, lx - 3, 29, 7, 2, p["brass"])
        put(px, w, h, lx, 31, p["brass_lo"])

        glow_clip = (dx0, dy0, dx1, 66) if mode == "dark" else (dx0, dy0, 177, 64)
        apply_bayer_glow(px, w, h, lx, 25, 30 + (2 if (f % 6) < 3 else 0), p["lantern_glow"], 0.52 if mode == "dark" else 0.16, glow_clip)

        draw_scholar_desk(px, w, h, 180, 49, f, p)

        rect(px, w, h, 202, 60, 22, 4, p["wood_0"])
        rect(px, w, h, 203, 58, 9, 5, p["page"])
        rect(px, w, h, 213, 58, 9, 5, p["page"])
        rune_c = p["glow_rune"] if (f % 6) < 3 else p["gold"]
        rect(px, w, h, 205, 59, 5, 1, rune_c)
        rect(px, w, h, 205, 61, 6, 1, p["text_mut"])
        rect(px, w, h, 215, 59, 5, 1, p["gold"])
        rect(px, w, h, 215, 61, 4, 1, rune_c)
        put(px, w, h, 212 + (1 if (f % 4) < 2 else 0), 54 - (f % 8) // 2, rune_c)

        rect(px, w, h, 236, 58, 6, 6, p["page"])
        rect(px, w, h, 237, 59, 4, 4, p["ember"])
        put(px, w, h, 242, 60, p["page"])
        put(px, w, h, 242, 62, p["page"])
        for so in range(3):
            sy = 56 - ((f // 2 + so * 3) % 7)
            put(px, w, h, 238 + ((sy + f // 4) % 2), sy, p["text_sub"] if mode == "dark" else p["text_mut"])

        draw_pixel_cat_desk(px, w, h, 255, 51, f, p)
        for mx, my, ph in ((164, 44, 0), (173, 35, 3), (229, 32, 6), (250, 26, 9)):
            if (f + ph) % 4 != 0:
                put(px, w, h, mx, my - ((f + ph) // 6) % 6, p["gold_hi"] if mode == "dark" else p["brass"])

        draw_3x5(px, w, h, 13, 12, "DEPOK · GUILD OBSERVATORY", p["gold"], p["text_sh"])
        rect(px, w, h, 13, 19, 126, 1, p["brass_lo"])
        rect(px, w, h, 13, 19, 32, 1, p["brass"])
        draw_5x7(px, w, h, 13, 25, "Sutan Arlie", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        jw = draw_5x7(px, w, h, 13, 43, "Johan", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        ox = 13 + jw + 8
        rect(px, w, h, ox, 50, 32, 1, p["brass_lo"])
        put(px, w, h, ox, 49, p["brass"])
        put(px, w, h, ox, 51, p["brass"])
        put(px, w, h, ox + 1, 50, p["gold_hi"])
        draw_5x7(px, w, h, 13, 62, "Web Developer Intern", p["text_sub"], p["text_sh"], scale=1)
        draw_5x7(px, w, h, 13, 71, "PT Kamiko Cipta Solusi", p["gold"], p["text_sh"], scale=1)
        tx = 13
        for tag in ("LARAVEL", "TS", "PGSQL", "NEXT.JS"):
            tw = measure_3x5(tag) + 6
            rect(px, w, h, tx, 82, tw, 9, p["tag_bd"])
            rect(px, w, h, tx + 1, 83, tw - 2, 7, p["tag_bg"])
            draw_3x5(px, w, h, tx + 3, 84, tag, p["text"])
            tx += tw + 3

        frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))

    out = OUT_DIR / f"hero-v2-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 2. SUTAN · GUILD ARCHITECT ANIMATED 3-SLIDE RPG DIALOG BOX (KEPT FAITHFUL)
# ---------------------------------------------------------------------------
def draw_portrait_box(px, w: int, h: int, x0: int, y0: int, talking: bool, talk_open: bool, blinking: bool, ear_twitch: bool, p: dict[str, tuple[int, int, int]]) -> None:
    pw, ph = 34, 32
    rect(px, w, h, x0 - 1, y0 - 1, pw + 2, ph + 2, p["brass"])
    rect(px, w, h, x0, y0, pw, ph, p["frame_in"])
    rect(px, w, h, x0 + 1, y0 + 1, pw - 2, ph - 2, p["sky_mid"])
    rect(px, w, h, x0 + 1, y0 + 1, pw - 2, 12, p["sky_top"])
    if p["bg"][0] < 80:
        put(px, w, h, x0 + 5, y0 + 5, p["gold_hi"])
        put(px, w, h, x0 + 27, y0 + 6, p["star"])
        put(px, w, h, x0 + 29, y0 + 12, p["gold"])
    else:
        rect(px, w, h, x0 + 4, y0 + 5, 7, 2, p["star"])
        rect(px, w, h, x0 + 6, y0 + 4, 4, 1, p["star"])
        rect(px, w, h, x0 + 23, y0 + 7, 6, 2, p["star"])

    pal = {
        "h": p["hair_0"], "H": p["hair_1"], "i": p["hair_2"],
        "s": p["skin_0"], "S": p["skin_1"], "k": p["skin_2"], "K": p["skin_3"],
        "c": p["cloak_0"], "C": p["cloak_1"], "b": p["cloak_2"], "B": p["cloak_3"],
        "r": p["scarf"], "R": p["scarf_hi"], "g": p["gold"], "G": p["gold_hi"], "w": p["page"],
    }
    eyes_1 = ".....hHSkkhhkkkhhkkSH....." if blinking else ".....hHSkkwHkkkwHkkSH....."
    eyes_2 = ".....hHSkkkkkkkkkkkSH....." if blinking else ".....hHSkkhHkkkhHkkSH....."
    mouth_1 = "......hHSkkkhshkkkSH......" if (talking and talk_open) else "......hHSkkkSSSkkkSH......"
    mouth_2 = ".......hHSkkkskkkSH......." if (talking and talk_open) else ".......hHSkkkkkkkSH......."
    bust = [
        ".......hhhHHHHHHhh........",
        ".....hhHHiiiHHHHHHHh......",
        "....hHHiiiHHHHHHHHHHh.....",
        "...hHHHiHHhHHhhHHHHHHh....",
        "...hHHHhHkkhkHkkkkhHHh....",
        "...hHHhkKkkkkkkKkkkhHh....",
        "....hHSkkkkkkkkkkkkSH.....",
        eyes_1, eyes_2,
        ".....hHSkkkkkSkkkkkSH.....",
        "......hHSkkkkkkkkkSH......",
        mouth_1, mouth_2,
        "........hHSSkkkSSH........",
        ".....cccrrRRRRRRrrccc.....",
        "...ccCbbbrRRRRRRrbbbCcc...",
        "..cCCbbbbCrGGRRGrbbbbCCc..",
        ".cCCbbbbBCgGGrrGgCBbbbbCCc",
        ".cCbbbbbBCgggggggCBbbbbbCc",
        "cCCbbbbbBCbbbbbbbCBbbbbbCC",
    ]
    draw_sprite(px, w, h, x0 + 2, y0 + 10, bust, pal)
    cat_pal = {"0": p["cat_0"], "2": p["cat_2"], "3": p["cat_3"], "c": p["cat_cr"], "e": p["cat_eye"], "n": p["cat_nose"], "w": p["page"]}
    top_ears = ".02...02." if not ear_twitch else "..02..02."
    draw_sprite(px, w, h, x0 + 23, y0 + 26, [top_ears, "023000230", "022323220", "02we2ew20", "02ccncc20"], cat_pal)


def render_dialog(mode: str) -> None:
    w, h = 300, 48
    p = palettes(mode)
    slides = [
        ("Welcome, traveler. I'm Sutan Arlie Johan,", "a Backend & Full-Stack Builder from Depok."),
        ("Web Developer Intern at PT Kamiko Cipta", "Solusi, building Laravel & TypeScript apps."),
        ("Check the Quest Board below for live work,", "or summon me via Email & LinkedIn anytime."),
    ]
    frames: list[Image.Image] = []
    durations: list[int] = []
    for s_idx, (line1, line2) in enumerate(slides):
        total = len(line1) + len(line2)
        steps = list(range(5, total, 5)) + [total]
        for ti, shown in enumerate(steps):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"])
            np_txt = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_txt) + 10
            rect(px, w, h, 10, 0, np_w, 9, p["frame_out"])
            rect(px, w, h, 11, 1, np_w - 2, 7, p["brass"])
            rect(px, w, h, 12, 2, np_w - 4, 5, p["bg_deep"])
            draw_3x5(px, w, h, 15, 2, np_txt, p["gold_hi"] if mode == "dark" else p["gold"])
            draw_portrait_box(px, w, h, 10, 11, shown < total, ti % 2 == 0, False, ti == 4, p)
            draw_5x7(px, w, h, 52, 15, line1[:min(shown, len(line1))], p["text"], p["text_sh"])
            s2 = line2[:max(0, shown - len(line1))]
            if s2:
                draw_5x7(px, w, h, 52, 26, s2, p["text"], p["text_sh"])
            for pip in range(3):
                pxc = 258 + pip * 6
                rect(px, w, h, pxc, 40, 3, 3, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    put(px, w, h, pxc + 1, 41, p["gold_hi"])
            frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))
            durations.append(70)
        for hi in range(10):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"])
            np_txt = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_txt) + 10
            rect(px, w, h, 10, 0, np_w, 9, p["frame_out"])
            rect(px, w, h, 11, 1, np_w - 2, 7, p["brass"])
            rect(px, w, h, 12, 2, np_w - 4, 5, p["bg_deep"])
            draw_3x5(px, w, h, 15, 2, np_txt, p["gold_hi"] if mode == "dark" else p["gold"])
            draw_portrait_box(px, w, h, 10, 11, False, False, hi in (4, 8), hi == 6, p)
            draw_5x7(px, w, h, 52, 15, line1, p["text"], p["text_sh"])
            draw_5x7(px, w, h, 52, 26, line2, p["text"], p["text_sh"])
            for pip in range(3):
                pxc = 258 + pip * 6
                rect(px, w, h, pxc, 40, 3, 3, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    put(px, w, h, pxc + 1, 41, p["gold_hi"])
            cy = 39 + (hi % 2)
            tri = ["#####", ".###.", "..#.."]
            draw_sprite(px, w, h, 280, cy + 1, tri, {"#": p["text_sh"]})
            draw_sprite(px, w, h, 280, cy, tri, {"#": p["gold_hi"] if (hi % 2 == 0) else p["gold"]})
            frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))
            durations.append(360)

    out = OUT_DIR / f"dialog-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 3. CRAFT ARCHITECTURE: ANIMATED 2D PIXEL MANA PIPELINE (1200x416)
# ---------------------------------------------------------------------------
def render_architecture(mode: str) -> None:
    w, h = 300, 104
    p = palettes(mode)
    frames: list[Image.Image] = []

    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 27)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_node = load_font(("georgiab.ttf", "georgia.ttf"), 19)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12)

    sp_pal = {
        "0": p["frame_out"], "1": p["steel_0"], "2": p["steel_1"], "3": p["steel_2"],
        "g": p["brass"], "H": p["brass_hi"], "r": p["ember"], "R": p["crimson"],
        "w": p["wood_1"], "W": p["wood_3"], "p": p["page"], "T": p["glow_rune"], "e": p["emerald"],
    }
    grimoire = [
        "...0000000000...",
        "..0rrrrrrrrrr0..",
        ".0rRggggggggRr0.",
        ".0rRgppppppgRr0.",
        ".0rRgpTTTTpgRr0.",
        ".0rRgppTTppgRr0.",
        ".0rRgpTTTTpgRr0.",
        ".0rRgppppppgRr0.",
        ".0rRggggggggRr0.",
        ".0rrrrrrrrrrrr0.",
        ".00pppppppppp00.",
        "..000000000000..",
    ]
    astrolabe = [
        "......0gg0......",
        "....00gHHg00....",
        "...0g22gg22g0...",
        "..0g22gHHg22g0..",
        ".0g22g2TT2g22g0.",
        ".0gHHgTTTTgHHg0.",
        ".0g22g2TT2g22g0.",
        "..0g22gHHg22g0..",
        "...0g22gg22g0...",
        "....00gggg00....",
        ".....0wwww0.....",
        "....0wwwwww0....",
    ]
    lantern = [
        "......0000......",
        ".....0gggg0.....",
        "....0gHHHHg0....",
        "...00gggggg00...",
        "...0gHppppHg0...",
        "...0gpHHHHpg0...",
        "...0gpHrrHpg0...",
        "...0gpHHHHpg0...",
        "...0gHppppHg0...",
        "...00gggggg00...",
        "....0gwwwwg0....",
        ".....000000.....",
    ]

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        draw_3x5(px, w, h, 11, 9, "01 · CRAFT ARCHITECTURE", p["gold"], p["text_sh"])
        rmeta = "DATA MODEL · API ENGINE · PRODUCT UI"
        draw_3x5(px, w, h, 289 - measure_3x5(rmeta), 9, rmeta, p["text_mut"])
        rect(px, w, h, 11, 16, 278, 1, p["frame_lo"])
        rect(px, w, h, 11, 16, 28, 1, p["brass"])

        # 3 Animated Pixel Fantasy Pedestal Dioramas
        centers = (54, 150, 246)
        sprites = (grimoire, astrolabe, lantern)
        glows = (p["glow_rune"], p["lantern_glow"], p["ember"])

        # Flowing Golden Mana Conduit between pedestals!
        for x_start in (86, 182):
            for dx in range(0, 34, 3):
                rect(px, w, h, x_start + dx, 63, 2, 1, p["brass_lo"])
            # Traveling mana orb + tail
            orb_x = x_start + ((f * 2) % 32)
            put(px, w, h, orb_x - 2, 63, p["brass"])
            put(px, w, h, orb_x - 1, 63, p["gold"])
            rect(px, w, h, orb_x, 62, 2, 3, p["gold_hi"])
            put(px, w, h, orb_x + 2, 63, p["gold"])

        for idx, (cx, spr, gcol) in enumerate(zip(centers, sprites, glows)):
            bob = -1 if ((f + idx * 8) % 12) < 6 else 0
            # Stone altar socket with brick trim & glowing aura
            rect(px, w, h, cx - 24, 46, 48, 34, p["frame_in"])
            rect(px, w, h, cx - 23, 47, 46, 32, p["bg_deep"])
            rect(px, w, h, cx - 23, 47, 46, 1, p["frame_lo"])
            # Soft radial magic aura behind each artifact
            apply_bayer_glow(px, w, h, cx, 61 + bob, 16 + (2 if (f + idx * 5) % 8 < 4 else 0), gcol, 0.34 if mode == "dark" else 0.16, (cx - 23, 48, cx + 23, 78))
            # Wooden altar base
            rect(px, w, h, cx - 16, 73, 32, 3, p["wood_2"])
            rect(px, w, h, cx - 13, 72, 26, 1, p["brass"])
            # Artifact sprite
            draw_sprite(px, w, h, cx - 8, 54 + bob, spr, sp_pal)
            # Orbiting/rising magic pixel fireflies inside each altar!
            ang = (f / 24.0) * math.tau + idx * 2.1
            fx = int(cx + math.cos(ang) * 14)
            fy = int(60 + math.sin(ang) * 7)
            put(px, w, h, fx, fy, p["gold_hi"] if mode == "dark" else p["brass"])
            spark_y = 53 - ((f // 2 + idx * 4) % 5)
            put(px, w, h, cx + (7 if idx != 1 else -7), spark_y, gcol)

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((44, 78), "From database schema to deployed product.", fill=p["text"], font=font_title)
        draw.text((44, 118), "Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.", fill=p["text_sub"], font=font_sub)
        draw.text((44, 141), "Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.", fill=p["text_sub"], font=font_sub)

        labels = [
            (54 * SCALE, "Data & Domain", "PostgreSQL · MySQL · Supabase"),
            (150 * SCALE, "API & Automation", "Laravel · PHP · REST API · Workflows"),
            (246 * SCALE, "Product Interface", "TypeScript · Next.js · Tailwind CSS"),
        ]
        for lx, title, sub in labels:
            draw.text((lx, 336), title, fill=p["text"], font=font_node, anchor="mt")
            draw.text((lx, 366), sub, fill=p["text_mut"], font=font_mono, anchor="mt")
        frames.append(hi)

    out = OUT_DIR / f"architecture-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 4. MAU'S KITCHEN ANIMATED PIXEL TAVERN-KITCHEN DIORAMA (1200x284)
# ---------------------------------------------------------------------------
def render_maus_kitchen(mode: str) -> None:
    w, h = 300, 71
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consola.ttf", "cour.ttf"), 14)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])
        rect(px, w, h, 164, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 165, 6, 1, h - 12, p["inner_hi"])

        dx0, dy0, dx1, dy1 = 166, 6, 294, 65
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        for ri, by in enumerate(range(dy0, 44, 5)):
            off = 5 if (ri % 2) else 0
            for bx in range(dx0 - off, dx1, 12):
                xs, xe = max(dx0, bx), min(dx1, bx + 11)
                if xe > xs:
                    rect(px, w, h, xs, by, xe - xs, 4, p["wall_1"])

        rect(px, w, h, 171, 11, 34, 2, p["frame_lo"])
        for pan_x, pan_r in ((179, 4), (195, 5)):
            rect(px, w, h, pan_x, 13, 1, 5, p["brass_lo"])
            rect(px, w, h, pan_x - pan_r // 2, 18, pan_r + 1, pan_r + 1, p["ember"])
            rect(px, w, h, pan_x - pan_r // 2 + 1, 19, max(1, pan_r - 1), max(1, pan_r - 1), p["brass"])
            put(px, w, h, pan_x - pan_r // 2 + 1, 19, p["brass_hi"])

        rect(px, w, h, 212, 10, 38, 32, p["wood_1"] if mode == "light" else hex_rgb("#26222c"))
        rect(px, w, h, 214, 12, 34, 28, p["wall_2"])
        rect(px, w, h, 220, 21, 22, 19, p["frame_out"])
        rect(px, w, h, 222, 19, 18, 21, p["frame_out"])
        fl = f % 6
        rect(px, w, h, 224, 32, 14, 6, p["ember"])
        rect(px, w, h, 226, 29 - (fl % 2), 10, 7, p["gold"])
        rect(px, w, h, 228 + (1 if fl < 3 else 0), 27 - ((fl + 1) % 2), 5, 7, p["gold_hi"])
        put(px, w, h, 230, 25 - (fl % 3), p["star"])
        apply_bayer_glow(px, w, h, 231, 31, 24, p["lantern_glow"], 0.42 if mode == "dark" else 0.16, (dx0, dy0, dx1, 44))

        rect(px, w, h, 257, 22, 31, 2, p["wood_3"])
        for jx, jc in ((260, p["emerald"]), (267, p["ember"]), (274, p["gold"]), (281, p["cloak_3"])):
            rect(px, w, h, jx, 16, 4, 6, jc)
            rect(px, w, h, jx + 1, 14, 2, 2, p["page"])

        rect(px, w, h, 166, 42, 128, 2, p["wood_4"])
        rect(px, w, h, 166, 44, 128, 3, p["wood_3"])
        rect(px, w, h, 166, 47, 128, 18, p["wood_1"])

        active_stage = (f // 8) % 3
        for st_i, (sx, label, st_col) in enumerate(((171, "MENU", p["cloak_3"]), (214, "QUEUE", p["ember"]), (257, "SERVED", p["emerald"]))):
            is_act = (st_i == active_stage)
            rect(px, w, h, sx + 2, 39, 30, 3, p["wood_0"])
            rect(px, w, h, sx + 3, 38, 28, 2, p["brass"] if is_act else p["wood_3"])
            if st_i == 0:
                rect(px, w, h, sx + 10, 30, 14, 8, p["page"])
                rect(px, w, h, sx + 12, 32, 10, 1, p["ember"])
                rect(px, w, h, sx + 12, 34, 8, 1, p["text_mut"])
                rect(px, w, h, sx + 12, 36, 9, 1, p["text_mut"])
            elif st_i == 1:
                rect(px, w, h, sx + 9, 33, 16, 5, p["ember"])
                rect(px, w, h, sx + 11, 32, 12, 2, p["gold"])
                rect(px, w, h, sx + 11, 37, 12, 1, p["wood_0"])
                for wi in range(3):
                    put(px, w, h, sx + 13 + wi * 4, 30 - ((f // 2 + wi * 2) % 6), p["page"])
            else:
                rect(px, w, h, sx + 10, 34, 14, 4, p["gold"])
                rect(px, w, h, sx + 12, 31, 10, 3, p["gold_hi"] if is_act else p["gold"])
                rect(px, w, h, sx + 16, 29, 2, 2, p["gold_hi"])
                if is_act and (f % 4) < 2:
                    put(px, w, h, sx + 25, 30, p["gold_hi"])
                    put(px, w, h, sx + 8, 31, p["gold_hi"])
            rect(px, w, h, sx, 51, 34, 10, p["bg_deep"])
            rect(px, w, h, sx + 1, 52, 32, 8, p["bg_panel"])
            rect(px, w, h, sx + 15, 49, 4, 2, p["gold_hi"] if is_act else st_col)
            lw = measure_3x5(label)
            draw_3x5(px, w, h, sx + 17 - lw // 2, 54, label, p["gold_hi"] if (is_act and mode == "dark") else (p["gold"] if is_act else p["text_sub"]))

        for ax in (206, 249):
            rect(px, w, h, ax, 55, 7, 1, p["brass_lo"])
            put(px, w, h, ax + ((f // 2) % 7), 55, p["gold_hi"])

        bw = measure_3x5("LIVE REALM") + 12
        rect(px, w, h, 12, 10, bw, 9, p["emerald"])
        rect(px, w, h, 13, 11, bw - 2, 7, p["emerald_bg"])
        rect(px, w, h, 15, 13, 3, 3, p["gold_hi"] if (f % 8) < 2 else p["emerald"])
        draw_3x5(px, w, h, 20, 12, "LIVE REALM", p["emerald"])
        draw_5x7(px, w, h, 12, 23, "Mau's Kitchen", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)

        tx = 12
        for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
            tw = measure_3x5(tag) + 4
            rect(px, w, h, tx, 55, tw, 9, p["tag_bd"])
            rect(px, w, h, tx + 1, 56, tw - 2, 7, p["tag_bg"])
            draw_3x5(px, w, h, tx + 2, 57, tag, p["text"])
            tx += tw + 2

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((12 * SCALE + bw * SCALE + 14, 10 * SCALE + 9), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
        draw.text((12 * SCALE, 40 * SCALE - 2), "Customer menu discovery, structured ordering, and daily", fill=p["text_sub"], font=font_body)
        draw.text((12 * SCALE, 40 * SCALE + 22), "kitchen admin operations running live in production.", fill=p["text_sub"], font=font_body)
        frames.append(hi)

    out = OUT_DIR / f"project-maus-kitchen-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 5. SKILL PATH AI: ANIMATED PIXEL SKILL CRYSTAL SPIRE (684x296)
# ---------------------------------------------------------------------------
def render_skill_path(mode: str) -> None:
    w, h = 171, 74
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 28)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Right Animated Pixel Dungeon Spire Diorama (x=111..164, y=8..66)
        dx0, dy0, dx1, dy1 = 111, 8, 164, 66
        rect(px, w, h, dx0 - 1, dy0 - 1, dx1 - dx0 + 2, dy1 - dy0 + 2, p["frame_in"])
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])
        # Starry shrine backdrop
        for sx, sy, ph in ((117, 14, 0), (129, 12, 2), (156, 16, 1), (119, 27, 3), (158, 30, 0)):
            if (f // 3 + ph) % 4 != 0:
                put(px, w, h, sx, sy, p["gold_hi"] if mode == "dark" else p["brass"])

        # Stone shrine floor
        rect(px, w, h, dx0 + 3, 59, 47, 3, p["wood_2"])
        rect(px, w, h, dx0 + 3, 58, 47, 1, p["brass"])

        # 4 Ascending RPG Skill Pillars with glowing pulse wave!
        active_p = (f // 6) % 4
        pillars = [
            (116, 12, p["steel_1"], p["steel_3"]),
            (126, 20, p["cloak_2"], p["cloak_3"]),
            (136, 28, p["brass"], p["brass_hi"]),
            (146, 36, p["ember"], p["gold_hi"]),
        ]
        for idx, (bx, bh, col, hi_c) in enumerate(pillars):
            by = 58 - bh
            rect(px, w, h, bx, by, 8, bh, col)
            rect(px, w, h, bx, by, 2, bh, hi_c)
            rect(px, w, h, bx - 1, by - 1, 10, 2, p["brass_hi"] if idx == active_p else p["brass"])

        # Levitating Golden Skill Crystal above tallest spire!
        bob = -1 if (f % 12) < 6 else 0
        cx, cy = 150, 14 + bob
        apply_bayer_glow(px, w, h, cx, cy + 2, 13, p["lantern_glow"], 0.45 if mode == "dark" else 0.18, (dx0, dy0, dx1, 58))
        crystal = [
            "..H..",
            ".HgH.",
            "HgggH",
            ".HgH.",
            "..g..",
        ]
        draw_sprite(px, w, h, cx - 2, cy, crystal, {"H": p["gold_hi"], "g": p["gold"]})
        # Rising golden fireflies from spire
        for fi in range(3):
            fy = 54 - ((f * 2 + fi * 13) % 40)
            fx = 122 + fi * 13 + (1 if (f // 3 + fi) % 2 else 0)
            put(px, w, h, fx, fy, p["gold_hi"] if mode == "dark" else p["ember"])

        # Left pixel eyebrow & tags (clean clearance before dx0=111 diorama)
        draw_3x5(px, w, h, 9, 10, "QUEST · 3 STARS", p["gold"], p["text_sh"])
        tx = 9
        for tag in ("TYPESCRIPT", "CAREER ENGINE"):
            tw = measure_3x5(tag) + 4
            rect(px, w, h, tx, 49, tw, 9, p["tag_bd"])
            rect(px, w, h, tx + 1, 50, tw - 2, 7, p["tag_bg"])
            draw_3x5(px, w, h, tx + 2, 51, tag, p["text"])
            tx += tw + 3
        # Tiny pixel '>' chevron next to link
        draw_sprite(px, w, h, 47, 62, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((36, 66), "Skill Path AI", fill=p["text"], font=font_title)
        draw.text((36, 106), "Turns an existing developer profile into", fill=p["text_sub"], font=font_body)
        draw.text((36, 129), "a structured skill roadmap, portfolio guide,", fill=p["text_sub"], font=font_body)
        draw.text((36, 152), "and clear career direction.", fill=p["text_sub"], font=font_body)
        draw.text((36, 244), "Inspect repository", fill=p["ember"], font=font_link)
        frames.append(hi)

    out = OUT_DIR / f"project-skill-path-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 6. SOLAR SYSTEM AR: ANIMATED PIXEL CELESTIAL ORRERY (500x296)
# ---------------------------------------------------------------------------
def render_solar_ar(mode: str) -> None:
    w, h = 125, 74
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 27)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Right Animated Pixel Celestial Orrery (x=71..118, y=12..64)
        dx0, dy0, dx1, dy1 = 71, 12, 118, 64
        rect(px, w, h, dx0 - 1, dy0 - 1, dx1 - dx0 + 2, dy1 - dy0 + 2, p["frame_in"])
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])

        # Twinkling pixel starfield
        for sx, sy, ph in ((76, 17, 0), (112, 16, 1), (80, 56, 2), (113, 54, 3), (98, 15, 2), (74, 38, 1)):
            tw = (f // 3 + ph) % 4
            put(px, w, h, sx, sy, p["gold_hi"] if tw == 0 else (p["star"] if tw == 1 else p["frame_lo"]))

        cx, cy = 94, 38
        # Elliptical pixel orbital track
        for deg in range(0, 360, 12):
            rad = math.radians(deg)
            ox = int(cx + math.cos(rad) * 19)
            oy = int(cy + math.sin(rad) * 9 - math.cos(rad) * 4)
            put(px, w, h, ox, oy, p["brass_lo"])

        # Back-half moon (when sin < 0)
        ang1 = (f / 24.0) * math.tau
        m1x = int(cx + math.cos(ang1) * 19)
        m1y = int(cy + math.sin(ang1) * 9 - math.cos(ang1) * 4)
        if math.sin(ang1) < 0:
            rect(px, w, h, m1x - 1, m1y - 1, 3, 3, p["glow_rune"])
            put(px, w, h, m1x - 1, m1y - 1, p["page"])

        # Warm glowing amber planet core
        apply_bayer_glow(px, w, h, cx, cy, 15, p["ember"], 0.38 if mode == "dark" else 0.16, (dx0, dy0, dx1, dy1))
        for yy in range(-7, 8):
            for xx in range(-7, 8):
                d2 = xx * xx + yy * yy
                if d2 <= 49:
                    if xx < -1 and yy < -1:
                        col = p["gold_hi"]
                    elif xx + yy < 2:
                        col = p["gold"]
                    elif xx + yy < 6:
                        col = p["ember"]
                    else:
                        col = p["crimson"]
                    put(px, w, h, cx + xx, cy + yy, col)

        # Front brass ring crossing planet
        for deg in range(10, 175, 8):
            rad = math.radians(deg)
            rx = int(cx + math.cos(rad) * 14)
            ry = int(cy + math.sin(rad) * 5 - math.cos(rad) * 3)
            put(px, w, h, rx, ry, p["brass_hi"])
            put(px, w, h, rx, ry + 1, p["brass"])

        # Front-half moons
        if math.sin(ang1) >= 0:
            rect(px, w, h, m1x - 1, m1y - 1, 3, 3, p["glow_rune"])
            put(px, w, h, m1x - 1, m1y - 1, p["page"])
        ang2 = -(f / 24.0) * math.tau + 1.8
        m2x = int(cx + math.cos(ang2) * 13)
        m2y = int(cy + math.sin(ang2) * 14)
        rect(px, w, h, m2x, m2y, 2, 2, p["gold_hi"])

        # Left text & tags (clean clearance before dx0=71 orrery)
        draw_3x5(px, w, h, 8, 10, "WEBAR · AR.JS", p["gold"], p["text_sh"])
        tw = measure_3x5("TYPESCRIPT") + 4
        rect(px, w, h, 8, 49, tw, 9, p["tag_bd"])
        rect(px, w, h, 9, 50, tw - 2, 7, p["tag_bg"])
        draw_3x5(px, w, h, 10, 51, "TYPESCRIPT", p["text"])
        draw_sprite(px, w, h, 46, 62, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((32, 66), "Solar System AR", fill=p["text"], font=font_title)
        draw.text((32, 106), "Browser learning tool", fill=p["text_sub"], font=font_body)
        draw.text((32, 129), "uniting product UI with", fill=p["text_sub"], font=font_body)
        draw.text((32, 152), "3D augmented reality.", fill=p["text_sub"], font=font_body)
        draw.text((32, 244), "Inspect repository", fill=p["ember"], font=font_link)
        frames.append(hi)

    out = OUT_DIR / f"project-solar-ar-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 7. FOOTER: ANIMATED PIXEL CASTLE PARAPET, FIREFLIES & STARGAZING CAT (1200x240)
# ---------------------------------------------------------------------------
def render_footer(mode: str) -> None:
    w, h = 300, 60
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_motto = load_font(("georgiab.ttf", "georgia.ttf"), 28)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_meta = load_font(("consola.ttf", "cour.ttf"), 12)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Lower horizon band (y=38..56)
        rect(px, w, h, 4, 38, w - 8, 18, p["bg_deep"])
        # Distant pixel hills & castle silhouette
        rect(px, w, h, 4, 51, w - 8, 5, p["hill_1"])
        rect(px, w, h, 4, 48, 44, 4, p["hill_2"])
        rect(px, w, h, 62, 47, 56, 5, p["hill_2"])
        rect(px, w, h, 188, 47, 62, 5, p["hill_2"])
        rect(px, w, h, 260, 48, 36, 4, p["hill_2"])
        # Castle towers & flickering warm torch windows
        for tx in (14, 24, 270, 280):
            rect(px, w, h, tx, 45, 5, 3, p["hill_2"])
        rect(px, w, h, 36, 40, 8, 8, p["hill_2"])
        rect(px, w, h, 38, 37, 4, 3, p["hill_2"])
        put(px, w, h, 39, 43, p["gold_hi"] if (f % 6) < 4 else p["ember"])

        # Twinkling stars & shooting star (dark) or drifting tiny clouds (light)
        if mode == "dark":
            for sx, sy, ph in ((24, 11, 0), (48, 16, 2), (254, 12, 1), (274, 18, 3), (222, 42, 0), (128, 43, 2)):
                tw = (f // 3 + ph) % 4
                if tw != 3:
                    put(px, w, h, sx, sy, p["gold_hi"] if tw == 0 else p["star"])
            if 10 <= f <= 15:
                k = f - 10
                put(px, w, h, 232 + k * 6, 10 + k, p["gold_hi"])
                put(px, w, h, 231 + k * 6, 10 + k, p["star"])
        else:
            cs = (f // 4) % 8
            rect(px, w, h, 22 + cs, 12, 10, 2, p["star"])
            rect(px, w, h, 24 + cs, 11, 6, 1, p["star"])
            rect(px, w, h, 260 - cs, 14, 10, 2, p["star"])

        # Drifting golden fireflies along the parapet
        for fx0, fy0, ph in ((82, 43, 0), (150, 44, 5), (206, 42, 9), (242, 41, 14)):
            ang = ((f + ph) / 24.0) * math.tau
            fx = int(fx0 + math.sin(ang) * 4)
            fy = int(fy0 + math.cos(ang * 2) * 2)
            put(px, w, h, fx, fy, p["gold_hi"] if ((f + ph) % 4) < 3 else p["gold"])

        # Cute ginger pixel cat perched on the right stone parapet swaying its tail & blinking!
        cx, cy = 228, 41
        cat_pal = {"0": p["cat_0"], "2": p["cat_2"], "3": p["cat_3"], "c": p["cat_cr"], "e": p["cat_eye"]}
        blink = f in (12, 13, 14)
        cat_rows = [
            ".02.02.",
            "0232320",
            "02e2e20" if not blink else "0202020",
            ".02c20.",
            ".02c20.",
            "022c220",
        ]
        draw_sprite(px, w, h, cx, cy, cat_rows, cat_pal)
        tp = (f // 4) % 3
        put(px, w, h, cx + 7, cy + 4, p["cat_2"])
        put(px, w, h, cx + 8, cy + (3 - tp % 2), p["cat_3"])
        put(px, w, h, cx + (8 if tp != 1 else 9), cy + (2 - tp % 2), p["cat_cr"])

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((600, 50), "Observe the problem · Design the flow · Ship the system", fill=p["text"], font=font_motto, anchor="mt")
        draw.text((600, 95), "Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.", fill=p["text_sub"], font=font_sub, anchor="mt")
        draw.text((600, 128), "Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com", fill=p["text_mut"], font=font_meta, anchor="mt")
        frames.append(hi)

    out = OUT_DIR / f"footer-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    targets = set(sys.argv[1:]) or {"hero", "dialog", "arch", "maus", "skill", "solar", "footer"}
    for mode in ("dark", "light"):
        if "hero" in targets:
            render_hero(mode)
        if "dialog" in targets:
            render_dialog(mode)
        if "arch" in targets:
            render_architecture(mode)
        if "maus" in targets:
            render_maus_kitchen(mode)
        if "skill" in targets:
            render_skill_path(mode)
        if "solar" in targets:
            render_solar_ar(mode)
        if "footer" in targets:
            render_footer(mode)


if __name__ == "__main__":
    main()
