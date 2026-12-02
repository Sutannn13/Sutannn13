#!/usr/bin/env python3
"""Render 20 museum-grade 32-bit High-Bit JRPG pixel-art APNGs into assets/rpg-v2/.

Uses a refined 3x nearest-neighbor pixel grid (zero anti-alias blur, ~78% finer pixel
craftsmanship than 4x — matching Sea of Stars / Octopath / Owlboy density) while keeping
every lossless APNG lightweight (< 250 KB) for instant GitHub README loading.

Produces 20 dual-theme animated PNGs:
  1. hero-{dark,light}.png                  (1200x396, 24f) 32-bit Observatory, Scholar & Pixel Cat
  2. dialog-{dark,light}.png                (1200x192, 81f) SUTAN · GUILD ARCHITECT 3-slide RPG Dialog
  3. architecture-{dark,light}.png          (1200x414, 24f) Living Mana Conduits & 3 Arcane Workstations
  4. project-maus-kitchen-{dark,light}.png  (1200x288, 24f) Cozy 32-bit Tavern-Kitchen, Hearth & Cat
  5. project-skill-path-{dark,light}.png    (684x294,  24f) Runic Skill Obelisks & Radiant Crystal
  6. project-solar-ar-{dark,light}.png      (498x294,  24f) Banded Planet, 3 Orbiting Moons & Comet
  7. project-press-release-{dark,light}.png (381x237,  24f) Animated Writing Quill & Illuminated Scroll
  8. project-fresh-fish-{dark,light}.png    (381x237,  24f) Market Fish Crate, Glinting Coins & Ripples
  9. project-hmti-{dark,light}.png          (381x237,  24f) Waving Informatics Guild Banner & Twin Torches
 10. footer-{dark,light}.png                (1200x252, 24f) Layered Castle Horizon, Brazier & Stargazing Cat
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "rpg-v2"
SCALE = 3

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
    t = max(0.0, min(1.0, t))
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


def draw_sparkle(px, w: int, h: int, cx: int, cy: int, size: int, hi: tuple[int, int, int], mid: tuple[int, int, int]) -> None:
    """Crisp 16/32-bit four-point pixel star glint."""
    put(px, w, h, cx, cy, hi)
    if size >= 1:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            put(px, w, h, cx + dx, cy + dy, mid)
    if size >= 2:
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            put(px, w, h, cx + dx, cy + dy, mid)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            put(px, w, h, cx + dx, cy + dy, hi)


def draw_jrpg_frame(
    px, w: int, h: int, p: dict[str, tuple[int, int, int]], outer_bg: tuple[int, int, int],
    ornate_mid_rivets: bool = True,
) -> None:
    """Upgraded 32-bit Octopath/Sea-of-Stars double-bezel stone/walnut & gilded brass frame."""
    rect(px, w, h, 0, 0, w, h, outer_bg)
    rect(px, w, h, 3, 1, w - 6, h - 2, p["bg"])
    rect(px, w, h, 1, 3, w - 2, h - 6, p["bg"])
    rect(px, w, h, 2, 2, w - 4, h - 4, p["bg"])

    # Outer outline (stepped 2px chamfer corners)
    for x in range(4, w - 4):
        put(px, w, h, x, 0, p["frame_out"])
        put(px, w, h, x, h - 1, p["frame_out"])
        put(px, w, h, x, 1, p["frame_hi"])
        put(px, w, h, x, h - 2, p["frame_lo"])
        put(px, w, h, x, 2, p["frame_mid"])
        put(px, w, h, x, h - 3, p["frame_in"])
    for y in range(4, h - 4):
        put(px, w, h, 0, y, p["frame_out"])
        put(px, w, h, w - 1, y, p["frame_out"])
        put(px, w, h, 1, y, p["frame_hi"])
        put(px, w, h, w - 2, y, p["frame_lo"])
        put(px, w, h, 2, y, p["frame_mid"])
        put(px, w, h, w - 3, y, p["frame_in"])

    for cx, cy in (
        (3, 1), (2, 1), (1, 2), (1, 3),
        (w - 4, 1), (w - 3, 1), (w - 2, 2), (w - 2, 3),
        (3, h - 2), (2, h - 2), (1, h - 3), (1, h - 4),
        (w - 4, h - 2), (w - 3, h - 2), (w - 2, h - 3), (w - 2, h - 4),
    ):
        put(px, w, h, cx, cy, p["frame_out"])

    # Inner shadow groove + subtle recessed bevel
    for x in range(5, w - 5):
        put(px, w, h, x, 3, p["frame_in"])
        put(px, w, h, x, h - 4, p["frame_in"])
        put(px, w, h, x, 4, p["inner_hi"])
        put(px, w, h, x, h - 5, p["inner_lo"])
    for y in range(5, h - 5):
        put(px, w, h, 3, y, p["frame_in"])
        put(px, w, h, w - 4, y, p["frame_in"])
        put(px, w, h, 4, y, p["inner_hi"])
        put(px, w, h, w - 5, y, p["inner_lo"])

    # Subtle top-edge ambient stone/parchment highlight band inside frame
    for x in range(6, w - 6):
        put(px, w, h, x, 5, blend(p["bg"], p["inner_hi"], 0.45))

    # Four ornate gilded brass corner brackets with double filigree
    for cx, cy, dx, dy in ((2, 2, 1, 1), (w - 3, 2, -1, 1), (2, h - 3, 1, -1), (w - 3, h - 3, -1, -1)):
        put(px, w, h, cx, cy, p["brass_hi"])
        put(px, w, h, cx + dx, cy, p["brass_hi"])
        put(px, w, h, cx, cy + dy, p["brass_hi"])
        put(px, w, h, cx + dx, cy + dy, p["brass"])
        for step in (2, 3, 4):
            c_br = p["brass"] if step < 4 else p["brass_lo"]
            put(px, w, h, cx + step * dx, cy, c_br)
            put(px, w, h, cx, cy + step * dy, c_br)
        put(px, w, h, cx + 2 * dx, cy + dy, p["brass_hi"])
        put(px, w, h, cx + dx, cy + 2 * dy, p["brass_hi"])
        put(px, w, h, cx + 2 * dx, cy + 2 * dy, p["brass_lo"])

    # Subtle centered top/bottom brass diamond clasp on wide frames
    if ornate_mid_rivets and w >= 240:
        mx = w // 2
        for yy in (1, h - 2):
            put(px, w, h, mx - 2, yy, p["brass_lo"])
            put(px, w, h, mx - 1, yy, p["brass"])
            put(px, w, h, mx, yy, p["brass_hi"])
            put(px, w, h, mx + 1, yy, p["brass"])
            put(px, w, h, mx + 2, yy, p["brass_lo"])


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
            falloff = (1.0 - math.sqrt(d2) / radius) ** 1.5
            amt = falloff * strength
            step = amt * 4.0
            q = (int(step) + (1 if (step - int(step)) > bayer[yy & 1][xx & 1] else 0)) / 4.0
            if q > 0.01:
                px[xx, yy] = blend(px[xx, yy], glow_col, min(0.75, q))


def palettes(mode: str) -> dict[str, tuple[int, int, int]]:
    if mode == "dark":
        return {
            "canvas": hex_rgb("#0d1117"),
            "bg": hex_rgb("#141824"),
            "bg_deep": hex_rgb("#0f121b"),
            "bg_panel": hex_rgb("#181d2c"),
            "frame_out": hex_rgb("#080a10"),
            "frame_hi": hex_rgb("#525e7d"),
            "frame_mid": hex_rgb("#353e56"),
            "frame_lo": hex_rgb("#232a3c"),
            "frame_in": hex_rgb("#0b0e16"),
            "inner_hi": hex_rgb("#262e42"),
            "inner_lo": hex_rgb("#0f131e"),
            "brass_hi": hex_rgb("#fff0b5"),
            "brass": hex_rgb("#dba446"),
            "brass_lo": hex_rgb("#875c1d"),
            "text": hex_rgb("#f5eedc"),
            "text_sub": hex_rgb("#c4bba7"),
            "text_mut": hex_rgb("#9a9384"),
            "text_sh": hex_rgb("#090b12"),
            "gold": hex_rgb("#f0b954"),
            "gold_hi": hex_rgb("#fff2c2"),
            "ember": hex_rgb("#e57a52"),
            "crimson": hex_rgb("#c9533e"),
            "emerald": hex_rgb("#68c992"),
            "emerald_bg": hex_rgb("#162c24"),
            "tag_bg": hex_rgb("#1b2133"),
            "tag_bd": hex_rgb("#3e4966"),
            "wall_0": hex_rgb("#101420"),
            "wall_1": hex_rgb("#161c2c"),
            "wall_2": hex_rgb("#1f273c"),
            "sky_top": hex_rgb("#080c1a"),
            "sky_mid": hex_rgb("#131c38"),
            "sky_bot": hex_rgb("#25335c"),
            "hill_0": hex_rgb("#19213a"),
            "hill_1": hex_rgb("#11172a"),
            "hill_2": hex_rgb("#1c2540"),
            "parapet": hex_rgb("#27304a"),
            "parapet_hi": hex_rgb("#3e4a6e"),
            "moon": hex_rgb("#faebb8"),
            "star": hex_rgb("#f7f1e1"),
            "wood_0": hex_rgb("#211310"),
            "wood_1": hex_rgb("#3a2218"),
            "wood_2": hex_rgb("#5c3622"),
            "wood_3": hex_rgb("#855233"),
            "wood_4": hex_rgb("#b57648"),
            "cloak_0": hex_rgb("#0f1726"),
            "cloak_1": hex_rgb("#1b2a45"),
            "cloak_2": hex_rgb("#2b436b"),
            "cloak_3": hex_rgb("#476a9e"),
            "scarf": hex_rgb("#c75436"),
            "scarf_hi": hex_rgb("#eb845e"),
            "skin_0": hex_rgb("#7a4a38"),
            "skin_1": hex_rgb("#b57a5c"),
            "skin_2": hex_rgb("#dfa986"),
            "skin_3": hex_rgb("#f7d0b5"),
            "hair_0": hex_rgb("#0c0e17"),
            "hair_1": hex_rgb("#1c2133"),
            "hair_2": hex_rgb("#353e59"),
            "cat_0": hex_rgb("#522616"),
            "cat_1": hex_rgb("#a85226"),
            "cat_2": hex_rgb("#e0823a"),
            "cat_3": hex_rgb("#f7b765"),
            "cat_cr": hex_rgb("#fcf0d7"),
            "cat_nose": hex_rgb("#f08e8e"),
            "cat_eye": hex_rgb("#68c992"),
            "page": hex_rgb("#f2e8ce"),
            "glow_rune": hex_rgb("#6be3d1"),
            "lantern_glow": hex_rgb("#f7b748"),
            "steel_0": hex_rgb("#1f2638"),
            "steel_1": hex_rgb("#3b4763"),
            "steel_2": hex_rgb("#68789c"),
            "steel_3": hex_rgb("#b0bedb"),
            "water_0": hex_rgb("#163042"),
            "water_1": hex_rgb("#24526e"),
            "water_2": hex_rgb("#4c96b0"),
        }
    return {
        "canvas": hex_rgb("#ffffff"),
        "bg": hex_rgb("#f6efe0"),
        "bg_deep": hex_rgb("#ebe1cc"),
        "bg_panel": hex_rgb("#faf4e8"),
        "frame_out": hex_rgb("#4a331d"),
        "frame_hi": hex_rgb("#b08a5d"),
        "frame_mid": hex_rgb("#8c6840"),
        "frame_lo": hex_rgb("#694a2b"),
        "frame_in": hex_rgb("#3d2916"),
        "inner_hi": hex_rgb("#fffbf2"),
        "inner_lo": hex_rgb("#ded1b6"),
        "brass_hi": hex_rgb("#fae093"),
        "brass": hex_rgb("#c48a2b"),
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
        "wall_0": hex_rgb("#d4c5a8"),
        "wall_1": hex_rgb("#e0d3b8"),
        "wall_2": hex_rgb("#ede2cb"),
        "sky_top": hex_rgb("#6396c7"),
        "sky_mid": hex_rgb("#9bc2de"),
        "sky_bot": hex_rgb("#f5e2ba"),
        "hill_0": hex_rgb("#c9b796"),
        "hill_1": hex_rgb("#b59f7c"),
        "hill_2": hex_rgb("#9e8664"),
        "parapet": hex_rgb("#856d4f"),
        "parapet_hi": hex_rgb("#a88c68"),
        "moon": hex_rgb("#fff6d4"),
        "star": hex_rgb("#ffffff"),
        "wood_0": hex_rgb("#362014"),
        "wood_1": hex_rgb("#543421"),
        "wood_2": hex_rgb("#784d30"),
        "wood_3": hex_rgb("#9e6b43"),
        "wood_4": hex_rgb("#c99361"),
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
        "cat_0": hex_rgb("#522616"),
        "cat_1": hex_rgb("#a85226"),
        "cat_2": hex_rgb("#e0823a"),
        "cat_3": hex_rgb("#f7b765"),
        "cat_cr": hex_rgb("#fff4dd"),
        "cat_nose": hex_rgb("#e07a7a"),
        "cat_eye": hex_rgb("#1c6940"),
        "page": hex_rgb("#fffaf0"),
        "glow_rune": hex_rgb("#1f8278"),
        "lantern_glow": hex_rgb("#f5c25b"),
        "steel_0": hex_rgb("#3d4659"),
        "steel_1": hex_rgb("#5e6a82"),
        "steel_2": hex_rgb("#8694b0"),
        "steel_3": hex_rgb("#c4cedf"),
        "water_0": hex_rgb("#3b738f"),
        "water_1": hex_rgb("#5c9cb8"),
        "water_2": hex_rgb("#9cd2e3"),
    }


def load_font(names: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for d in (Path("C:/Windows/Fonts"), Path("/usr/share/fonts")):
        for n in names:
            fp = d / n
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=size)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# 1. HERO OBSERVATORY 32-BIT DIORAMA (400x132 -> 1200x396)
# ---------------------------------------------------------------------------
def draw_32bit_cat(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    """Expressive 32-bit ginger-cream pixel cat familiar on tasseled velvet cushion."""
    tail_phase = (frame // 3) % 8
    ear_twitch = frame in (5, 6, 17, 18)
    happy_blink = frame in (12, 13, 14, 15)
    head_tilt = 1 if frame in (13, 14, 15, 16) else 0
    bob = 1 if (frame % 12) >= 7 else 0

    # Plush tasseled crimson-and-gold velvet pillow
    rect(px, w, h, x0 + 1, y0 + 18, 22, 5, p["scarf"])
    rect(px, w, h, x0 + 2, y0 + 17, 20, 2, p["scarf_hi"])
    rect(px, w, h, x0 + 1, y0 + 22, 22, 1, p["wood_0"])
    rect(px, w, h, x0 + 0, y0 + 19, 2, 3, p["gold"])
    rect(px, w, h, x0 + 22, y0 + 19, 2, 3, p["gold"])
    put(px, w, h, x0 + 0, y0 + 19, p["gold_hi"])
    put(px, w, h, x0 + 23, y0 + 19, p["gold_hi"])

    pal = {
        "0": p["cat_0"], "1": p["cat_1"], "2": p["cat_2"], "3": p["cat_3"],
        "c": p["cat_cr"], "n": p["cat_nose"], "e": p["cat_eye"], "w": p["page"],
        "g": p["gold"], "h": p["gold_hi"], "r": p["crimson"],
    }
    ear_top = "...020......020..." if not ear_twitch else "....020.....020..."
    eye_1 = "...022w02220w220.." if not happy_blink else "...0222222222220.."
    eye_2 = "...022e02n20e220.." if not happy_blink else "...022002n200220.."
    head = [
        ear_top,
        "...0230000000230..",
        "...0223212123220..",
        "..023222121222320.",
        eye_1,
        eye_2,
        "..0223ccccccc3220.",
        "...022ccccccc220..",
    ]
    body = [
        "....01rrghgrr10...",
        "...0232ccccc2320..",
        "..0223ccccccc3220.",
        "..0212ccccccc2120.",
        "..0222ccccccc2220.",
        "..0212cc000cc2120.",
        "...01ccc000ccc10..",
        "...0000000000000..",
    ]
    draw_sprite(px, w, h, x0 + 2, y0 + 2 + bob + head_tilt, head, pal)
    draw_sprite(px, w, h, x0 + 2, y0 + 10 + bob, body, pal)
    # Tiny delicate pixel whiskers
    put(px, w, h, x0 + 2, y0 + 7 + bob + head_tilt, p["cat_cr"])
    put(px, w, h, x0 + 20, y0 + 7 + bob + head_tilt, p["cat_cr"])

    # Smooth 8-phase swishing fluffy ginger tail with cream tip
    tail_paths = [
        [(18, 16), (20, 15), (21, 13), (22, 11), (21, 9), (20, 8)],
        [(18, 16), (20, 15), (22, 14), (23, 12), (23, 10), (22, 9)],
        [(18, 16), (20, 16), (22, 15), (23, 13), (24, 11), (23, 10)],
        [(18, 16), (20, 15), (22, 14), (23, 12), (23, 10), (22, 9)],
        [(18, 16), (20, 15), (21, 13), (22, 11), (21, 9), (20, 8)],
        [(18, 16), (19, 14), (20, 12), (20, 10), (19, 8), (18, 7)],
        [(18, 16), (19, 14), (20, 12), (21, 10), (20, 8), (19, 7)],
        [(18, 16), (20, 15), (21, 13), (21, 11), (20, 9), (19, 8)],
    ][tail_phase]
    for idx, (tx, ty) in enumerate(tail_paths):
        col = p["cat_cr"] if idx == len(tail_paths) - 1 else (p["cat_3"] if idx % 2 else p["cat_2"])
        rect(px, w, h, x0 + tx, y0 + ty + bob, 2, 2, p["cat_0"])
        put(px, w, h, x0 + tx, y0 + ty + bob, col)

    # Rising golden purr-sparkles during happy blink!
    if 12 <= frame <= 19:
        sy = y0 - 1 - (frame - 12) // 2
        draw_sparkle(px, w, h, x0 + 13, sy, 1 if frame in (13, 14, 15, 16) else 0, p["gold_hi"], p["gold"])


def draw_32bit_scholar(px, w: int, h: int, x0: int, y0: int, frame: int, p: dict[str, tuple[int, int, int]]) -> None:
    """Richly shaded 32-bit JRPG Guild Scholar at desk with lantern rim-light & writing motion."""
    blink = frame in (9, 10, 21)
    hand_tap = (frame % 6) < 3
    breath = 1 if (frame % 14) >= 8 else 0
    pal = {
        "h": p["hair_0"], "H": p["hair_1"], "i": p["hair_2"],
        "s": p["skin_0"], "S": p["skin_1"], "k": p["skin_2"], "K": p["skin_3"],
        "c": p["cloak_0"], "C": p["cloak_1"], "b": p["cloak_2"], "B": p["cloak_3"],
        "r": p["scarf"], "R": p["scarf_hi"], "g": p["gold"], "G": p["gold_hi"], "w": p["page"],
    }
    e1 = ".....hHSkkkhhkkkhkH...." if blink else ".....hHSkkkwHkkkwkH...."
    e2 = ".....hHSkkkkkkkkkkH...." if blink else ".....hHSkkkhHkkkhkH...."
    rows = [
        "......hhhHHHHHhh.......",
        "....hhHHiiiHHHHHHh.....",
        "...hHHiiiHHHHHHHHHh....",
        "..hHHiHHhhHHhhHHHHh....",
        "..hHHhHkkhKkHkkkkhHh...",
        "...hHSkkKkkkkkkkkkH....",
        e1,
        e2,
        ".....hHSkkkkkSkkkkH....",
        "......hHSkkkkkkkkH.....",
        ".......hHSSkkkkSH......",
        "....cccrrRRRRRRrrcc....",
        "..ccCbbbrRRRRRRrbbCcc..",
        ".cCCbbbbCrGGRRGrbbbCCc.",
        "cCCbbbbbBgGGrrGgbbbbCCc",
        "cCbbbbbbBgggggggbbbbbCc",
        "cCbbbbbbBbbbbbbbBbbbbCc",
        "cCCbbbbBBbbbbbbbBBbbbCc",
        ".cCCbbbCCbbbbbbbCCbbCc.",
        "..cCCCCcCbbbbbbbCcCCc..",
    ]
    draw_sprite(px, w, h, x0, y0 + breath, rows, pal)
    # Lantern warm rim highlight on left shoulder & hair edge
    for ry in (3, 4, 12, 13, 14):
        put(px, w, h, x0 + 2, y0 + ry + breath, p["gold"])
    # Animated hand holding a golden glowing quill pen over the grimoire
    hx = x0 + 18 + (1 if hand_tap else 0)
    hy = y0 + 18 + breath
    rect(px, w, h, hx, hy, 4, 2, p["skin_2"])
    put(px, w, h, hx + 3, hy - 1, p["gold_hi"])
    put(px, w, h, hx + 4, hy - 2, p["gold"])
    put(px, w, h, hx + 5, hy - 3, p["page"])


def render_hero(mode: str) -> None:
    w, h = 400, 132
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_sub = load_font(("segoeuib.ttf", "segoeui.ttf"), 19)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Ornate carved divider column between Identity Plaque (x=6..198) and Observatory (x=200..394)
        rect(px, w, h, 198, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 199, 6, 1, h - 12, p["brass_lo"])
        rect(px, w, h, 200, 6, 1, h - 12, p["inner_hi"])
        put(px, w, h, 199, 14, p["brass_hi"])
        put(px, w, h, 199, h - 15, p["brass_hi"])

        # ---------------- RIGHT 32-BIT OBSERVATORY DIORAMA (x=201..394, y=6..126) ----------------
        dx0, dy0, dx1, dy1 = 201, 6, 394, 126
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        # Rich weathered stone masonry courses
        for row_i, by in enumerate(range(dy0, 90, 7)):
            offset = 8 if (row_i % 2) else 0
            for bx in range(dx0 - offset, dx1, 18):
                xs, xe = max(dx0, bx), min(dx1, bx + 17)
                if xe > xs:
                    rect(px, w, h, xs, by, xe - xs, 6, p["wall_1"])
                    if (row_i * 3 + bx // 18) % 4 == 0:
                        rect(px, w, h, xs + 1, by + 1, max(1, xe - xs - 2), 4, p["wall_2"])
                        put(px, w, h, xs + 1, by + 1, blend(p["wall_2"], p["frame_hi"], 0.35))

        # Tall Gothic Arched Observatory Window (x=232..302, y=13..78)
        wx0, wy0, wx1, wy1 = 232, 13, 302, 78
        rect(px, w, h, wx0 - 3, wy0 + 6, (wx1 - wx0) + 6, (wy1 - wy0) - 4, p["frame_in"])
        rect(px, w, h, wx0 - 2, wy0 + 6, (wx1 - wx0) + 4, (wy1 - wy0) - 5, p["frame_hi"])
        for yy in range(wy0, wy1):
            inset = int((((wy0 + 16) - yy) ** 2) / 10.5) if yy < wy0 + 16 else 0
            rt = (yy - wy0) / max(1, wy1 - wy0 - 1)
            sky_col = blend(p["sky_top"], p["sky_mid"], min(1.0, rt * 1.55)) if rt < 0.62 else blend(p["sky_mid"], p["sky_bot"], (rt - 0.62) / 0.38)
            for xx in range(wx0 + inset, wx1 - inset):
                put(px, w, h, xx, yy, sky_col)
            if yy < wy0 + 16:
                put(px, w, h, wx0 + inset - 1, yy, p["frame_hi"])
                put(px, w, h, wx1 - inset, yy, p["frame_hi"])

        if mode == "dark":
            # Crescent moon with soft aura
            moon = [
                "...####..",
                "..######.",
                ".#####...",
                "#####....",
                "####.....",
                "#####....",
                ".#####...",
                "..######.",
                "...####..",
            ]
            draw_sprite(px, w, h, 279, 22, moon, {"#": p["moon"]})
            apply_bayer_glow(px, w, h, 283, 26, 13, p["moon"], 0.25, (wx0 + 2, wy0 + 2, wx1 - 2, wy1 - 2))
            # Parallax drifting midnight wispy cloud
            c_off = (f // 2) % 24
            rect(px, w, h, 236 + c_off // 2, 43, 18, 2, blend(p["sky_mid"], p["sky_bot"], 0.6))
            rect(px, w, h, 240 + c_off // 2, 41, 10, 2, blend(p["sky_mid"], p["sky_bot"], 0.8))
            # Twinkling constellation stars
            for sx, sy, ph in ((242, 26, 0), (255, 20, 1), (267, 29, 2), (247, 37, 2), (263, 41, 0), (288, 39, 1), (239, 50, 3), (275, 48, 0)):
                tw = (f // 3 + ph) % 4
                if tw == 0:
                    draw_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["star"])
                elif tw in (1, 2):
                    put(px, w, h, sx, sy, p["star"])
            # Graceful shooting star across frames 6..13
            if 6 <= f <= 13:
                k = f - 6
                sx, sy = 240 + k * 7, 21 + k * 2
                if wx0 + 3 < sx < wx1 - 3:
                    put(px, w, h, sx, sy, p["gold_hi"])
                    put(px, w, h, sx - 1, sy, p["star"])
                    put(px, w, h, sx - 2, sy - 1, p["sky_bot"])
                    put(px, w, h, sx - 3, sy - 1, p["sky_mid"])
            # Layered fantasy citadel skyline
            sil1 = hex_rgb("#11172b")
            sil2 = hex_rgb("#090d1b")
            rect(px, w, h, 233, 64, 68, 14, sil1)
            rect(px, w, h, 241, 52, 10, 14, sil1)
            rect(px, w, h, 244, 46, 4, 6, sil1)
            rect(px, w, h, 274, 54, 12, 12, sil1)
            rect(px, w, h, 278, 48, 4, 6, sil1)
            rect(px, w, h, 233, 69, 68, 9, sil2)
            # Warm flickering citadel tower lights
            put(px, w, h, 245, 56, p["gold_hi"] if (f % 6) < 4 else p["ember"])
            put(px, w, h, 247, 56, p["gold"])
            put(px, w, h, 279, 58, p["gold_hi"] if ((f + 3) % 6) < 4 else p["gold"])
            put(px, w, h, 260, 66, p["gold"])
        else:
            cs = (f // 2) % 18
            for cx, cy, cw in ((238 + cs // 2, 26, 18), (268 - cs // 3, 36, 16)):
                rect(px, w, h, cx, cy, cw, 4, p["star"])
                rect(px, w, h, cx + 3, cy - 2, cw - 6, 2, p["star"])
                rect(px, w, h, cx + 2, cy + 4, cw - 4, 1, p["sky_bot"])
            cit = hex_rgb("#8899ad")
            cit2 = hex_rgb("#6e8094")
            rect(px, w, h, 233, 64, 68, 14, cit)
            rect(px, w, h, 241, 52, 10, 14, cit)
            rect(px, w, h, 244, 46, 4, 6, cit)
            rect(px, w, h, 274, 55, 12, 11, cit)
            rect(px, w, h, 233, 70, 68, 8, cit2)

        # Gothic window mullions + stone sill + velvet curtain edge
        rect(px, w, h, 266, wy0 + 1, 2, wy1 - wy0 - 1, p["frame_lo"])
        rect(px, w, h, wx0, 48, wx1 - wx0, 2, p["frame_lo"])
        rect(px, w, h, wx0 - 4, wy1, (wx1 - wx0) + 8, 4, p["wood_2"])
        rect(px, w, h, wx0 - 4, wy1, (wx1 - wx0) + 8, 1, p["wood_4"])

        # Tall Oak Grimoire Bookshelf on right wall (x=312..386, y=12..86)
        rect(px, w, h, 312, 12, 74, 74, p["wood_0"])
        rect(px, w, h, 315, 15, 68, 68, p["wood_1"])
        rect(px, w, h, 311, 10, 76, 3, p["wood_3"])
        rect(px, w, h, 311, 10, 76, 1, p["wood_4"])
        bcols = [hex_rgb(c) for c in ("#a83e32", "#2e6171", "#c28a36", "#486947", "#6e4473", "#b85d38", "#355078", "#8c6239")]
        for si, sy in enumerate((17, 40, 63)):
            rect(px, w, h, 314, sy + 18, 70, 4, p["wood_3"])
            rect(px, w, h, 314, sy + 18, 70, 1, p["wood_4"])
            bx, k = 318, si * 7
            while bx < 378:
                # Top shelf right: tiny animated spinning brass astrolabe!
                if si == 0 and bx >= 362:
                    acx, acy = 371, sy + 10
                    rect(px, w, h, acx - 3, sy + 16, 7, 2, p["brass_lo"])
                    rect(px, w, h, acx - 1, sy + 13, 3, 3, p["brass"])
                    rect(px, w, h, acx - 4, acy - 4, 9, 9, p["wood_1"])
                    for deg in range(0, 360, 45):
                        r = math.radians(deg + f * 15)
                        put(px, w, h, int(acx + math.cos(r) * 4), int(acy + math.sin(r) * 4), p["brass_hi"])
                    rect(px, w, h, acx - 1, acy - 1, 3, 3, p["glow_rune"] if (f % 6) < 3 else p["gold_hi"])
                    break
                # Middle shelf: glowing emerald alchemy potion with rising bubbles!
                if si == 1 and 354 <= bx <= 368:
                    rect(px, w, h, 357, sy + 8, 8, 10, p["emerald"])
                    rect(px, w, h, 358, sy + 9, 2, 7, p["page"])
                    rect(px, w, h, 359, sy + 5, 4, 3, p["page"])
                    rect(px, w, h, 358, sy + 4, 6, 1, p["wood_4"])
                    bub_y = sy + 15 - ((f // 2) % 6)
                    put(px, w, h, 361 + (f % 2), bub_y, p["gold_hi"])
                    bx = 369
                    continue
                bw, bh = 4 + (k % 3), 13 + ((k * 3) % 4)
                bc = bcols[k % len(bcols)]
                rect(px, w, h, bx, sy + 18 - bh, bw, bh, bc)
                rect(px, w, h, bx, sy + 18 - bh + 2, bw, 1, p["gold"])
                rect(px, w, h, bx, sy + 18 - 3, bw, 1, p["brass_lo"])
                rect(px, w, h, bx + bw - 1, sy + 18 - bh, 1, bh, blend(bc, p["wood_0"], 0.45))
                bx += bw + 1
                k += 1

        # Ornate Oak Observatory Desk (x=201..394, y=88..126) — carved moldings, not flat boxes!
        rect(px, w, h, 201, 88, 193, 3, p["wood_4"])
        rect(px, w, h, 201, 91, 193, 4, p["wood_3"])
        rect(px, w, h, 201, 95, 193, 2, p["wood_0"])
        rect(px, w, h, 201, 97, 193, 29, p["wood_1"])
        # Carved wood wainscoting & brass drawer pulls
        for px0 in (210, 272, 334):
            rect(px, w, h, px0, 101, 52, 20, p["wood_0"])
            rect(px, w, h, px0 + 1, 102, 50, 18, p["wood_2"])
            rect(px, w, h, px0 + 3, 104, 46, 14, p["wood_1"])
            rect(px, w, h, px0 + 21, 109, 10, 3, p["brass"])
            rect(px, w, h, px0 + 23, 110, 6, 1, p["brass_hi"])

        # Hanging Brass Lantern (x=217, swaying smoothly + glowing firefly motes)
        sway = int(round(math.sin((f / 24.0) * math.tau) * 1.4))
        lx = 217 + sway
        rect(px, w, h, 217, 6, 1, 19, p["brass_lo"])
        put(px, w, h, lx, 25, p["brass"])
        rect(px, w, h, lx - 4, 26, 9, 2, p["brass"])
        rect(px, w, h, lx - 3, 28, 7, 10, p["gold"])
        rect(px, w, h, lx - 2, 29, 5, 8, p["gold_hi"] if (f % 4) < 2 else p["ember"])
        rect(px, w, h, lx - 1, 30 + (f % 2), 3, 4, p["star"])
        rect(px, w, h, lx - 4, 38, 9, 2, p["brass"])
        rect(px, w, h, lx - 1, 40, 3, 2, p["brass_lo"])

        glow_clip = (dx0, dy0, dx1, 92) if mode == "dark" else (dx0, dy0, 230, 88)
        apply_bayer_glow(px, w, h, lx, 33, 40 + (3 if (f % 6) < 3 else 0), p["lantern_glow"], 0.56 if mode == "dark" else 0.18, glow_clip)

        # 32-bit Scholar seated at desk working on illuminated grimoire
        draw_32bit_scholar(px, w, h, 236, 68, f, p)

        # Open Illuminated Grimoire on brass lectern + floating arcane runes!
        rect(px, w, h, 267, 83, 30, 5, p["wood_0"])
        rect(px, w, h, 268, 80, 13, 7, p["page"])
        rect(px, w, h, 283, 80, 13, 7, p["page"])
        rect(px, w, h, 281, 81, 2, 7, p["brass"])
        rune_c = p["glow_rune"] if (f % 6) < 3 else p["gold"]
        rect(px, w, h, 270, 81, 8, 1, rune_c)
        rect(px, w, h, 270, 83, 9, 1, p["text_mut"])
        rect(px, w, h, 270, 85, 6, 1, rune_c)
        rect(px, w, h, 285, 81, 8, 1, p["gold"])
        rect(px, w, h, 285, 83, 7, 1, rune_c)
        rect(px, w, h, 285, 85, 9, 1, p["text_mut"])
        # Floating arcane mana particles rising from grimoire!
        apply_bayer_glow(px, w, h, 282, 79, 14, p["glow_rune"], 0.32 if mode == "dark" else 0.14, (262, 60, 304, 88))
        for ri in range(3):
            ry = 77 - ((f + ri * 8) % 14)
            rx = 276 + ri * 6 + int(math.sin((f + ri * 5) * 0.5) * 2)
            put(px, w, h, rx, ry, p["glow_rune"] if ri != 1 else p["gold_hi"])

        # Steaming Ceramic Tea Mug + inkwell beside Cat
        rect(px, w, h, 313, 79, 8, 9, p["page"])
        rect(px, w, h, 314, 80, 6, 6, p["ember"])
        rect(px, w, h, 321, 81, 2, 5, p["page"])
        put(px, w, h, 321, 82, p["wall_0"])
        for so in range(3):
            sy = 77 - ((f // 2 + so * 3) % 9)
            sx = 315 + so + ((sy + f // 3) % 2)
            put(px, w, h, sx, sy, p["text_sub"] if mode == "dark" else p["text_mut"])

        # Expressive 32-bit Ginger-Cream Pixel Cat Familiar on velvet pillow!
        draw_32bit_cat(px, w, h, 341, 66, f, p)

        # Drifting warm golden fireflies / observatory dust motes
        for mx, my, ph in ((214, 58, 0), (225, 45, 4), (305, 44, 8), (332, 34, 12), (382, 56, 16)):
            ang = ((f + ph) / 24.0) * math.tau
            px_m = int(mx + math.sin(ang) * 3)
            py_m = int(my + math.cos(ang * 2) * 2)
            if (f + ph) % 4 != 0:
                put(px, w, h, px_m, py_m, p["gold_hi"] if mode == "dark" else p["brass"])

        # ---------------- LEFT IDENTITY PLAQUE (x=14..190) ----------------
        draw_3x5(px, w, h, 16, 16, "DEPOK · GUILD OBSERVATORY", p["gold"], p["text_sh"])
        rect(px, w, h, 16, 25, 168, 1, p["brass_lo"])
        rect(px, w, h, 16, 25, 46, 1, p["brass"])
        put(px, w, h, 62, 25, p["brass_hi"])

        # Sculptural 3x-upscaled 2x pixel display title "Sutan Arlie" / "Johan"
        draw_5x7(px, w, h, 16, 33, "Sutan Arlie", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        jw = draw_5x7(px, w, h, 16, 56, "Johan", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)
        ox = 16 + jw + 10
        rect(px, w, h, ox, 63, 46, 1, p["brass_lo"])
        rect(px, w, h, ox + 1, 62, 3, 3, p["brass"])
        put(px, w, h, ox + 2, 63, p["gold_hi"])

        # Crisp role & company lines (exact recommended wording)
        draw_5x7(px, w, h, 16, 80, "Web Developer Intern", p["text_sub"], p["text_sh"], scale=1)
        draw_5x7(px, w, h, 16, 92, "PT Kamiko Cipta Solusi", p["gold"], p["text_sh"], scale=1)

        # Core stack pixel pills
        tx = 16
        for tag in ("LARAVEL", "TS", "PGSQL", "NEXT.JS"):
            tw = measure_3x5(tag) + 8
            rect(px, w, h, tx, 108, tw, 11, p["tag_bd"])
            rect(px, w, h, tx + 1, 109, tw - 2, 9, p["tag_bg"])
            rect(px, w, h, tx + 1, 109, tw - 2, 1, p["inner_hi"])
            draw_3x5(px, w, h, tx + 4, 111, tag, p["text"])
            tx += tw + 4

        frames.append(img.resize((w * SCALE, h * SCALE), Image.NEAREST))

    out = OUT_DIR / f"hero-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 2. SUTAN · GUILD ARCHITECT 32-BIT ANIMATED 3-SLIDE RPG DIALOG BOX (1200x192)
# ---------------------------------------------------------------------------
def draw_32bit_portrait(
    px, w: int, h: int, x0: int, y0: int,
    talking: bool, talk_open: bool, blinking: bool, ear_twitch: bool,
    p: dict[str, tuple[int, int, int]], mode: str,
) -> None:
    """44x42 framed 32-bit JRPG portrait of Scholar Sutan + animated peeking ginger cat."""
    pw, ph = 44, 42
    rect(px, w, h, x0 - 2, y0 - 2, pw + 4, ph + 4, p["frame_out"])
    rect(px, w, h, x0 - 1, y0 - 1, pw + 2, ph + 2, p["brass"])
    put(px, w, h, x0 - 1, y0 - 1, p["brass_hi"])
    put(px, w, h, x0 + pw, y0 - 1, p["brass_hi"])
    rect(px, w, h, x0, y0, pw, ph, p["frame_in"])
    rect(px, w, h, x0 + 1, y0 + 1, pw - 2, ph - 2, p["sky_mid"])
    rect(px, w, h, x0 + 1, y0 + 1, pw - 2, 16, p["sky_top"])
    if mode == "dark":
        draw_sparkle(px, w, h, x0 + 7, y0 + 7, 1, p["gold_hi"], p["gold"])
        put(px, w, h, x0 + 35, y0 + 8, p["star"])
        put(px, w, h, x0 + 38, y0 + 15, p["gold"])
        put(px, w, h, x0 + 5, y0 + 18, p["star"])
    else:
        rect(px, w, h, x0 + 5, y0 + 7, 9, 3, p["star"])
        rect(px, w, h, x0 + 7, y0 + 5, 5, 2, p["star"])
        rect(px, w, h, x0 + 29, y0 + 10, 9, 2, p["star"])

    pal = {
        "h": p["hair_0"], "H": p["hair_1"], "i": p["hair_2"],
        "s": p["skin_0"], "S": p["skin_1"], "k": p["skin_2"], "K": p["skin_3"],
        "c": p["cloak_0"], "C": p["cloak_1"], "b": p["cloak_2"], "B": p["cloak_3"],
        "r": p["scarf"], "R": p["scarf_hi"], "g": p["gold"], "G": p["gold_hi"], "w": p["page"],
    }
    if blinking:
        e1 = "......hHSkkhhhkkkkhhhkkSH......."
        e2 = "......hHSkkkkkkkkkkkkkkSH......."
    else:
        e1 = "......hHSkkkwHHkkkkwHHkSH......."
        e2 = "......hHSkkkhHHkkkkhHHkSH......."
    if talking and talk_open:
        m1 = ".......hHSkkkkhsshkkkkSH........"
        m2 = "........hHSkkkksskkkkSH........."
    else:
        m1 = ".......hHSkkkkkSSkkkkkSH........"
        m2 = "........hHSkkkkkkkkkkSH........."

    bust = [
        "........hhhhHHHHHHhhh...........",
        "......hhHHiiiiHHHHHHHHh.........",
        ".....hHHiiiiHHHHHHHHHHHh........",
        "....hHHHiiHHHHHHHHHHHHHHh.......",
        "...hHHHiHHhHHhhHHHhhHHHHHh......",
        "...hHHHhHkkhkHkkkhHkkkkhHHh.....",
        "....hHHhkKkkkkkkkkKkkkkkhHh.....",
        ".....hHSkkKkkkkkkkkkkKkkSH......",
        e1, e2,
        "......hHSkkkkkkSskkkkkkSH.......",
        ".......hHSkkkkkkkkkkkkSH........",
        m1, m2,
        ".........hHSSkkkkkkSSH..........",
        "......cccrrRRRRRRRRrrccc........",
        "....ccCbbbrRRRRRRRRrbbbCcc......",
        "...cCCbbbbCrGGRRRRGrbbbbCCc.....",
        "..cCCbbbbBCgGGrrrrGgCBbbbbCCc...",
        ".cCCbbbbbBCgggggggggCBbbbbbCCc..",
        ".cCbbbbbbBCbbbbbbbbbCBbbbbbbCc..",
        "cCCbbbbbbBCbbbbbbbbbCBbbbbbbCCc.",
        "cCCbbbbbbBCbbbbbbbbbCBbbbbbbCCc.",
    ]
    draw_sprite(px, w, h, x0 + 3, y0 + 18, bust, pal)

    # Adorable 32-bit ginger pixel cat peeking up at bottom-right with tiny paws!
    cpal = {"0": p["cat_0"], "2": p["cat_2"], "3": p["cat_3"], "c": p["cat_cr"], "e": p["cat_eye"], "n": p["cat_nose"], "w": p["page"]}
    ears = ".020....020." if not ear_twitch else "..020...020."
    cat_peek = [
        ears,
        "023000000230",
        "022322223220",
        "022we22ew220",
        "022ccnncc220",
        "02cccccccc20",
        "0cc00cc00cc0",
    ]
    draw_sprite(px, w, h, x0 + 30, y0 + 34, cat_peek, cpal)


def render_dialog(mode: str) -> None:
    w, h = 400, 64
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
            draw_jrpg_frame(px, w, h, p, p["canvas"], ornate_mid_rivets=False)

            # Iconic floating Speaker Nameplate ("SUTAN · GUILD ARCHITECT")
            np_txt = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_txt) + 14
            rect(px, w, h, 14, 0, np_w, 11, p["frame_out"])
            rect(px, w, h, 15, 1, np_w - 2, 9, p["brass"])
            rect(px, w, h, 16, 2, np_w - 4, 7, p["bg_deep"])
            put(px, w, h, 15, 1, p["brass_hi"])
            put(px, w, h, 14 + np_w - 2, 1, p["brass_hi"])
            draw_3x5(px, w, h, 21, 3, np_txt, p["gold_hi"] if mode == "dark" else p["gold"])

            draw_32bit_portrait(px, w, h, 14, 15, shown < total, ti % 2 == 0, False, ti == 4, p, mode)

            for pip in range(3):
                pxc = 342 + pip * 8
                rect(px, w, h, pxc, 53, 4, 4, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 1, 54, 2, 2, p["gold_hi"])

            hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
            hpx = hi.load()
            hw, hh = hi.size
            s1 = line1[:min(shown, len(line1))]
            s2 = line2[:max(0, shown - len(line1))]
            w1 = draw_5x7(hpx, hw, hh, 204, 58, s1, p["text"], p["text_sh"], scale=4)
            if s2:
                w2 = draw_5x7(hpx, hw, hh, 204, 102, s2, p["text"], p["text_sh"], scale=4)
                if shown < total:
                    rect(hpx, hw, hh, 204 + w2 + 8, 102, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])
            elif shown < total:
                rect(hpx, hw, hh, 204 + w1 + 8, 58, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])

            frames.append(hi)
            durations.append(70)

        for hi_i in range(10):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"], ornate_mid_rivets=False)

            np_txt = "SUTAN · GUILD ARCHITECT"
            np_w = measure_3x5(np_txt) + 14
            rect(px, w, h, 14, 0, np_w, 11, p["frame_out"])
            rect(px, w, h, 15, 1, np_w - 2, 9, p["brass"])
            rect(px, w, h, 16, 2, np_w - 4, 7, p["bg_deep"])
            put(px, w, h, 15, 1, p["brass_hi"])
            put(px, w, h, 14 + np_w - 2, 1, p["brass_hi"])
            draw_3x5(px, w, h, 21, 3, np_txt, p["gold_hi"] if mode == "dark" else p["gold"])

            draw_32bit_portrait(px, w, h, 14, 15, False, False, hi_i in (4, 8), hi_i == 6, p, mode)

            for pip in range(3):
                pxc = 342 + pip * 8
                rect(px, w, h, pxc, 53, 4, 4, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 1, 54, 2, 2, p["gold_hi"])

            cy = 51 + (hi_i % 2)
            tri = ["#######", ".#####.", "..###..", "...#..."]
            draw_sprite(px, w, h, 372, cy + 1, tri, {"#": p["text_sh"]})
            draw_sprite(px, w, h, 372, cy, tri, {"#": p["gold_hi"] if (hi_i % 2 == 0) else p["gold"]})

            hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
            hpx = hi.load()
            hw, hh = hi.size
            draw_5x7(hpx, hw, hh, 204, 58, line1, p["text"], p["text_sh"], scale=4)
            draw_5x7(hpx, hw, hh, 204, 102, line2, p["text"], p["text_sh"], scale=4)

            frames.append(hi)
            durations.append(360)

    out = OUT_DIR / f"dialog-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 3. CRAFT ARCHITECTURE: 32-BIT LIVING ARCANE PIPELINE (400x138 -> 1200x414)
# ---------------------------------------------------------------------------
def render_architecture(mode: str) -> None:
    w, h = 400, 138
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
        "...000000000000...",
        "..0rrrrrrrrrrrr0..",
        ".0rRggggggggggRr0.",
        ".0rRgppppppppgRr0.",
        ".0rRgppTTTTppgRr0.",
        ".0rRgppTggTppgRr0.",
        ".0rRgppTTTTppgRr0.",
        ".0rRgppppppppgRr0.",
        ".0rRggggggggggRr0.",
        ".0rrrrrrrrrrrrrr0.",
        ".00pppppppppppp00.",
        "..00000000000000..",
    ]
    lantern = [
        "......000000......",
        ".....0gggggg0.....",
        "....0gHHHHHHg0....",
        "...00gggggggg00...",
        "...0gHppppppHg0...",
        "...0gpHHHHHHpg0...",
        "...0gpHHrrHHpg0...",
        "...0gpHHHHHHpg0...",
        "...0gHppppppHg0...",
        "...00gggggggg00...",
        "....0gwwwwwwg0....",
        ".....00000000.....",
    ]

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        draw_3x5(px, w, h, 14, 12, "01 · CRAFT ARCHITECTURE", p["gold"], p["text_sh"])
        rmeta = "DATA MODEL · API ENGINE · PRODUCT UI"
        draw_3x5(px, w, h, 386 - measure_3x5(rmeta), 12, rmeta, p["text_mut"])
        rect(px, w, h, 14, 20, 372, 1, p["frame_lo"])
        rect(px, w, h, 14, 20, 40, 1, p["brass"])
        put(px, w, h, 54, 20, p["brass_hi"])

        centers = (72, 200, 328)
        glows = (p["glow_rune"], p["lantern_glow"], p["ember"])

        # Multi-particle flowing golden mana streams between shrines!
        for x_start in (111, 239):
            rect(px, w, h, x_start, 83, 50, 1, p["frame_lo"])
            for dx in range(2, 48, 5):
                rect(px, w, h, x_start + dx, 83, 3, 1, p["brass_lo"])
            # Leading mana orb + glowing ember trail
            for trail, col in ((0, p["gold_hi"]), (-3, p["gold"]), (-6, p["brass"]), (-9, p["ember"])):
                ox = x_start + ((f * 2 + trail) % 48)
                if trail == 0:
                    rect(px, w, h, ox - 1, 82, 3, 3, p["gold"])
                    put(px, w, h, ox, 83, col)
                else:
                    put(px, w, h, ox, 83, col)
            # Glowing chevron arrowhead at destination
            ax = x_start + 46
            put(px, w, h, ax, 83, p["brass_hi"])
            put(px, w, h, ax - 1, 82, p["brass"])
            put(px, w, h, ax - 1, 84, p["brass"])

        for idx, (cx, gcol) in enumerate(zip(centers, glows)):
            bob = -1 if ((f + idx * 8) % 12) < 6 else 0
            # Recessed arched stone shrine alcove
            rect(px, w, h, cx - 34, 60, 68, 46, p["frame_in"])
            rect(px, w, h, cx - 32, 62, 64, 42, p["bg_deep"])
            rect(px, w, h, cx - 32, 62, 64, 2, p["frame_lo"])
            # Tiny corner rivets on each shrine
            for rx, ry in ((cx - 32, 62), (cx + 31, 62), (cx - 32, 103), (cx + 31, 103)):
                put(px, w, h, rx, ry, p["brass"])
            apply_bayer_glow(px, w, h, cx, 81 + bob, 22 + (3 if (f + idx * 5) % 8 < 4 else 0), gcol, 0.38 if mode == "dark" else 0.16, (cx - 32, 63, cx + 32, 103))

            # Carved oak & brass pedestal
            rect(px, w, h, cx - 22, 97, 44, 4, p["wood_2"])
            rect(px, w, h, cx - 18, 95, 36, 2, p["brass"])
            rect(px, w, h, cx - 14, 95, 28, 1, p["brass_hi"])

            if idx == 0:
                # Node 1: Illuminated Grimoire + 2 orbiting emerald/cyan data shards
                draw_sprite(px, w, h, cx - 9, 73 + bob, grimoire, sp_pal)
                for s_i in range(2):
                    ang = (f / 24.0) * math.tau + s_i * math.pi
                    sx = int(cx + math.cos(ang) * 19)
                    sy = int(80 + math.sin(ang) * 8)
                    rect(px, w, h, sx - 1, sy - 1, 2, 2, p["glow_rune"])
                    put(px, w, h, sx - 1, sy - 1, p["gold_hi"])
            elif idx == 1:
                # Node 2: TRUE ROTATING Brass Arcane Astrolabe!
                acx, acy = cx, 80 + bob
                for deg in range(0, 360, 15):
                    r = math.radians(deg + f * 15)
                    ox = int(acx + math.cos(r) * 12)
                    oy = int(acy + math.sin(r) * 12)
                    put(px, w, h, ox, oy, p["brass_hi"] if (deg % 90 == 0) else p["brass"])
                for deg in range(0, 360, 24):
                    r = math.radians(deg - f * 15)
                    ox = int(acx + math.cos(r) * 8)
                    oy = int(acy + math.sin(r) * 5)
                    put(px, w, h, ox, oy, p["gold_hi"])
                rect(px, w, h, acx - 3, acy - 3, 7, 7, p["frame_out"])
                rect(px, w, h, acx - 2, acy - 2, 5, 5, p["glow_rune"] if (f % 8) < 4 else p["gold"])
                put(px, w, h, acx, acy, p["gold_hi"])
            else:
                # Node 3: Illuminated Magic Lantern + pulsing golden fireflies
                draw_sprite(px, w, h, cx - 9, 73 + bob, lantern, sp_pal)
                for fi in range(3):
                    fy = 90 - ((f * 2 + fi * 9) % 24)
                    fx = cx - 14 + fi * 14 + int(math.sin((f + fi * 4) * 0.5) * 2)
                    put(px, w, h, fx, fy, p["gold_hi"] if mode == "dark" else p["ember"])

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((42, 74), "From database schema to deployed product.", fill=p["text"], font=font_title)
        draw.text((42, 114), "Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.", fill=p["text_sub"], font=font_sub)
        draw.text((42, 137), "Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.", fill=p["text_sub"], font=font_sub)

        for lx, title, sub in (
            (72 * SCALE, "Data & Domain", "PostgreSQL · MySQL · Supabase"),
            (200 * SCALE, "API & Automation", "Laravel · PHP · REST API · Workflows"),
            (328 * SCALE, "Product Interface", "TypeScript · Next.js · Tailwind CSS"),
        ):
            draw.text((lx, 336), title, fill=p["text"], font=font_node, anchor="mt")
            draw.text((lx, 366), sub, fill=p["text_mut"], font=font_mono, anchor="mt")
        frames.append(hi)

    out = OUT_DIR / f"architecture-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 4. MAU'S KITCHEN 32-BIT PIXEL TAVERN-KITCHEN (400x96 -> 1200x288)
# ---------------------------------------------------------------------------
def render_maus_kitchen(mode: str) -> None:
    w, h = 400, 96
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consola.ttf", "cour.ttf"), 14)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])
        rect(px, w, h, 212, 6, 1, h - 12, p["frame_in"])
        rect(px, w, h, 213, 6, 1, h - 12, p["brass_lo"])
        rect(px, w, h, 214, 6, 1, h - 12, p["inner_hi"])

        dx0, dy0, dx1, dy1 = 215, 6, 394, 90
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["wall_0"])
        for ri, by in enumerate(range(dy0, 62, 6)):
            off = 6 if (ri % 2) else 0
            for bx in range(dx0 - off, dx1, 14):
                xs, xe = max(dx0, bx), min(dx1, bx + 13)
                if xe > xs:
                    rect(px, w, h, xs, by, xe - xs, 5, p["wall_1"])

        # Hanging copper pans + warm mini tavern lantern on left
        rect(px, w, h, 222, 13, 48, 2, p["frame_lo"])
        for pan_x, pan_r in ((232, 5), (251, 6)):
            rect(px, w, h, pan_x, 15, 1, 7, p["brass_lo"])
            rect(px, w, h, pan_x - pan_r // 2, 22, pan_r + 1, pan_r + 1, p["ember"])
            rect(px, w, h, pan_x - pan_r // 2 + 1, 23, pan_r - 1, pan_r - 1, p["brass"])
            put(px, w, h, pan_x - pan_r // 2 + 1, 23, p["brass_hi"])

        # Arched Stone Brick Hearth Oven behind QUEUE (x=280..332, y=12..58)
        rect(px, w, h, 281, 12, 50, 46, p["wood_1"] if mode == "light" else hex_rgb("#26222c"))
        rect(px, w, h, 284, 15, 44, 41, p["wall_2"])
        rect(px, w, h, 291, 27, 30, 27, p["frame_out"])
        rect(px, w, h, 294, 24, 24, 30, p["frame_out"])
        # Flickering hearth flames + rising ember sparks
        fl = f % 6
        rect(px, w, h, 296, 44, 20, 8, p["ember"])
        rect(px, w, h, 299, 39 - (fl % 2), 14, 10, p["gold"])
        rect(px, w, h, 302 + (1 if fl < 3 else 0), 35 - ((fl + 1) % 2), 7, 10, p["gold_hi"])
        put(px, w, h, 305, 32 - (fl % 3), p["star"])
        put(px, w, h, 301 + (f % 9), 29 - (f % 6), p["gold_hi"])
        apply_bayer_glow(px, w, h, 306, 41, 34, p["lantern_glow"], 0.46 if mode == "dark" else 0.18, (dx0, dy0, dx1, 60))

        # Spice & Herb Shelf on top-right
        rect(px, w, h, 341, 28, 46, 3, p["wood_3"])
        for jx, jc in ((345, p["emerald"]), (355, p["ember"]), (365, p["gold"]), (375, p["cloak_3"])):
            rect(px, w, h, jx, 20, 6, 8, jc)
            rect(px, w, h, jx + 1, 21, 1, 5, p["page"])
            rect(px, w, h, jx + 2, 18, 2, 2, p["page"])

        # Heavy Tavern Kitchen Counter (y=58..90)
        rect(px, w, h, 215, 58, 179, 3, p["wood_4"])
        rect(px, w, h, 215, 61, 179, 4, p["wood_3"])
        rect(px, w, h, 215, 65, 179, 25, p["wood_1"])

        active_stage = (f // 8) % 3
        for st_i, (sx, label, st_col) in enumerate(((223, "MENU", p["cloak_3"]), (282, "QUEUE", p["ember"]), (341, "SERVED", p["emerald"]))):
            is_act = (st_i == active_stage)
            rect(px, w, h, sx + 2, 54, 42, 4, p["wood_0"])
            rect(px, w, h, sx + 3, 53, 40, 2, p["brass"] if is_act else p["wood_3"])
            if st_i == 0:
                rect(px, w, h, sx + 12, 41, 20, 12, p["page"])
                rect(px, w, h, sx + 15, 44, 14, 1, p["ember"])
                rect(px, w, h, sx + 15, 47, 11, 1, p["text_mut"])
                rect(px, w, h, sx + 15, 50, 13, 1, p["text_mut"])
                if is_act:
                    draw_sparkle(px, w, h, sx + 33, 41, 1, p["gold_hi"], p["gold"])
            elif st_i == 1:
                rect(px, w, h, sx + 11, 45, 22, 8, p["ember"])
                rect(px, w, h, sx + 13, 44, 18, 2, p["gold"])
                rect(px, w, h, sx + 13, 52, 18, 1, p["wood_0"])
                for wi in range(3):
                    sy = 42 - ((f // 2 + wi * 3) % 9)
                    put(px, w, h, sx + 16 + wi * 5 + ((sy + f // 3) % 2), sy, p["page"])
            else:
                lift = -2 if (is_act and (f % 8) in (2, 3, 4, 5)) else 0
                rect(px, w, h, sx + 11, 49, 22, 4, p["page"])
                rect(px, w, h, sx + 12, 46 + lift, 20, 4, p["gold"])
                rect(px, w, h, sx + 15, 42 + lift, 14, 4, p["gold_hi"] if is_act else p["gold"])
                rect(px, w, h, sx + 21, 39 + lift, 2, 3, p["gold_hi"])
                if is_act:
                    draw_sparkle(px, w, h, sx + 34, 41, 1 if (f % 4) < 2 else 0, p["gold_hi"], p["gold"])

            # Illuminated status plaque on counter front
            rect(px, w, h, sx, 71, 46, 13, p["bg_deep"])
            rect(px, w, h, sx + 1, 72, 44, 11, p["bg_panel"])
            rect(px, w, h, sx + 20, 68, 6, 3, p["gold_hi"] if is_act else st_col)
            lw = measure_3x5(label)
            draw_3x5(px, w, h, sx + 23 - lw // 2, 75, label, p["gold_hi"] if (is_act and mode == "dark") else (p["gold"] if is_act else p["text_sub"]))

        for ax in (270, 329):
            rect(px, w, h, ax, 77, 11, 1, p["brass_lo"])
            put(px, w, h, ax + ((f // 2) % 11), 77, p["gold_hi"])

        # Left Quest Plaque
        bw = measure_3x5("LIVE REALM") + 14
        rect(px, w, h, 16, 14, bw, 11, p["emerald"])
        rect(px, w, h, 17, 15, bw - 2, 9, p["emerald_bg"])
        rect(px, w, h, 20, 18, 3, 3, p["gold_hi"] if (f % 8) < 2 else p["emerald"])
        draw_3x5(px, w, h, 26, 17, "LIVE REALM", p["emerald"])
        draw_5x7(px, w, h, 16, 32, "Mau's Kitchen", p["text"], p["text_sh"], scale=2, bevel=p["gold_hi"] if mode == "dark" else None)

        tx = 16
        for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
            tw = measure_3x5(tag) + 6
            rect(px, w, h, tx, 74, tw, 11, p["tag_bd"])
            rect(px, w, h, tx + 1, 75, tw - 2, 9, p["tag_bg"])
            draw_3x5(px, w, h, tx + 3, 77, tag, p["text"])
            tx += tw + 4

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((16 * SCALE + bw * SCALE + 14, 14 * SCALE + 9), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
        draw.text((16 * SCALE, 54 * SCALE), "Customer menu discovery, structured ordering, and daily", fill=p["text_sub"], font=font_body)
        draw.text((16 * SCALE, 54 * SCALE + 24), "kitchen admin operations running live in production.", fill=p["text_sub"], font=font_body)
        frames.append(hi)

    out = OUT_DIR / f"project-maus-kitchen-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 5. SKILL PATH AI: 32-BIT RUNIC OBELISKS & RADIANT CRYSTAL (228x98 -> 684x294)
# ---------------------------------------------------------------------------
def render_skill_path(mode: str) -> None:
    w, h = 228, 98
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 28)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"], ornate_mid_rivets=False)

        dx0, dy0, dx1, dy1 = 146, 10, 218, 88
        rect(px, w, h, dx0 - 2, dy0 - 2, dx1 - dx0 + 4, dy1 - dy0 + 4, p["frame_in"])
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])
        for sx, sy, ph in ((153, 18, 0), (168, 15, 2), (209, 20, 1), (156, 36, 3), (210, 42, 0)):
            if (f // 3 + ph) % 4 != 0:
                put(px, w, h, sx, sy, p["gold_hi"] if mode == "dark" else p["brass"])

        # Stepped shrine plinth
        rect(px, w, h, dx0 + 4, 79, 64, 4, p["wood_2"])
        rect(px, w, h, dx0 + 4, 78, 64, 1, p["brass"])

        active_p = (f // 6) % 4
        pillars = [
            (153, 17, p["steel_1"], p["steel_3"]),
            (167, 27, p["cloak_2"], p["cloak_3"]),
            (181, 37, p["brass"], p["brass_hi"]),
            (195, 48, p["ember"], p["gold_hi"]),
        ]
        for idx, (bx, bh, col, hi_c) in enumerate(pillars):
            by = 78 - bh
            is_act = (idx == active_p)
            rect(px, w, h, bx, by, 11, bh, col)
            rect(px, w, h, bx, by, 3, bh, hi_c)
            rect(px, w, h, bx + 9, by, 2, bh, blend(col, p["frame_out"], 0.45))
            # Carved glowing rune inlay on each obelisk
            rect(px, w, h, bx + 5, by + 5, 2, bh - 9, p["gold_hi"] if is_act else p["bg_deep"])
            rect(px, w, h, bx - 1, by - 2, 13, 2, p["brass_hi"] if is_act else p["brass"])

        # Levitating faceted RPG diamond crystal
        bob = int(round(math.sin((f / 24.0) * math.tau) * 1.5))
        cx, cy = 200, 17 + bob
        apply_bayer_glow(px, w, h, cx, cy + 3, 18, p["lantern_glow"], 0.48 if mode == "dark" else 0.18, (dx0, dy0, dx1, 78))
        crystal = [
            "...H...",
            "..HgH..",
            ".HgggH.",
            "HgHHHgH",
            ".HgggH.",
            "..HgH..",
            "...g...",
        ]
        draw_sprite(px, w, h, cx - 3, cy, crystal, {"H": p["gold_hi"], "g": p["gold"]})
        for fi in range(4):
            fy = 74 - ((f * 2 + fi * 14) % 52)
            fx = 158 + fi * 14 + (1 if (f // 3 + fi) % 2 else 0)
            put(px, w, h, fx, fy, p["gold_hi"] if mode == "dark" else p["ember"])

        draw_3x5(px, w, h, 12, 13, "QUEST · 3 STARS", p["gold"], p["text_sh"])
        tx = 12
        for tag in ("TYPESCRIPT", "CAREER ENGINE"):
            tw = measure_3x5(tag) + 6
            rect(px, w, h, tx, 66, tw, 11, p["tag_bd"])
            rect(px, w, h, tx + 1, 67, tw - 2, 9, p["tag_bg"])
            draw_3x5(px, w, h, tx + 3, 69, tag, p["text"])
            tx += tw + 4
        draw_sprite(px, w, h, 64, 83, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((36, 66), "Skill Path AI", fill=p["text"], font=font_title)
        draw.text((36, 108), "Turns an existing developer profile into", fill=p["text_sub"], font=font_body)
        draw.text((36, 131), "a structured skill roadmap, portfolio guide,", fill=p["text_sub"], font=font_body)
        draw.text((36, 154), "and clear career direction.", fill=p["text_sub"], font=font_body)
        draw.text((36, 245), "Inspect repository", fill=p["ember"], font=font_link)
        frames.append(hi)

    out = OUT_DIR / f"project-skill-path-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 6. SOLAR SYSTEM AR: 32-BIT CELESTIAL ORRERY & 3 MOONS (166x98 -> 498x294)
# ---------------------------------------------------------------------------
def render_solar_ar(mode: str) -> None:
    w, h = 166, 98
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 26)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"], ornate_mid_rivets=False)

        dx0, dy0, dx1, dy1 = 94, 14, 156, 86
        rect(px, w, h, dx0 - 2, dy0 - 2, dx1 - dx0 + 4, dy1 - dy0 + 4, p["frame_in"])
        rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])

        for sx, sy, ph in ((100, 20, 0), (149, 19, 1), (103, 76, 2), (149, 74, 3), (128, 19, 2), (98, 52, 1)):
            tw = (f // 3 + ph) % 4
            put(px, w, h, sx, sy, p["gold_hi"] if tw == 0 else (p["star"] if tw == 1 else p["frame_lo"]))

        cx, cy = 125, 50
        for deg in range(0, 360, 10):
            r = math.radians(deg)
            put(px, w, h, int(cx + math.cos(r) * 25), int(cy + math.sin(r) * 12 - math.cos(r) * 5), p["brass_lo"])

        # Subtle shooting comet on frames 12..19
        if 12 <= f <= 19:
            k = f - 12
            put(px, w, h, 100 + k * 6, 22 + k * 2, p["gold_hi"])
            put(px, w, h, 99 + k * 6, 22 + k * 2, p["glow_rune"])

        # Back-half moons
        moons = [
            ((f / 24.0) * math.tau, 25, 12, 5, p["glow_rune"], 3),
            (-(f / 24.0) * math.tau + 1.4, 17, 19, 0, p["gold_hi"], 2),
            ((f / 24.0) * math.tau + 3.4, 21, 9, -4, p["emerald"], 2),
        ]
        for ang, rx, ry, tilt, mcol, msz in moons:
            if math.sin(ang) < 0:
                mx, my = int(cx + math.cos(ang) * rx), int(cy + math.sin(ang) * ry - math.cos(ang) * tilt)
                rect(px, w, h, mx - 1, my - 1, msz, msz, mcol)

        # Banded warm amber planet sphere
        apply_bayer_glow(px, w, h, cx, cy, 20, p["ember"], 0.40 if mode == "dark" else 0.16, (dx0, dy0, dx1, dy1))
        for yy in range(-10, 11):
            for xx in range(-10, 11):
                if xx * xx + yy * yy <= 100:
                    band = ((yy + (f // 6)) % 4 == 0)
                    if xx < -2 and yy < -2:
                        col = p["gold_hi"]
                    elif xx + yy < 3:
                        col = p["brass_hi"] if band else p["gold"]
                    elif xx + yy < 8:
                        col = p["gold"] if band else p["ember"]
                    else:
                        col = p["crimson"]
                    put(px, w, h, cx + xx, cy + yy, col)

        # Gilded front astrolabe ring
        for deg in range(10, 175, 6):
            r = math.radians(deg)
            rx = int(cx + math.cos(r) * 19)
            ry = int(cy + math.sin(r) * 7 - math.cos(r) * 4)
            put(px, w, h, rx, ry, p["brass_hi"])
            put(px, w, h, rx, ry + 1, p["brass"])

        for ang, rx, ry, tilt, mcol, msz in moons:
            if math.sin(ang) >= 0:
                mx, my = int(cx + math.cos(ang) * rx), int(cy + math.sin(ang) * ry - math.cos(ang) * tilt)
                rect(px, w, h, mx - 1, my - 1, msz, msz, mcol)
                put(px, w, h, mx - 1, my - 1, p["page"])

        draw_3x5(px, w, h, 11, 13, "WEBAR · AR.JS", p["gold"], p["text_sh"])
        tw = measure_3x5("TYPESCRIPT") + 6
        rect(px, w, h, 11, 66, tw, 11, p["tag_bd"])
        rect(px, w, h, 12, 67, tw - 2, 9, p["tag_bg"])
        draw_3x5(px, w, h, 14, 69, "TYPESCRIPT", p["text"])
        draw_sprite(px, w, h, 62, 83, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((33, 66), "Solar System AR", fill=p["text"], font=font_title)
        draw.text((33, 108), "Browser learning tool", fill=p["text_sub"], font=font_body)
        draw.text((33, 131), "uniting product UI with", fill=p["text_sub"], font=font_body)
        draw.text((33, 154), "3D augmented reality.", fill=p["text_sub"], font=font_body)
        draw.text((33, 245), "Inspect repository", fill=p["ember"], font=font_link)
        frames.append(hi)

    out = OUT_DIR / f"project-solar-ar-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 7-9. ROW 3 ANIMATED 2D PIXEL QUEST CARDS (127x79 -> 381x237 each!)
# ---------------------------------------------------------------------------
def render_row3_cards(mode: str) -> None:
    w, h = 127, 79
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 20)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 13)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 12)

    specs = [
        (
            "project-press-release",
            "Press Release", "Generator",
            ("Turns structured 5W+1H field notes", "into consistent press release drafts."),
            ["TYPESCRIPT"],
            "quill",
        ),
        (
            "project-fresh-fish",
            "Fresh Fish", "E-Commerce",
            ("Online storefront and order workflow", "built with Laravel, Blade, and MySQL."),
            ["LARAVEL", "MYSQL", "BLADE"],
            "fish",
        ),
        (
            "project-hmti",
            "HMTI", "Margonda",
            ("Public website for the Informatics", "Student Association, UBSI Margonda."),
            ["TYPESCRIPT"],
            "banner",
        ),
    ]

    for slug, t1, t2, lines, tags, kind in specs:
        frames: list[Image.Image] = []
        for f in range(24):
            img = Image.new("RGB", (w, h), p["canvas"])
            px = img.load()
            draw_jrpg_frame(px, w, h, p, p["canvas"], ornate_mid_rivets=False)

            # Animated miniature pixel diorama socket top-right (x=90..119, y=8..35)
            dx0, dy0, dx1, dy1 = 90, 8, 119, 35
            rect(px, w, h, dx0 - 1, dy0 - 1, dx1 - dx0 + 2, dy1 - dy0 + 2, p["frame_in"])
            rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])

            if kind == "quill":
                # Parchment scroll + animated golden feathered quill writing glowing lines!
                rect(px, w, h, 94, 15, 16, 17, p["page"])
                rect(px, w, h, 93, 14, 18, 2, p["brass"])
                rect(px, w, h, 93, 31, 18, 2, p["brass"])
                written = 1 + (f // 4) % 6
                for li in range(min(3, (written + 1) // 2)):
                    lw = min(10, max(2, (written - li * 2) * 5))
                    rect(px, w, h, 97, 19 + li * 4, lw, 1, p["ember"] if li == 0 else p["text_mut"])
                qx = 104 + (f % 4)
                qy = 13 + ((f // 8) % 3) * 3
                draw_sprite(px, w, h, qx, qy, ["...HH", "..Hgg", ".Hg..", "g0..."], {"H": p["gold_hi"], "g": p["gold"], "0": p["frame_out"]})
                if f % 6 < 3:
                    put(px, w, h, qx - 1, qy + 3, p["glow_rune"])

            elif kind == "fish":
                # Gentle animated water shimmer + wooden crate + gleaming silver-teal fish & gold coin!
                rect(px, w, h, dx0, 27, dx1 - dx0, 8, p["water_0"])
                sh = (f // 3) % 6
                rect(px, w, h, dx0 + 2 + sh, 29, 8, 1, p["water_2"])
                rect(px, w, h, dx0 + 16 - sh, 32, 7, 1, p["water_1"])
                bob = -1 if (f % 12) < 6 else 0
                rect(px, w, h, 95, 21 + bob, 19, 9, p["wood_2"])
                rect(px, w, h, 96, 22 + bob, 17, 7, p["wood_3"])
                # Gleaming fish leaping/resting above crate
                fish = [
                    "...00000....",
                    ".00TTTTT00..",
                    "0T2TTTTTT00T",
                    ".00TTTTT00..",
                ]
                draw_sprite(px, w, h, 98, 13 + bob, fish, {"0": p["frame_out"], "T": p["glow_rune"], "2": p["page"]})
                # Glinting gold coin on crate
                rect(px, w, h, 102, 23 + bob, 4, 4, p["gold"])
                put(px, w, h, 103 + (f % 2), 24 + bob, p["gold_hi"])

            else:
                # Waving Informatics Guild Banner + twin flickering tiny torches!
                rect(px, w, h, 94, 11, 21, 2, p["brass_hi"])
                wave = 1 if (f % 8) < 4 else 0
                for by in range(13, 29):
                    wx = wave if by > 20 else 0
                    rect(px, w, h, 98 + wx, by, 13, 1, p["crimson"])
                    if 16 <= by <= 23:
                        rect(px, w, h, 102 + wx, by, 5, 1, p["gold"])
                put(px, w, h, 104, 19, p["gold_hi"])
                # Twin mini torches
                for tx_t in (93, 115):
                    rect(px, w, h, tx_t, 24, 2, 7, p["wood_3"])
                    put(px, w, h, tx_t, 22 - (f % 2), p["gold_hi"])
                    put(px, w, h, tx_t + 1, 23, p["ember"])

            # Tags + chevron
            tx = 9
            for tg in tags:
                tw = measure_3x5(tg) + 4
                rect(px, w, h, tx, 50, tw, 9, p["tag_bd"])
                rect(px, w, h, tx + 1, 51, tw - 2, 7, p["tag_bg"])
                draw_3x5(px, w, h, tx + 2, 52, tg, p["text"])
                tx += tw + 3
            draw_sprite(px, w, h, 56, 65, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

            hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
            draw = ImageDraw.Draw(hi)
            draw.text((26, 24), t1, fill=p["text"], font=font_title)
            draw.text((26, 48), t2, fill=p["text"], font=font_title)
            draw.text((26, 92), lines[0], fill=p["text_sub"], font=font_body)
            draw.text((26, 112), lines[1], fill=p["text_sub"], font=font_body)
            draw.text((26, 194), "Inspect repository", fill=p["ember"], font=font_link)
            frames.append(hi)

        out = OUT_DIR / f"{slug}-{mode}.png"
        frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
        print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


# ---------------------------------------------------------------------------
# 10. FOOTER: 32-BIT CASTLE HORIZON, BRAZIER, FIREFLIES & STARGAZING CAT (400x84 -> 1200x252)
# ---------------------------------------------------------------------------
def render_footer(mode: str) -> None:
    w, h = 400, 84
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_motto = load_font(("georgiab.ttf", "georgia.ttf"), 28)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_meta = load_font(("consola.ttf", "cour.ttf"), 12)

    for f in range(24):
        img = Image.new("RGB", (w, h), p["canvas"])
        px = img.load()
        draw_jrpg_frame(px, w, h, p, p["canvas"])

        # Rich twilight / daylight horizon band (y=50..78)
        for yy in range(50, 79):
            t = (yy - 50) / 28.0
            bg_c = blend(p["bg"], p["bg_deep"], t)
            rect(px, w, h, 5, yy, w - 10, 1, bg_c)

        # Distant mountain silhouettes + fantasy observatory spires
        rect(px, w, h, 5, 67, w - 10, 12, p["hill_0"])
        for mx, mw, mh in ((18, 52, 8), (82, 74, 11), (242, 68, 10), (324, 58, 9)):
            rect(px, w, h, mx, 67 - mh, mw, mh, p["hill_0"])
            rect(px, w, h, mx + 8, 67 - mh - 3, mw - 16, 3, p["hill_0"])

        # Midground citadel towers with warm lit windows
        rect(px, w, h, 5, 71, w - 10, 8, p["hill_1"])
        for tx, th in ((44, 18), (58, 13), (336, 16), (352, 20)):
            rect(px, w, h, tx, 71 - th, 10, th, p["hill_2"])
            rect(px, w, h, tx + 3, 71 - th - 4, 4, 4, p["hill_2"])
            put(px, w, h, tx + 4, 71 - th + 4, p["gold_hi"] if ((f + tx) % 6) < 4 else p["ember"])
            put(px, w, h, tx + 5, 71 - th + 4, p["gold"])

        # Foreground stone parapet & crenellations
        rect(px, w, h, 5, 74, w - 10, 5, p["parapet"])
        rect(px, w, h, 5, 74, w - 10, 1, p["parapet_hi"])
        for bx in (14, 30, 356, 372):
            rect(px, w, h, bx, 70, 10, 4, p["parapet"])
            rect(px, w, h, bx, 70, 10, 1, p["parapet_hi"])

        # Left Warm Flickering Stone Brazier / Torch on parapet!
        rect(px, w, h, 78, 68, 8, 6, p["steel_1"])
        rect(px, w, h, 77, 67, 10, 2, p["brass"])
        fl = f % 6
        rect(px, w, h, 79, 64, 6, 3, p["ember"])
        rect(px, w, h, 80, 62 - (fl % 2), 4, 4, p["gold"])
        put(px, w, h, 81 + (fl % 2), 61 - (fl % 2), p["gold_hi"])
        apply_bayer_glow(px, w, h, 82, 63, 20, p["lantern_glow"], 0.44 if mode == "dark" else 0.16, (50, 44, 120, 78))

        # Sky atmosphere (crescent moon + twinkling stars + shooting star in Dark; clouds in Light)
        if mode == "dark":
            draw_sprite(px, w, h, 366, 13, ["..###.", ".####.", "####..", "###...", "####..", ".####.", "..###."], {"#": p["moon"]})
            for sx, sy, ph in ((26, 15, 0), (52, 22, 2), (336, 18, 1), (350, 28, 3), (272, 54, 0), (168, 56, 2)):
                tw = (f // 3 + ph) % 4
                if tw == 0:
                    draw_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["star"])
                elif tw in (1, 2):
                    put(px, w, h, sx, sy, p["star"])
            if 9 <= f <= 16:
                k = f - 9
                sx, sy = 290 + k * 8, 13 + k * 2
                put(px, w, h, sx, sy, p["gold_hi"])
                put(px, w, h, sx - 1, sy, p["star"])
                put(px, w, h, sx - 2, sy - 1, p["brass"])
        else:
            cs = (f // 3) % 10
            rect(px, w, h, 26 + cs, 16, 14, 3, p["star"])
            rect(px, w, h, 29 + cs, 14, 8, 2, p["star"])
            rect(px, w, h, 344 - cs, 18, 14, 3, p["star"])

        # Drifting golden fireflies across the parapet
        for fx0, fy0, ph in ((116, 61, 0), (192, 62, 6), (258, 60, 12), (314, 59, 18)):
            ang = ((f + ph) / 24.0) * math.tau
            put(px, w, h, int(fx0 + math.sin(ang) * 5), int(fy0 + math.cos(ang * 2) * 2), p["gold_hi"] if ((f + ph) % 4) < 3 else p["gold"])

        # Cute 32-bit ginger pixel cat perched on right parapet swaying tail & stargazing!
        cx, cy = 296, 63
        cpal = {"0": p["cat_0"], "2": p["cat_2"], "3": p["cat_3"], "c": p["cat_cr"], "e": p["cat_eye"]}
        blink = f in (12, 13, 14)
        cat_rows = [
            ".020..020.",
            "0230000230",
            "0223223220",
            "02e2222e20" if not blink else "0202222020",
            ".02cccc20.",
            ".023cc320.",
            "022cccc220",
            "021cccc120",
            "022cccc220",
            "01cc00cc10",
            "0000000000",
        ]
        draw_sprite(px, w, h, cx, cy, cat_rows, cpal)
        tp = (f // 3) % 4
        for idx, (dx, dy) in enumerate(((10, 8), (11, 7 - tp % 2), (12, 5 - tp % 2), (11 + (tp // 2), 4 - tp % 2))):
            put(px, w, h, cx + dx, cy + dy, p["cat_cr"] if idx == 3 else p["cat_2"])

        hi = img.resize((w * SCALE, h * SCALE), Image.NEAREST)
        draw = ImageDraw.Draw(hi)
        draw.text((600, 44), "Observe the problem · Design the flow · Ship the system", fill=p["text"], font=font_motto, anchor="mt")
        draw.text((600, 90), "Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.", fill=p["text_sub"], font=font_sub, anchor="mt")
        draw.text((600, 124), "Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com", fill=p["text_mut"], font=font_meta, anchor="mt")
        frames.append(hi)

    out = OUT_DIR / f"footer-{mode}.png"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=125, loop=0, optimize=True)
    print(f"Rendered {out.name}: {out.stat().st_size / 1024:.1f} KB ({len(frames)}f)")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    targets = set(sys.argv[1:]) or {"hero", "dialog", "arch", "maus", "skill", "solar", "row3", "footer"}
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
        if "row3" in targets:
            render_row3_cards(mode)
        if "footer" in targets:
            render_footer(mode)


if __name__ == "__main__":
    main()
