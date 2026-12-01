#!/usr/bin/env python3
"""Render crisp 16/32-bit High-Bit JRPG pixel-art APNGs for Sutannn13 GitHub profile.

Produces 6 dual-theme lossless animated PNGs (4x nearest-neighbor upscale, zero blur):
  - assets/hero-dark.png & assets/hero-light.png (1200x392, Observatory & Pixel Cat Familiar)
  - assets/dialog-dark.png & assets/dialog-light.png (1200x192, 3-slide JRPG Dialog Box)
  - assets/project-maus-kitchen-dark.png & assets/project-maus-kitchen-light.png (1200x284)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SCALE = 4

# ---------------------------------------------------------------------------
# Crisp proportional 5x7 pixel bitmap font (uppercase, lowercase, digits, punct)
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
    ";": ["..", ".#", "..", "..", ".#", ".#", "#."],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    "?": [".###.", "#...#", "....#", "..##.", "..#..", ".....", "..#.."],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    "-": ["...", "...", "...", "###", "...", "...", "..."],
    "&": [".##..", "#..#.", ".##..", "#.#.#", "#..#.", "#..#.", ".##.#"],
    "/": ["...#", "..#.", "..#.", ".#..", ".#..", "#...", "#..."],
    "·": ["..", "..", "..", "##", "..", "..", ".."],
    "+": ["...", "..#", "..#", "###", "..#", "..#", "..."],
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


def measure_5x7(text: str, scale: int = 1) -> int:
    w = 0
    for ch in text:
        g = FONT_5X7.get(ch, FONT_5X7[" "])
        w += (len(g[0]) + 1) * scale
    return max(0, w - scale)


def draw_5x7(
    px,
    w: int,
    h: int,
    x: int,
    y: int,
    text: str,
    color: tuple[int, int, int],
    shadow: tuple[int, int, int] | None = None,
    scale: int = 1,
    bevel: tuple[int, int, int] | None = None,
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
                        tx = cx + rx * scale + sx
                        ty = y + ry * scale + sy
                        if shadow is not None:
                            if 0 <= tx + scale <= w - 1 and 0 <= ty + scale <= h - 1:
                                px[tx + scale, ty + scale] = shadow
                            elif 0 <= tx + 1 < w and 0 <= ty + 1 < h:
                                px[tx + 1, ty + 1] = shadow
                        if 0 <= tx < w and 0 <= ty < h:
                            if bevel is not None and ry == 0 and sy == 0:
                                px[tx, ty] = bevel
                            else:
                                px[tx, ty] = color
        cx += (gw + 1) * scale
    return cx - x


def measure_3x5(text: str) -> int:
    w = 0
    for ch in text.upper():
        g = FONT_3X5.get(ch, FONT_3X5[" "])
        w += len(g[0]) + 1
    return max(0, w - 1)


def draw_3x5(
    px,
    w: int,
    h: int,
    x: int,
    y: int,
    text: str,
    color: tuple[int, int, int],
    shadow: tuple[int, int, int] | None = None,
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


def draw_jrpg_frame(
    px,
    w: int,
    h: int,
    p: dict[str, tuple[int, int, int]],
    outer_bg: tuple[int, int, int],
) -> None:
    """Crisp 16/32-bit Octopath/Chrono double-bezel pixel frame with stepped brass corners."""
    rect(px, w, h, 0, 0, w, h, outer_bg)
    # Main card fill with stepped corners
    rect(px, w, h, 2, 1, w - 4, h - 2, p["bg"])
    rect(px, w, h, 1, 2, w - 2, h - 4, p["bg"])

    # Outer dark outline
    for x in range(3, w - 3):
        put(px, w, h, x, 0, p["frame_out"])
        put(px, w, h, x, h - 1, p["frame_out"])
    for y in range(3, h - 3):
        put(px, w, h, 0, y, p["frame_out"])
        put(px, w, h, w - 1, y, p["frame_out"])
    for cx, cy in ((2, 1), (1, 2), (w - 3, 1), (w - 2, 2), (2, h - 2), (1, h - 3), (w - 3, h - 2), (w - 2, h - 3)):
        put(px, w, h, cx, cy, p["frame_out"])

    # Mid bevel border (stone/walnut)
    for x in range(3, w - 3):
        put(px, w, h, x, 1, p["frame_hi"])
        put(px, w, h, x, h - 2, p["frame_lo"])
    for y in range(3, h - 3):
        put(px, w, h, 1, y, p["frame_hi"])
        put(px, w, h, w - 2, y, p["frame_lo"])

    # Inner shadow groove + subtle trim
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

    # Four ornate brass/gold corner filigree brackets + rivets
    corners = [
        (2, 2, 1, 1),
        (w - 3, 2, -1, 1),
        (2, h - 3, 1, -1),
        (w - 3, h - 3, -1, -1),
    ]
    for cx, cy, dx, dy in corners:
        put(px, w, h, cx, cy, p["brass_hi"])
        put(px, w, h, cx + dx, cy, p["brass"])
        put(px, w, h, cx, cy + dy, p["brass"])
        put(px, w, h, cx + 2 * dx, cy, p["brass_lo"])
        put(px, w, h, cx, cy + 2 * dy, p["brass_lo"])
        put(px, w, h, cx + dx, cy + dy, p["brass_hi"])
        put(px, w, h, cx + 2 * dx, cy + dy, p["brass"])
        put(px, w, h, cx + dx, cy + 2 * dy, p["brass"])
        put(px, w, h, cx + 3 * dx, cy, p["brass_lo"])
        put(px, w, h, cx, cy + 3 * dy, p["brass_lo"])


def apply_bayer_glow(
    px,
    w: int,
    h: int,
    cx: float,
    cy: float,
    radius: float,
    glow_col: tuple[int, int, int],
    strength: float,
    clip_box: tuple[int, int, int, int],
) -> None:
    """Authentic 16-bit Bayer 2x2 dithered radial lantern glow."""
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
            # Quantize softly using 2x2 Bayer dither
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
            "glow_rune": hex_rgb("#7ae0cf"),
            "lantern_glow": hex_rgb("#f5b547"),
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
        "glow_rune": hex_rgb("#2a8c82"),
        "lantern_glow": hex_rgb("#f5c25b"),
    }


def load_font(names: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    font_dirs = [Path("C:/Windows/Fonts"), Path("/usr/share/fonts")]
    for d in font_dirs:
        for n in names:
            fp = d / n
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=size)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# 1. HERO OBSERVATORY DIORAMA WITH SCHOLAR & CUTE PIXEL CAT FAMILIAR
# ---------------------------------------------------------------------------
def draw_pixel_cat_desk(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    """Cute ginger-cream pixel cat familiar sitting on a small velvet cushion on the desk."""
    tail_phase = (frame // 4) % 4
    ear_twitch = frame in (6, 7, 19)
    happy_blink = frame in (13, 14, 15, 16)
    bob = 1 if (frame % 12) >= 8 else 0

    # Small crimson-gold cushion beneath cat so silhouette pops cleanly against the bookshelf
    rect(px, w, h, x0 + 1, y0 + 12, 14, 3, p["scarf"])
    rect(px, w, h, x0 + 2, y0 + 11, 12, 1, p["scarf_hi"])
    put(px, w, h, x0 + 1, y0 + 13, p["gold"])
    put(px, w, h, x0 + 14, y0 + 13, p["gold"])

    pal = {
        "0": p["cat_0"],
        "1": p["cat_1"],
        "2": p["cat_2"],
        "3": p["cat_3"],
        "c": p["cat_cr"],
        "n": p["cat_nose"],
        "e": p["cat_eye"],
        "w": p["page"],
        "g": p["gold"],
        "h": p["gold_hi"],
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
    # Animated curled ginger tail on right side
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

    # Floating tiny golden sparkle above cat during happy blink
    if frame in (13, 14, 15, 16, 17, 18):
        sy = y0 - 2 - (frame - 13) // 2
        sx = x0 + 9
        put(px, w, h, sx, sy, p["gold_hi"])
        if frame in (14, 15, 16):
            put(px, w, h, sx - 1, sy, p["gold"])
            put(px, w, h, sx + 1, sy, p["gold"])
            put(px, w, h, sx, sy - 1, p["gold"])
            put(px, w, h, sx, sy + 1, p["gold"])


def draw_scholar_desk(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    """Pixel Guild Architect / Scholar seated at observatory desk working on illuminated grimoire."""
    blink = frame in (10, 11, 22)
    hand_tap = (frame % 6) < 3
    breath = 1 if (frame % 16) >= 10 else 0

    pal = {
        "h": p["hair_0"],
        "H": p["hair_1"],
        "i": p["hair_2"],
        "s": p["skin_1"],
        "S": p["skin_2"],
        "k": p["skin_3"],
        "c": p["cloak_0"],
        "C": p["cloak_1"],
        "b": p["cloak_2"],
        "B": p["cloak_3"],
        "r": p["scarf"],
        "R": p["scarf_hi"],
        "g": p["gold"],
        "G": p["gold_hi"],
        "e": p["hair_0"],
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
    # Animated right hand writing/typing toward grimoire
    hx = x0 + 13 + (1 if hand_tap else 0)
    hy = y0 + 13 + breath
    rect(px, w, h, hx, hy, 3, 2, p["skin_2"])
    put(px, w, h, hx + 2, hy, p["gold_hi"] if hand_tap else p["skin_3"])


def render_hero(mode: str) -> None:
    w, h = 300, 98
    p = palettes(mode)
    frames: list[Image.Image] = []
    n_frames = 24

    for f in range(n_frames):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Subtle vertical divider between left identity plaque and right observatory scene
        rect(px, w, h, 152, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 153, 6, 1, h - 12, p["inner_hi"])

        # ---------------- RIGHT OBSERVATORY DIORAMA (x=154..294, y=6..92) ----------------
        dx0, dy0, dx1, dy1 = 154, 6, 294, 92
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        # Stone brick masonry texture
        for row_i, by in enumerate(range(dy0, 66, 6)):
            offset = 6 if (row_i % 2) else 0
            for bx in range(dx0 - offset, dx1, 14):
                x_s = max(dx0, bx)
                x_e = min(dx1, bx + 13)
                if x_e > x_s:
                    rect(px, w, h, x_s, by, x_e - x_s, 5, p["wall_1"])
                    if (row_i + bx // 14) % 3 == 0:
                        rect(px, w, h, x_s + 1, by + 1, max(1, x_e - x_s - 2), 3, p["wall_2"])

        # Arched Gothic Observatory Window (x=176..226, y=10..56)
        wx0, wy0, wx1, wy1 = 178, 12, 226, 56
        # Window stone frame
        rect(px, w, h, wx0 - 2, wy0 + 4, (wx1 - wx0) + 4, (wy1 - wy0) - 2, p["frame_in"])
        rect(px, w, h, wx0 - 1, wy0 + 4, (wx1 - wx0) + 2, (wy1 - wy0) - 3, p["frame_hi"])
        for yy in range(wy0, wy1):
            # Arch top curve
            inset = 0
            if yy < wy0 + 10:
                dy_arch = (wy0 + 10) - yy
                inset = int((dy_arch * dy_arch) / 7.5)
            row_t = (yy - wy0) / max(1, wy1 - wy0 - 1)
            sky_col = blend(p["sky_top"], p["sky_mid"], min(1.0, row_t * 1.6)) if row_t < 0.6 else blend(p["sky_mid"], p["sky_bot"], (row_t - 0.6) / 0.4)
            for xx in range(wx0 + inset, wx1 - inset):
                put(px, w, h, xx, yy, sky_col)
            if yy < wy0 + 10:
                put(px, w, h, wx0 + inset - 1, yy, p["frame_hi"])
                put(px, w, h, wx1 - inset, yy, p["frame_hi"])

        if mode == "dark":
            # Crescent moon
            moon_sprite = [
                "..###.",
                ".####.",
                "####..",
                "###...",
                "####..",
                ".####.",
                "..###.",
            ]
            draw_sprite(px, w, h, 211, 18, moon_sprite, {"#": p["moon"]})
            # Twinkling pixel stars
            stars = [(185, 19, 0), (196, 16, 1), (205, 23, 2), (188, 29, 2), (201, 31, 0), (218, 30, 1), (183, 38, 1)]
            for sx, sy, phase in stars:
                tw = (f // 3 + phase) % 4
                put(px, w, h, sx, sy, p["gold_hi"] if tw == 0 else (p["star"] if tw in (1, 2) else p["sky_bot"]))
            # Subtle shooting star on frames 7..12
            if 7 <= f <= 12:
                k = f - 7
                sx, sy = 186 + k * 5, 18 + k * 2
                put(px, w, h, sx, sy, p["gold_hi"])
                put(px, w, h, sx - 1, sy, p["star"])
                put(px, w, h, sx - 2, sy - 1, p["sky_bot"])
            # Distant dark citadel spires along horizon
            silhouette = hex_rgb("#0c1020")
            rect(px, w, h, 179, 46, 46, 10, silhouette)
            rect(px, w, h, 184, 39, 7, 8, silhouette)
            rect(px, w, h, 186, 35, 3, 4, silhouette)
            rect(px, w, h, 208, 41, 8, 6, silhouette)
            rect(px, w, h, 211, 37, 2, 4, silhouette)
            # Tiny warm lit tower windows
            put(px, w, h, 187, 42, p["gold"])
            put(px, w, h, 211, 44, p["gold"])
        else:
            # Daylight drifting clouds + distant guild citadel
            cloud_shift = (f // 3) % 12
            for cx, cy in ((182 + cloud_shift // 2, 20), (204 - cloud_shift // 3, 28)):
                rect(px, w, h, cx, cy, 12, 3, p["star"])
                rect(px, w, h, cx + 2, cy - 2, 7, 2, p["star"])
            citadel = hex_rgb("#7e8ea3")
            rect(px, w, h, 179, 46, 46, 10, citadel)
            rect(px, w, h, 185, 39, 7, 8, citadel)
            rect(px, w, h, 187, 35, 3, 4, citadel)
            rect(px, w, h, 209, 41, 8, 6, citadel)

        # Window mullions (crossbars) + sill
        rect(px, w, h, 202, wy0 + 1, 2, wy1 - wy0 - 1, p["frame_lo"])
        rect(px, w, h, wx0, 36, wx1 - wx0, 2, p["frame_lo"])
        rect(px, w, h, wx0 - 3, wy1, (wx1 - wx0) + 6, 3, p["wood_2"])
        rect(px, w, h, wx0 - 3, wy1, (wx1 - wx0) + 6, 1, p["wood_4"])

        # Oak Bookshelf on back-right wall (x=236..288, y=11..62)
        rect(px, w, h, 236, 11, 52, 52, p["wood_0"])
        rect(px, w, h, 238, 13, 48, 48, p["wood_1"])
        book_colors = [
            hex_rgb("#a83e32"), hex_rgb("#2e6171"), hex_rgb("#c28a36"),
            hex_rgb("#486947"), hex_rgb("#6e4473"), hex_rgb("#b85d38"),
            hex_rgb("#355078"), hex_rgb("#8c6239"),
        ]
        for s_idx, sy in enumerate((15, 30, 45)):
            # Shelf wood plank
            rect(px, w, h, 237, sy + 12, 50, 3, p["wood_3"])
            rect(px, w, h, 237, sy + 12, 50, 1, p["wood_4"])
            bx = 240
            k = s_idx * 5
            while bx < 282:
                # Leave small space for glowing potion vial on shelf 2
                if s_idx == 1 and 264 <= bx <= 274:
                    # Emerald alchemy flask
                    rect(px, w, h, 267, sy + 5, 5, 7, p["emerald"])
                    rect(px, w, h, 268, sy + 3, 3, 2, p["page"])
                    put(px, w, h, 268, sy + 7, p["gold_hi"] if (f % 8) < 4 else p["emerald"])
                    bx = 275
                    continue
                bw = 3 + (k % 2)
                bh = 9 + ((k * 3) % 3)
                bc = book_colors[k % len(book_colors)]
                rect(px, w, h, bx, sy + 12 - bh, bw, bh, bc)
                put(px, w, h, bx, sy + 12 - bh + 2, p["gold"])
                rect(px, w, h, bx + bw - 1, sy + 12 - bh, 1, bh, blend(bc, p["wood_0"], 0.45))
                bx += bw + 1
                k += 1

        # Heavy Oak Observatory Desk (x=154..294, y=64..92)
        rect(px, w, h, 154, 64, 140, 2, p["wood_4"])
        rect(px, w, h, 154, 66, 140, 3, p["wood_3"])
        rect(px, w, h, 154, 69, 140, 2, p["wood_0"])
        rect(px, w, h, 154, 71, 140, 21, p["wood_1"])
        # Carved desk panels & brass drawer pulls
        for px0 in (162, 206, 250):
            rect(px, w, h, px0, 74, 36, 13, p["wood_2"])
            rect(px, w, h, px0 + 1, 75, 34, 11, p["wood_1"])
            rect(px, w, h, px0 + 15, 79, 6, 2, p["brass"])
            put(px, w, h, px0 + 17, 79, p["brass_hi"])

        # Hanging Brass Lantern (x=166, gently swaying!)
        sway = -1 if (f % 24) < 6 else (1 if 12 <= (f % 24) < 18 else 0)
        lx = 166 + sway
        rect(px, w, h, 166, 6, 1, 13, p["brass_lo"])
        put(px, w, h, lx, 19, p["brass"])
        rect(px, w, h, lx - 3, 20, 7, 2, p["brass"])
        rect(px, w, h, lx - 2, 22, 5, 7, p["gold"])
        flame_hi = p["gold_hi"] if (f % 4) in (0, 1) else p["ember"]
        rect(px, w, h, lx - 1, 23, 3, 5, flame_hi)
        put(px, w, h, lx, 24 + (f % 2), p["star"])
        rect(px, w, h, lx - 3, 29, 7, 2, p["brass"])
        put(px, w, h, lx, 31, p["brass_lo"])

        # Apply warm Bayer-dithered lantern glow (kept neatly on stone wall in light mode so sky stays crisp)
        glow_r = 30 + (2 if (f % 6) < 3 else 0)
        glow_str = 0.52 if mode == "dark" else 0.16
        glow_clip = (dx0, dy0, dx1, 66) if mode == "dark" else (dx0, dy0, 177, 64)
        apply_bayer_glow(px, w, h, lx, 25, glow_r, p["lantern_glow"], glow_str, glow_clip)

        # Pixel Guild Architect / Scholar seated at desk
        draw_scholar_desk(px, w, h, 180, 49, f, p)

        # Open Illuminated Grimoire / Rune Slate on Desk (x=201..225, y=56..64)
        rect(px, w, h, 202, 60, 22, 4, p["wood_0"])
        rect(px, w, h, 203, 58, 9, 5, p["page"])
        rect(px, w, h, 213, 58, 9, 5, p["page"])
        # Tiny flickering rune lines on grimoire pages
        rune_c = p["glow_rune"] if (f % 6) < 3 else p["gold"]
        rect(px, w, h, 205, 59, 5, 1, rune_c)
        rect(px, w, h, 205, 61, 6, 1, p["text_mut"])
        rect(px, w, h, 215, 59, 5, 1, p["gold"])
        rect(px, w, h, 215, 61, 4, 1, rune_c)
        # Floating tiny arcane pixel spark above grimoire
        spark_y = 54 - (f % 8) // 2
        put(px, w, h, 212 + (1 if (f % 4) < 2 else 0), spark_y, rune_c)

        # Steaming Ceramic Tea Mug beside Cat (x=236..244, y=58..64)
        rect(px, w, h, 236, 58, 6, 6, p["page"])
        rect(px, w, h, 237, 59, 4, 4, p["ember"])
        put(px, w, h, 242, 60, p["page"])
        put(px, w, h, 242, 62, p["page"])
        # Rising pixel steam wisps
        for s_off in range(3):
            sy = 56 - ((f // 2 + s_off * 3) % 7)
            sx = 238 + ((sy + f // 4) % 2)
            put(px, w, h, sx, sy, p["text_sub"] if mode == "dark" else p["text_mut"])

        # Cute Ginger-Cream Pixel Cat Familiar perched on right side of desk!
        draw_pixel_cat_desk(px, w, h, 255, 51, f, p)

        # Gentle floating golden dust motes in observatory air
        motes = [(164, 44, 0), (173, 35, 3), (229, 32, 6), (250, 26, 9)]
        for mx, my, ph in motes:
            yy = my - ((f + ph) // 6) % 6
            if (f + ph) % 4 != 0:
                put(px, w, h, mx, yy, p["gold_hi"] if mode == "dark" else p["brass"])

        # ---------------- LEFT IDENTITY PLAQUE (x=10..146) ----------------
        # Top eyebrow badge
        draw_3x5(px, w, h, 13, 12, "DEPOK · GUILD OBSERVATORY", p["gold"], p["text_sh"])
        # Subtle brass rule under eyebrow
        rect(px, w, h, 13, 19, 126, 1, p["brass_lo"])
        rect(px, w, h, 13, 19, 32, 1, p["brass"])

        # Crisp 2x Pixel Title (two sculptural lines)
        draw_5x7(px, w, h, 13, 25, "Sutan Arlie", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        jw = draw_5x7(px, w, h, 13, 43, "Johan", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        # Brass pixel diamond ornament right of "Johan"
        ox = 13 + jw + 8
        rect(px, w, h, ox, 50, 32, 1, p["brass_lo"])
        put(px, w, h, ox, 49, p["brass"])
        put(px, w, h, ox, 51, p["brass"])
        put(px, w, h, ox + 1, 50, p["gold_hi"])

        # Subtitle
        draw_5x7(px, w, h, 13, 62, "Backend & Full-Stack", p["text_sub"], p["text_sh"], scale=1)
        draw_5x7(px, w, h, 13, 71, "Guild Architect", p["gold"], p["text_sh"], scale=1)

        # Core stack pixel pills
        tx = 13
        for tag in ("LARAVEL", "TS", "PGSQL", "NEXT.JS"):
            tw = measure_3x5(tag) + 6
            rect(px, w, h, tx, 82, tw, 9, p["tag_bd"])
            rect(px, w, h, tx + 1, 83, tw - 2, 7, p["tag_bg"])
            draw_3x5(px, w, h, tx + 3, 84, tag, p["text"])
            tx += tw + 3

        frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))

    out = ASSETS / f"hero-{mode}.png"
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=125,
        loop=0,
        optimize=True,
    )
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)} frames)")


# ---------------------------------------------------------------------------
# 2. ANIMATED 3-SLIDE JRPG FANTASY DIALOG BOX (WITH TALKING PORTRAIT + PEEKING CAT)
# ---------------------------------------------------------------------------
def draw_portrait_box(
    px,
    w: int,
    h: int,
    x0: int,
    y0: int,
    talking: bool,
    talk_open: bool,
    blinking: bool,
    ear_twitch: bool,
    p: dict[str, tuple[int, int, int]],
) -> None:
    """34x32 framed JRPG character portrait of Scholar Sutan + tiny pixel cat peeking at bottom-right."""
    pw, ph = 34, 32
    rect(px, w, h, x0 - 1, y0 - 1, pw + 2, ph + 2, p["brass"])
    rect(px, w, h, x0, y0, pw, ph, p["frame_in"])
    rect(px, w, h, x0 + 1, y0 + 1, pw - 2, ph - 2, p["sky_mid"])
    # Subtle starry (dark) or sunlit cloud (light) portrait sky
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
        "h": p["hair_0"],
        "H": p["hair_1"],
        "i": p["hair_2"],
        "s": p["skin_0"],
        "S": p["skin_1"],
        "k": p["skin_2"],
        "K": p["skin_3"],
        "c": p["cloak_0"],
        "C": p["cloak_1"],
        "b": p["cloak_2"],
        "B": p["cloak_3"],
        "r": p["scarf"],
        "R": p["scarf_hi"],
        "g": p["gold"],
        "G": p["gold_hi"],
        "w": p["page"],
        "m": p["ember"],
    }

    if blinking:
        eyes_1 = ".....hHSkkhhkkkhhkkSH....."
        eyes_2 = ".....hHSkkkkkkkkkkkSH....."
    else:
        eyes_1 = ".....hHSkkwHkkkwHkkSH....."
        eyes_2 = ".....hHSkkhHkkkhHkkSH....."

    if talking and talk_open:
        mouth_1 = "......hHSkkkhshkkkSH......"
        mouth_2 = ".......hHSkkkskkkSH......."
    else:
        mouth_1 = "......hHSkkkSSSkkkSH......"
        mouth_2 = ".......hHSkkkkkkkSH......."

    bust = [
        ".......hhhHHHHHHhh........",
        ".....hhHHiiiHHHHHHHh......",
        "....hHHiiiHHHHHHHHHHh.....",
        "...hHHHiHHhHHhhHHHHHHh....",
        "...hHHHhHkkhkHkkkkhHHh....",
        "...hHHhkKkkkkkkKkkkhHh....",
        "....hHSkkkkkkkkkkkkSH.....",
        eyes_1,
        eyes_2,
        ".....hHSkkkkkSkkkkkSH.....",
        "......hHSkkkkkkkkkSH......",
        mouth_1,
        mouth_2,
        "........hHSSkkkSSH........",
        ".....cccrrRRRRRRrrccc.....",
        "...ccCbbbrRRRRRRrbbbCcc...",
        "..cCCbbbbCrGGRRGrbbbbCCc..",
        ".cCCbbbbBCgGGrrGgCBbbbbCCc",
        ".cCbbbbbBCgggggggCBbbbbbCc",
        "cCCbbbbbBCbbbbbbbCBbbbbbCC",
    ]
    draw_sprite(px, w, h, x0 + 2, y0 + 10, bust, pal)

    # Tiny cute pixel cat peeking up in bottom-right corner of the portrait frame!
    cat_pal = {
        "0": p["cat_0"],
        "2": p["cat_2"],
        "3": p["cat_3"],
        "c": p["cat_cr"],
        "e": p["cat_eye"],
        "n": p["cat_nose"],
        "w": p["page"],
    }
    top_ears = ".02...02." if not ear_twitch else "..02..02."
    cat_peek = [
        top_ears,
        "023000230",
        "022323220",
        "02we2ew20",
        "02ccncc20",
    ]
    draw_sprite(px, w, h, x0 + 23, y0 + 26, cat_peek, cat_pal)


def render_dialog(mode: str) -> None:
    w, h = 300, 48
    p = palettes(mode)

    slides = [
        (
            "Welcome, traveler. I'm Sutan Arlie Johan,",
            "a Backend & Full-Stack Builder from Depok.",
        ),
        (
            "Web Developer Intern at PT Kamiko Cipta",
            "Solusi, building Laravel & TypeScript apps.",
        ),
        (
            "Check the Quest Board below for live work,",
            "or summon me via Email & LinkedIn anytime.",
        ),
    ]

    frames: list[Image.Image] = []
    durations: list[int] = []

    for s_idx, (line1, line2) in enumerate(slides):
        total_chars = len(line1) + len(line2)
        # Typewriter steps (~5 chars per frame for crisp JRPG cadence)
        step_size = 5
        char_counts = list(range(step_size, total_chars, step_size)) + [total_chars]

        # Typing phase
        for t_i, shown in enumerate(char_counts):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"])

            # Floating Speaker Nameplate bar at top-left
            np_text = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_text) + 10
            rect(px, w, h, 10, 0, np_w, 9, p["frame_out"])
            rect(px, w, h, 11, 1, np_w - 2, 7, p["brass"])
            rect(px, w, h, 12, 2, np_w - 4, 5, p["bg_deep"])
            draw_3x5(px, w, h, 15, 2, np_text, p["gold_hi"] if mode == "dark" else p["gold"])

            # Portrait talking while text reveals
            draw_portrait_box(
                px, w, h, 10, 11,
                talking=(shown < total_chars),
                talk_open=(t_i % 2 == 0),
                blinking=False,
                ear_twitch=(t_i == 4),
                p=p,
            )

            # Reveal lines
            s1 = line1[: min(shown, len(line1))]
            s2 = line2[: max(0, shown - len(line1))]
            draw_5x7(px, w, h, 52, 15, s1, p["text"], p["text_sh"], scale=1)
            if s2:
                draw_5x7(px, w, h, 52, 26, s2, p["text"], p["text_sh"], scale=1)

            # Slide progress pips (bottom-right)
            for pip in range(3):
                px_c = 258 + pip * 6
                col = p["gold"] if pip == s_idx else p["frame_lo"]
                rect(px, w, h, px_c, 40, 3, 3, col)
                if pip == s_idx:
                    put(px, w, h, px_c + 1, 41, p["gold_hi"])

            frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))
            durations.append(70)

        # Reading hold phase (10 frames * 360ms = 3.6s with blinking portrait & bouncing gold ▼)
        for h_i in range(10):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"])

            np_text = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_text) + 10
            rect(px, w, h, 10, 0, np_w, 9, p["frame_out"])
            rect(px, w, h, 11, 1, np_w - 2, 7, p["brass"])
            rect(px, w, h, 12, 2, np_w - 4, 5, p["bg_deep"])
            draw_3x5(px, w, h, 15, 2, np_text, p["gold_hi"] if mode == "dark" else p["gold"])

            draw_portrait_box(
                px, w, h, 10, 11,
                talking=False,
                talk_open=False,
                blinking=(h_i in (4, 8)),
                ear_twitch=(h_i == 6),
                p=p,
            )

            draw_5x7(px, w, h, 52, 15, line1, p["text"], p["text_sh"], scale=1)
            draw_5x7(px, w, h, 52, 26, line2, p["text"], p["text_sh"], scale=1)

            # Slide progress pips
            for pip in range(3):
                px_c = 258 + pip * 6
                col = p["gold"] if pip == s_idx else p["frame_lo"]
                rect(px, w, h, px_c, 40, 3, 3, col)
                if pip == s_idx:
                    put(px, w, h, px_c + 1, 41, p["gold_hi"])

            # Classic bouncing golden JRPG continue triangle (▼)
            cy = 39 + (1 if (h_i % 2) == 1 else 0)
            cx = 280
            tri = [
                "#####",
                ".###.",
                "..#..",
            ]
            draw_sprite(px, w, h, cx, cy + 1, tri, {"#": p["text_sh"]})
            draw_sprite(px, w, h, cx, cy, tri, {"#": p["gold_hi"] if (h_i % 2 == 0) else p["gold"]})

            frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))
            durations.append(360)

    out = ASSETS / f"dialog-{mode}.png"
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)} frames)")


# ---------------------------------------------------------------------------
# 3. FEATURED QUEST: MAU'S KITCHEN ANIMATED PIXEL TAVERN-KITCHEN DIORAMA
# ---------------------------------------------------------------------------
def render_maus_kitchen(mode: str) -> None:
    w, h = 300, 71
    p = palettes(mode)
    frames: list[Image.Image] = []
    n_frames = 24

    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consola.ttf", "cour.ttf"), 14)

    for f in range(n_frames):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Vertical divider before pixel diorama
        rect(px, w, h, 164, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 165, 6, 1, h - 12, p["inner_hi"])

        # ---------------- RIGHT PIXEL KITCHEN TAVERN DIORAMA (x=166..294, y=6..65) ----------------
        dx0, dy0, dx1, dy1 = 166, 6, 294, 65
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        for ri, by in enumerate(range(dy0, 44, 5)):
            off = 5 if (ri % 2) else 0
            for bx in range(dx0 - off, dx1, 12):
                xs, xe = max(dx0, bx), min(dx1, bx + 11)
                if xe > xs:
                    rect(px, w, h, xs, by, xe - xs, 4, p["wall_1"])

        # Hanging copper pans rail (top-left of kitchen)
        rect(px, w, h, 171, 11, 34, 2, p["frame_lo"])
        for pan_x, pan_r in ((179, 4), (195, 5)):
            rect(px, w, h, pan_x, 13, 1, 5, p["brass_lo"])
            rect(px, w, h, pan_x - pan_r // 2, 18, pan_r + 1, pan_r + 1, p["ember"])
            rect(px, w, h, pan_x - pan_r // 2 + 1, 19, max(1, pan_r - 1), max(1, pan_r - 1), p["brass"])
            put(px, w, h, pan_x - pan_r // 2 + 1, 19, p["brass_hi"])

        # Brick Hearth Oven centered behind QUEUE cooking station (x=211..251, y=10..42)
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

        # Small spice shelf on top-right wall (x=257..288, y=14..24)
        rect(px, w, h, 257, 22, 31, 2, p["wood_3"])
        for jx, jc in ((260, p["emerald"]), (267, p["ember"]), (274, p["gold"]), (281, p["cloak_3"])):
            rect(px, w, h, jx, 16, 4, 6, jc)
            rect(px, w, h, jx + 1, 14, 2, 2, p["page"])

        # Kitchen Service Counter (x=166..294, y=42..65)
        rect(px, w, h, 166, 42, 128, 2, p["wood_4"])
        rect(px, w, h, 166, 44, 128, 3, p["wood_3"])
        rect(px, w, h, 166, 47, 128, 18, p["wood_1"])

        # 3 Order Pipeline Stations on Counter: MENU -> QUEUE -> SERVED
        active_stage = (f // 8) % 3
        stations = [
            (171, "MENU", p["cloak_3"]),
            (214, "QUEUE", p["ember"]),
            (257, "SERVED", p["emerald"]),
        ]
        for st_i, (sx, label, st_col) in enumerate(stations):
            is_act = (st_i == active_stage)
            # Serving tray / wooden board (34px wide)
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
                for w_i in range(3):
                    sy = 30 - ((f // 2 + w_i * 2) % 6)
                    put(px, w, h, sx + 13 + w_i * 4, sy, p["page"])
            else:
                rect(px, w, h, sx + 10, 34, 14, 4, p["gold"])
                rect(px, w, h, sx + 12, 31, 10, 3, p["gold_hi"] if is_act else p["gold"])
                rect(px, w, h, sx + 16, 29, 2, 2, p["gold_hi"])
                if is_act and (f % 4) < 2:
                    put(px, w, h, sx + 25, 30, p["gold_hi"])
                    put(px, w, h, sx + 8, 31, p["gold_hi"])

            # Glowing status lamp & generously padded pixel plaque (34px wide)
            rect(px, w, h, sx, 51, 34, 10, p["bg_deep"])
            rect(px, w, h, sx + 1, 52, 32, 8, p["bg_panel"])
            lamp = p["gold_hi"] if is_act else st_col
            rect(px, w, h, sx + 15, 49, 4, 2, lamp)
            lw = measure_3x5(label)
            draw_3x5(px, w, h, sx + 17 - lw // 2, 54, label, p["gold_hi"] if (is_act and mode == "dark") else (p["gold"] if is_act else p["text_sub"]))

        # Connecting animated gold pulse dots between stations
        for ax in (206, 249):
            rect(px, w, h, ax, 55, 7, 1, p["brass_lo"])
            pulse_x = ax + ((f // 2) % 7)
            put(px, w, h, pulse_x, 55, p["gold_hi"])

        # ---------------- LEFT QUEST PLAQUE (x=12..158) ----------------
        # Emerald LIVE REALM pixel badge
        badge_txt = "LIVE REALM"
        bw = measure_3x5(badge_txt) + 12
        rect(px, w, h, 12, 10, bw, 9, p["emerald"])
        rect(px, w, h, 13, 11, bw - 2, 7, p["emerald_bg"])
        # Pulsing emerald live dot
        dot_c = p["gold_hi"] if (f % 8) < 2 else p["emerald"]
        rect(px, w, h, 15, 13, 3, 3, dot_c)
        draw_3x5(px, w, h, 20, 12, badge_txt, p["emerald"])

        # Crisp 2x pixel title "Mau's Kitchen" (13 chars, fits 146px cleanly!)
        draw_5x7(px, w, h, 12, 23, "Mau's Kitchen", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)

        # Bottom pixel tags (generous clearance before x=164 divider)
        tx = 12
        for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
            tw = measure_3x5(tag) + 4
            rect(px, w, h, tx, 55, tw, 9, p["tag_bd"])
            rect(px, w, h, tx + 1, 56, tw - 2, 7, p["tag_bg"])
            draw_3x5(px, w, h, tx + 2, 57, tag, p["text"])
            tx += tw + 2

        # Upscale crisp 4x nearest-neighbor, then overlay clean Octopath HD-2D body description
        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        # Domain label beside LIVE REALM badge
        draw.text((12 * SCALE + bw * SCALE + 14, 10 * SCALE + 9), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
        # Crisp readable description matching Octopath HD-2D hybrid typography
        draw.text(
            (12 * SCALE, 40 * SCALE - 2),
            "Customer menu discovery, structured ordering, and daily",
            fill=p["text_sub"],
            font=font_body,
        )
        draw.text(
            (12 * SCALE, 40 * SCALE + 22),
            "kitchen admin operations running live in production.",
            fill=p["text_sub"],
            font=font_body,
        )
        frames.append(hi)

    out = ASSETS / f"project-maus-kitchen-{mode}.png"
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=125,
        loop=0,
        optimize=True,
    )
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)} frames)")


def main() -> None:
    targets = set(sys.argv[1:]) or {"hero", "dialog", "maus"}
    for mode in ("dark", "light"):
        if "hero" in targets:
            render_hero(mode)
        if "dialog" in targets:
            render_dialog(mode)
        if "maus" in targets:
            render_maus_kitchen(mode)


if __name__ == "__main__":
    main()
