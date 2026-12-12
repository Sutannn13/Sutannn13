#!/usr/bin/env python3
"""Composite & animate 22 HD-2D 3D Isometric + Pixel Fantasy APNGs into assets/rpg-v4/.

Fuses Octopath-style HD-2D 3D isometric floating voxel-pixel dioramas with machined Double-Bezel
hardware craft and tactile motion:
  - 2.5D/3D floating observatory & tavern-kitchen island levitation with localized pixel glow/steam
  - 3 independent levitating Craft Architecture islands (Data Vault, API Clockwork, UI Shrine)
    with inverse-phase breathing contact shadows and multi-particle golden mana streams
  - 3D isometric voxel-pixel language pillars inside an animated Open Illuminated Grimoire
  - True front/back orbital depth ring on Solar System AR + 3D isometric miniature plinths on Row 3
  - Shared adaptive palette quantization for 100% flicker-free static pixels & fast GitHub loading
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "rpg-v4"
ART_DIR = Path(r"C:\Users\Sutan Arlie Johan\.gemini\antigravity-cli\brain\d744064e-6002-46d4-aed5-188cc03b89d1")

ART_FILES = {
    "hero_dark": ART_DIR / "hd2d_hero_dark_1797060616131.jpg",
    "hero_light": ART_DIR / "hd2d_hero_light_1797060634743.jpg",
    "maus": ART_DIR / "hd2d_maus_kitchen_1797060616455.jpg",
    "island_data": ART_DIR / "hd2d_island_data_1797060616745.jpg",
    "island_api": ART_DIR / "hd2d_island_api_v2_1797060663802.jpg",
    "island_ui": ART_DIR / "hd2d_island_ui_v2_1797060673074.jpg",
    "portrait_dark": ART_DIR / "portrait_dark_1796181847622.jpg",
    "portrait_light": ART_DIR / "portrait_light_1796181868747.jpg",
    "skill": ART_DIR / "skill_spire_1796181862403.jpg",
    "solar": ART_DIR / "solar_orrery_1796181872992.jpg",
    "footer_dark": ART_DIR / "footer_dark_1796181854293.jpg",
    "footer_light": ART_DIR / "footer_light_1796181874040.jpg",
}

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
    "M": ["#.#", "###", "###", "#.#", "#.#"],
    "N": ["###", "#.#", "#.#", "#.#", "#.#"],
    "O": [".#.", "#.#", "#.#", "#.#", ".#."],
    "P": ["##.", "#.#", "##.", "#..", "#.."],
    "Q": [".#.", "#.#", "#.#", "##.", "..#"],
    "R": ["##.", "#.#", "##.", "#.#", "#.#"],
    "S": [".##", "#..", ".#.", "..#", "##."],
    "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"],
    "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#.#", "#.#", "###", "###", "#.#"],
    "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    "Y": ["#.#", "#.#", ".#.", ".#.", ".#."],
    "Z": ["###", "..#", ".#.", "#..", "###"],
    "0": ["###", "#.#", "#.#", "#.#", "###"],
    "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["##.", "..#", ".#.", "#..", "###"],
    "3": ["##.", "..#", ".#.", "..#", "##."],
    "4": ["#.#", "#.#", "###", "..#", "..#"],
    "5": ["###", "#..", "##.", "..#", "##."],
    "6": [".##", "#..", "###", "#.#", "###"],
    "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"],
    "9": ["###", "#.#", "###", "..#", "##."],
    " ": ["..", "..", "..", "..", ".."],
    ".": [".", ".", ".", ".", "#"],
    ":": [".", "#", ".", "#", "."],
    "-": ["...", "...", "###", "...", "..."],
    "/": ["..#", "..#", ".#.", "#..", "#.."],
    "·": [".", ".", "#", ".", "."],
    "&": [".#.", "#.#", ".#.", "#.#", ".##"],
    "+": ["...", ".#.", "###", ".#.", "..."],
    "!": ["#", "#", "#", ".", "#"],
    "'": ["#", "#", ".", ".", "."],
}


def hex_rgb(code: str) -> tuple[int, int, int]:
    h = code.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def blend(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def load_font(names: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    font_dir = Path(r"C:\Windows\Fonts")
    for n in names:
        p = font_dir / n
        if p.is_file():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def palettes(mode: str) -> dict[str, tuple[int, int, int]]:
    if mode == "dark":
        return {
            "canvas": hex_rgb("#0d1117"),
            "bg": hex_rgb("#141824"),
            "bg_hi": hex_rgb("#1c2234"),
            "bg_deep": hex_rgb("#0d111b"),
            "bg_shell": hex_rgb("#101420"),
            "stage": hex_rgb("#141824"),
            "frame_out": hex_rgb("#06080e"),
            "frame_hi": hex_rgb("#566485"),
            "frame_mid": hex_rgb("#343e57"),
            "frame_lo": hex_rgb("#202739"),
            "frame_in": hex_rgb("#090c14"),
            "inner_hi": hex_rgb("#2d3750"),
            "inner_lo": hex_rgb("#0d111b"),
            "brass_hi": hex_rgb("#fff0b5"),
            "brass": hex_rgb("#dba446"),
            "brass_lo": hex_rgb("#875c1d"),
            "text": hex_rgb("#f5eedc"),
            "text_sub": hex_rgb("#c4bba7"),
            "text_mut": hex_rgb("#9a9384"),
            "text_sh": hex_rgb("#07090f"),
            "gold": hex_rgb("#f0b954"),
            "gold_hi": hex_rgb("#fff2c2"),
            "ember": hex_rgb("#e57a52"),
            "crimson": hex_rgb("#c9533e"),
            "crimson_dk": hex_rgb("#7a2c20"),
            "emerald": hex_rgb("#68c992"),
            "emerald_bg": hex_rgb("#162c24"),
            "tag_bg": hex_rgb("#1b2133"),
            "tag_bd": hex_rgb("#485575"),
            "glow_rune": hex_rgb("#65e0cc"),
            "lantern_glow": hex_rgb("#ffcb6b"),
            "wood_0": hex_rgb("#211310"),
            "wood_1": hex_rgb("#3a2218"),
            "wood_2": hex_rgb("#5c3622"),
            "wood_3": hex_rgb("#9c643c"),
            "page": hex_rgb("#f2e8ce"),
            "steel_0": hex_rgb("#1f2638"),
            "steel_1": hex_rgb("#3b4763"),
            "steel_2": hex_rgb("#68789c"),
            "steel_3": hex_rgb("#b0bedb"),
            "water_0": hex_rgb("#133147"),
            "water_1": hex_rgb("#1f5470"),
            "water_2": hex_rgb("#52a8c2"),
            "star": hex_rgb("#fff9e3"),
            "divider": hex_rgb("#28324a"),
        }
    return {
        "canvas": hex_rgb("#ffffff"),
        "bg": hex_rgb("#f6efe0"),
        "bg_hi": hex_rgb("#fcf7ec"),
        "bg_deep": hex_rgb("#ebe1cc"),
        "bg_shell": hex_rgb("#efe6d3"),
        "stage": hex_rgb("#141824"),
        "frame_out": hex_rgb("#4a331d"),
        "frame_hi": hex_rgb("#b08a5d"),
        "frame_mid": hex_rgb("#8c6840"),
        "frame_lo": hex_rgb("#694a2b"),
        "frame_in": hex_rgb("#3d2916"),
        "inner_hi": hex_rgb("#fffdf7"),
        "inner_lo": hex_rgb("#d9cab0"),
        "brass_hi": hex_rgb("#fae093"),
        "brass": hex_rgb("#c48a2b"),
        "brass_lo": hex_rgb("#784e14"),
        "text": hex_rgb("#1b1611"),
        "text_sub": hex_rgb("#473c30"),
        "text_mut": hex_rgb("#615344"),
        "text_sh": hex_rgb("#e8dcc5"),
        "gold": hex_rgb("#8c5611"),
        "gold_hi": hex_rgb("#d4922a"),
        "ember": hex_rgb("#ad3f18"),
        "crimson": hex_rgb("#b53f2a"),
        "crimson_dk": hex_rgb("#7d2618"),
        "emerald": hex_rgb("#1c6940"),
        "emerald_bg": hex_rgb("#dfede3"),
        "tag_bg": hex_rgb("#ede3cf"),
        "tag_bd": hex_rgb("#b59d78"),
        "glow_rune": hex_rgb("#1f8278"),
        "lantern_glow": hex_rgb("#f5c25b"),
        "wood_0": hex_rgb("#362014"),
        "wood_1": hex_rgb("#543421"),
        "wood_2": hex_rgb("#784d30"),
        "wood_3": hex_rgb("#9e6b43"),
        "page": hex_rgb("#fffaf0"),
        "steel_0": hex_rgb("#3d4659"),
        "steel_1": hex_rgb("#5e6a82"),
        "steel_2": hex_rgb("#8694b0"),
        "steel_3": hex_rgb("#c4cedf"),
        "water_0": hex_rgb("#3b738f"),
        "water_1": hex_rgb("#5c9cb8"),
        "water_2": hex_rgb("#9cd2e3"),
        "star": hex_rgb("#ffffff"),
        "divider": hex_rgb("#d4c4a8"),
    }


def put(px, w: int, h: int, x: int, y: int, c: tuple[int, int, int]) -> None:
    if 0 <= x < w and 0 <= y < h:
        px[x, y] = c


def rect(px, w: int, h: int, x0: int, y0: int, rw: int, rh: int, c: tuple[int, int, int]) -> None:
    for yy in range(max(0, y0), min(h, y0 + rh)):
        for xx in range(max(0, x0), min(w, x0 + rw)):
            px[xx, yy] = c


def draw_sprite(px, w: int, h: int, x0: int, y0: int, rows: list[str], pal: dict[str, tuple[int, int, int]], cell: int = 1) -> None:
    for ry, row in enumerate(rows):
        for rx, ch in enumerate(row):
            if ch in pal:
                if cell == 1:
                    put(px, w, h, x0 + rx, y0 + ry, pal[ch])
                else:
                    rect(px, w, h, x0 + rx * cell, y0 + ry * cell, cell, cell, pal[ch])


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
                tx, ty = cx + rx * scale, y + ry * scale
                if shadow is not None:
                    rect(px, w, h, tx + scale, ty + scale, scale, scale, shadow)
                if bevel is not None and ry == 0:
                    rect(px, w, h, tx, ty, scale, max(1, scale // 2), bevel)
                    if scale > 1:
                        rect(px, w, h, tx, ty + scale // 2, scale, scale - scale // 2, color)
                else:
                    rect(px, w, h, tx, ty, scale, scale, color)
        cx += (gw + 1) * scale
    return cx - x


def measure_3x5(text: str, scale: int = 1) -> int:
    w = 0
    for ch in text.upper():
        g = FONT_3X5.get(ch, FONT_3X5[" "])
        w += (len(g[0]) + 1) * scale
    return max(0, w - scale)


def draw_3x5(
    px, w: int, h: int, x: int, y: int, text: str,
    color: tuple[int, int, int], shadow: tuple[int, int, int] | None = None, scale: int = 1,
) -> int:
    cx = x
    for ch in text.upper():
        g = FONT_3X5.get(ch, FONT_3X5[" "])
        gw = len(g[0])
        for ry, row in enumerate(g):
            for rx, cell in enumerate(row):
                if cell != "#":
                    continue
                tx, ty = cx + rx * scale, y + ry * scale
                if shadow is not None:
                    rect(px, w, h, tx + scale, ty + scale, scale, scale, shadow)
                rect(px, w, h, tx, ty, scale, scale, color)
        cx += (gw + 1) * scale
    return cx - x


def draw_double_bezel_border(img: Image.Image, p: dict[str, tuple[int, int, int]], u: int = 3, mid_clasp: bool = True) -> None:
    """Machined Double-Bezel gilded brass & obsidian/oak pixel border with inner specular rim."""
    w, h = img.size
    px = img.load()
    # Chamfer corners cleanly to GitHub canvas color
    for cx, cy in ((0, 0), (w - 2 * u, 0), (0, h - 2 * u), (w - 2 * u, h - 2 * u)):
        rect(px, w, h, cx, cy, 2 * u, 2 * u, p["canvas"])
    # Outer dark outline
    rect(px, w, h, 3 * u, 0, w - 6 * u, u, p["frame_out"])
    rect(px, w, h, 3 * u, h - u, w - 6 * u, u, p["frame_out"])
    rect(px, w, h, 0, 3 * u, u, h - 6 * u, p["frame_out"])
    rect(px, w, h, w - u, 3 * u, u, h - 6 * u, p["frame_out"])
    for cx, cy in (
        (2 * u, u), (u, 2 * u), (w - 3 * u, u), (w - 2 * u, 2 * u),
        (2 * u, h - 2 * u), (u, h - 3 * u), (w - 3 * u, h - 2 * u), (w - 2 * u, h - 3 * u),
    ):
        rect(px, w, h, cx, cy, u, u, p["frame_out"])
    # Outer metallic bevel ring
    rect(px, w, h, 3 * u, u, w - 6 * u, u, p["frame_hi"])
    rect(px, w, h, u, 3 * u, u, h - 6 * u, p["frame_hi"])
    rect(px, w, h, 3 * u, h - 2 * u, w - 6 * u, u, p["frame_lo"])
    rect(px, w, h, w - 2 * u, 3 * u, u, h - 6 * u, p["frame_lo"])
    # Inner machined shadow groove (Double-Bezel recess)
    rect(px, w, h, 4 * u, 2 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 4 * u, h - 3 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 2 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    rect(px, w, h, w - 3 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    # Top 1px inner specular highlight rim
    rect(px, w, h, 5 * u, 3 * u, w - 10 * u, max(1, u - 1), p["inner_hi"])
    # 4 gilded corner filigree clasps
    for cx, cy, dx, dy in (
        (2 * u, 2 * u, u, u),
        (w - 3 * u, 2 * u, -u, u),
        (2 * u, h - 3 * u, u, -u),
        (w - 3 * u, h - 3 * u, -u, -u),
    ):
        rect(px, w, h, cx, cy, u, u, p["brass_hi"])
        rect(px, w, h, cx + dx, cy, u, u, p["brass_hi"])
        rect(px, w, h, cx, cy + dy, u, u, p["brass_hi"])
        rect(px, w, h, cx + dx, cy + dy, u, u, p["brass"])
        rect(px, w, h, cx + 2 * dx, cy, u, u, p["brass"])
        rect(px, w, h, cx, cy + 2 * dy, u, u, p["brass"])
        rect(px, w, h, cx + 3 * dx, cy, u, u, p["brass_lo"])
        rect(px, w, h, cx, cy + 3 * dy, u, u, p["brass_lo"])
    if mid_clasp:
        mx = w // 2
        for yy in (u, h - 2 * u):
            rect(px, w, h, mx - 2 * u, yy, u, u, p["brass_lo"])
            rect(px, w, h, mx - u, yy, u, u, p["brass"])
            rect(px, w, h, mx, yy, u, u, p["brass_hi"])
            rect(px, w, h, mx + u, yy, u, u, p["brass"])
            rect(px, w, h, mx + 2 * u, yy, u, u, p["brass_lo"])


def add_radial_glow(
    img: Image.Image, cx: int, cy: int, radius: int,
    color: tuple[int, int, int], alpha_peak: int, pixel_step: int = 3,
) -> None:
    """Pixel-stepped radial warm light pulse with subtle 2x2 Bayer dither."""
    w, h = img.size
    px = img.load()
    r2 = radius * radius
    x0 = max(0, (cx - radius) // pixel_step * pixel_step)
    x1 = min(w, cx + radius + pixel_step)
    y0 = max(0, (cy - radius) // pixel_step * pixel_step)
    y1 = min(h, cy + radius + pixel_step)
    bayer = ((0.0, 0.5), (0.75, 0.25))
    for yy in range(y0, y1, pixel_step):
        for xx in range(x0, x1, pixel_step):
            d2 = (xx - cx) ** 2 + (yy - cy) ** 2
            if d2 >= r2:
                continue
            fall = (1.0 - math.sqrt(d2) / radius) ** 1.6
            a = fall * (alpha_peak / 255.0)
            b = bayer[(yy // pixel_step) & 1][(xx // pixel_step) & 1]
            if a * 3.0 < b * 0.65:
                continue
            c0 = px[xx, yy]
            nc = (
                min(255, int(c0[0] + (color[0] - c0[0] * 0.35) * a)),
                min(255, int(c0[1] + (color[1] - c0[1] * 0.35) * a)),
                min(255, int(c0[2] + (color[2] - c0[2] * 0.35) * a)),
            )
            rect(px, w, h, xx, yy, pixel_step, pixel_step, nc)


def draw_pixel_sparkle(
    px, w: int, h: int, cx: int, cy: int, size: int,
    hi: tuple[int, int, int], mid: tuple[int, int, int], u: int = 3,
) -> None:
    rect(px, w, h, cx, cy, u, u, hi)
    if size >= 1:
        for dx, dy in ((-u, 0), (u, 0), (0, -u), (0, u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, mid)
    if size >= 2:
        for dx, dy in ((-2 * u, 0), (2 * u, 0), (0, -2 * u), (0, 2 * u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, mid)
        for dx, dy in ((-u, 0), (u, 0), (0, -u), (0, u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, hi)


def draw_contact_shadow(
    img: Image.Image, cx: int, cy: int, rx: int, ry: int,
    shadow_col: tuple[int, int, int], peak_alpha: float = 0.58, step: int = 3,
) -> None:
    """Pixel-stepped elliptical contact shadow beneath levitating 3D isometric islands."""
    w, h = img.size
    px = img.load()
    for yy in range(max(0, cy - ry), min(h, cy + ry + 1), step):
        for xx in range(max(0, cx - rx), min(w, cx + rx + 1), step):
            nx = (xx - cx) / max(1, rx)
            ny = (yy - cy) / max(1, ry)
            d2 = nx * nx + ny * ny
            if d2 >= 1.0:
                continue
            a = ((1.0 - d2) ** 1.4) * peak_alpha
            c0 = px[xx, yy]
            rect(px, w, h, xx, yy, step, step, blend(c0, shadow_col, a))


def crisp_pixel_resize(img: Image.Image, target_w: int, target_h: int, pixel_grid: int = 2) -> Image.Image:
    gw, gh = max(1, target_w // pixel_grid), max(1, target_h // pixel_grid)
    small = img.resize((gw, gh), Image.Resampling.LANCZOS)
    return small.resize((target_w, target_h), Image.Resampling.NEAREST)


def extract_floating_island_rgba(
    src_path: Path,
    crop_box: tuple[int, int, int, int],
    target_size: tuple[int, int],
    pixel_grid: int = 2,
    lo_dist: float = 14.0,
    hi_dist: float = 34.0,
) -> Image.Image:
    """Extract a 3D isometric floating island from uniform background into crisp RGBA for levitation."""
    raw = Image.open(src_path).convert("RGB")
    bg_ref = raw.getpixel((10, 10))
    cropped = raw.crop(crop_box)
    scaled = crisp_pixel_resize(cropped, target_size[0], target_size[1], pixel_grid=pixel_grid)
    rgba = scaled.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    span = max(1.0, hi_dist - lo_dist)
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            dist = math.sqrt((r - bg_ref[0]) ** 2 + (g - bg_ref[1]) ** 2 + (b - bg_ref[2]) ** 2)
            if dist <= lo_dist:
                a = 0
            elif dist >= hi_dist:
                a = 255
            else:
                a = int(255 * ((dist - lo_dist) / span))
            px[x, y] = (r, g, b, a)
    return rgba


def save_quantized_apng(frames_rgb: list[Image.Image], out_path: Path, durations: int | list[int], colors: int = 192) -> None:
    """Quantize all frames against a shared flicker-free palette for ultra-crisp, compact APNGs."""
    sample_w, sample_h = frames_rgb[0].size
    mid_idx = len(frames_rgb) // 2
    sample = Image.new("RGB", (sample_w, sample_h * 2))
    sample.paste(frames_rgb[0], (0, 0))
    sample.paste(frames_rgb[mid_idx], (0, sample_h))
    pal_img = sample.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)

    q_frames = [fr.quantize(palette=pal_img, dither=Image.Dither.NONE) for fr in frames_rgb]
    q_frames[0].save(
        out_path,
        save_all=True,
        append_images=q_frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    print(f"Rendered {out_path.name}: {out_path.stat().st_size / 1024:.1f} KB ({len(q_frames)}f)")


# ---------------------------------------------------------------------------
# 1. HD-2D 3D ISOMETRIC FLOATING OBSERVATORY HERO (1200x456)
#    gpt-taste Hero: wide 1-line display H1, ZERO hero badge spam, 2.5D island float
# ---------------------------------------------------------------------------
def build_hero_layers(mode: str) -> tuple[Image.Image, Image.Image, int, int]:
    """Return (static_bg_with_typo, floating_island_rgba, island_x0, island_y0)."""
    w, h = 1200, 456
    p = palettes(mode)
    src = Image.open(ART_FILES[f"hero_{mode}"]).convert("RGB")

    # Background sky gradient matched pixel-exact to left sky band of generated HD-2D canvas
    bg = Image.new("RGB", (w, h))
    bpx = bg.load()
    scaled_full = crisp_pixel_resize(src, 824, 464, pixel_grid=2)
    spx = scaled_full.load()
    for y in range(h):
        rc = spx[368, min(463, y + 4)]
        for x in range(w):
            bpx[x, y] = rc

    # Subtle radial warm atmospheric glow behind the right 3D floating island
    add_radial_glow(bg, 946, 224, 240, p["lantern_glow"], 30 if mode == "dark" else 22, pixel_step=4)

    # Subtle ambient distant stars in dark sky (left & right backdrop behind floating island)
    if mode == "dark":
        c_top = spx[368, 8]
        for sx, sy in (
            (92, 34), (218, 28), (384, 48), (540, 32), (620, 96), (642, 206),
            (592, 354), (664, 412), (488, 392), (1142, 42), (1160, 396), (722, 46),
        ):
            rect(bpx, w, h, sx, sy, 2, 2, blend(p["star"], c_top, 0.35))

    # Extract floating 3D isometric observatory island cleanly from right half of 1344x756 source
    island_crop = scaled_full.crop((370, 8, 822, 452))  # 452x444 containing entire floating island + sky margin
    island_rgba = island_crop.convert("RGBA")
    ipx = island_rgba.load()
    iw, ih = island_rgba.size

    # Feather the outer edges of the island crop smoothly into the sky gradient (zero hard box!)
    for y in range(ih):
        wy = min(1.0, min(y, ih - 1 - y) / 26.0)
        for x in range(iw):
            wx = min(1.0, x / 54.0, (iw - 1 - x) / 18.0)
            a = int(255 * max(0.0, min(1.0, wx * wy)))
            r, g, b, _ = ipx[x, y]
            ipx[x, y] = (r, g, b, a)

    # Editorial Typography on calm uncluttered left 54% (gpt-taste 2-line iron rule, ZERO badge spam!)
    draw_3x5(bpx, w, h, 46, 56, "DEPOK · GUILD OBSERVATORY", p["gold"], p["text_sh"], scale=3)
    rect(bpx, w, h, 46, 82, 420, 3, p["brass_lo"])
    rect(bpx, w, h, 46, 82, 136, 3, p["brass"])
    rect(bpx, w, h, 182, 82, 8, 3, p["brass_hi"])

    font_h1 = load_font(("georgiab.ttf", "georgia.ttf"), 60)
    font_role = load_font(("georgiab.ttf", "georgia.ttf"), 24)
    font_company = load_font(("segoeui.ttf", "arial.ttf"), 19)
    font_lead = load_font(("segoeui.ttf", "arial.ttf"), 16)
    font_meta = load_font(("consolab.ttf", "consola.ttf"), 13)

    draw = ImageDraw.Draw(bg)
    # Single commanding wide horizontal line: "Sutan Arlie Johan"
    if mode == "dark":
        draw.text((48, 114), "Sutan Arlie Johan", fill=p["text_sh"], font=font_h1)
    draw.text((46, 111), "Sutan Arlie Johan", fill=p["text"], font=font_h1)

    # Clear role + company hierarchy
    draw.text((46, 198), "Web Developer Intern", fill=p["text"], font=font_role)
    draw.text((46, 232), "PT Kamiko Cipta Solusi · Backend & Full-Stack", fill=p["gold"], font=font_company)

    # Crisp positioning statement (concise 2 lines max, zero fluff)
    draw.text((46, 282), "Turning operational workflows and relational data into", fill=p["text_sub"], font=font_lead)
    draw.text((46, 306), "dependable Laravel APIs and TypeScript product interfaces.", fill=p["text_sub"], font=font_lead)

    # Clean architectural bottom rule + single monospace stack signature (NO cluttered pill spam!)
    rect(bpx, w, h, 46, 356, 540, 2, p["divider"])
    rect(bpx, w, h, 46, 355, 84, 3, p["brass"])
    draw.text((46, 376), "LARAVEL 12  ·  TYPESCRIPT  ·  POSTGRESQL  ·  NEXT.JS", fill=p["text_mut"], font=font_meta)

    return bg, island_rgba, 734, 6


def render_hero(mode: str) -> None:
    p = palettes(mode)
    bg_static, island_rgba, ix0, iy0 = build_hero_layers(mode)
    w, h = bg_static.size
    frames: list[Image.Image] = []
    n_frames = 20

    for f in range(n_frames):
        ang = (f / n_frames) * math.tau
        pulse = math.sin(ang)
        dy = int(round(math.sin(ang) * 5))

        fr = bg_static.copy()
        # Subtle breathing shadow beneath the floating 3D observatory island
        sh_rx = int(124 - dy * 2.5)
        sh_ry = int(18 - dy * 0.4)
        draw_contact_shadow(
            fr, 956, 434, sh_rx, sh_ry,
            hex_rgb("#05070d") if mode == "dark" else hex_rgb("#c7b596"),
            peak_alpha=0.45 if mode == "dark" else 0.32,
            step=3,
        )
        # Paste the levitating 3D isometric observatory island cleanly at iy0 + dy
        fr.paste(island_rgba, (ix0, iy0 + dy), island_rgba)
        px = fr.load()

        if mode == "dark":
            # 1. Hanging brass lantern warm flicker (shifts with island dy!)
            add_radial_glow(fr, 954, 136 + dy, int(62 + pulse * 9), p["lantern_glow"], int(76 + pulse * 24), pixel_step=3)
            # 2. Glowing open spellbook + rising cyan/gold runes
            add_radial_glow(fr, 994, 232 + dy, int(42 + pulse * 7), p["glow_rune"], int(62 + pulse * 20), pixel_step=3)
            for ri in range(4):
                prog = (f + ri * 5) % n_frames
                ry = 228 + dy - prog * 3
                rx = 974 + ri * 12 + int(math.sin((f + ri * 3) * 0.7) * 4)
                rect(px, w, h, rx, ry, 3, 3, p["glow_rune"] if ri % 2 == 0 else p["gold_hi"])
            # 3. Twin floor candles on right stone edge
            add_radial_glow(fr, 1088, 250 + dy, int(34 + pulse * 5), p["lantern_glow"], int(64 + pulse * 20), pixel_step=3)
            # 4. Steaming ceramic mug beside ginger cat
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = 294 + dy - prog * 2
                sx = 978 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                if sy > 250:
                    rect(px, w, h, sx, sy, 3, 3, p["page"])
            # 5. Cute ginger pixel cat happy purr-sparkle
            if 8 <= f <= 15:
                k = f - 8
                draw_pixel_sparkle(px, w, h, 956, 278 + dy - k * 2, 1 if k in (2, 3, 4) else 0, p["gold_hi"], p["gold"], u=2)
            # 6. Multi-depth twinkling stars & diagonal shooting star in starry void
            for sx, sy, ph in ((690, 62, 0), (742, 114, 3), (1142, 74, 6), (674, 326, 9), (1148, 342, 12)):
                if (f // 2 + ph) % 4 == 0:
                    draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["star"], u=2)
            if 4 <= f <= 11:
                k = f - 4
                sx, sy = 640 + k * 20, 42 + k * 7
                rect(px, w, h, sx, sy, 3, 3, p["gold_hi"])
                rect(px, w, h, sx - 4, sy - 2, 3, 2, p["star"])
                rect(px, w, h, sx - 8, sy - 3, 3, 2, p["glow_rune"])
        else:
            # 1. Warm morning sunbeam pulse across arched window & brass armillary sphere
            add_radial_glow(fr, 938, 198 + dy, int(68 + pulse * 10), p["lantern_glow"], int(44 + pulse * 16), pixel_step=3)
            # 2. Desk lamp soft golden glow
            add_radial_glow(fr, 990, 226 + dy, int(36 + pulse * 6), p["lantern_glow"], int(48 + pulse * 16), pixel_step=3)
            # 3. Brass armillary glint
            if f % 5 < 2:
                draw_pixel_sparkle(px, w, h, 936, 186 + dy, 1, p["star"], p["gold_hi"], u=2)
            # 4. Steaming mug & cute ginger pixel cat sparkle on stone parapet
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = 276 + dy - prog * 2
                sx = 860 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                if sy > 236:
                    rect(px, w, h, sx, sy, 3, 3, p["text_mut"])
            if 8 <= f <= 15:
                k = f - 8
                draw_pixel_sparkle(px, w, h, 888, 266 + dy - k * 2, 1 if k in (2, 3, 4) else 0, p["star"], p["brass"], u=2)
            # 5. Sunlit floating dust motes drifting across observatory
            for mx, my, ph in ((740, 128, 0), (1126, 152, 5), (712, 324, 10), (1120, 316, 15)):
                a2 = ((f + ph) / n_frames) * math.tau
                rect(px, w, h, int(mx + math.cos(a2) * 8), int(my + math.sin(a2) * 5), 3, 3, p["gold_hi"])

        # Drifting warm golden fireflies around the 3D observatory
        for fx0, fy0, ph in ((754, 188, 0), (1122, 196, 5), (840, 74, 10), (1052, 362, 15)):
            a2 = ((f + ph) / n_frames) * math.tau
            fx = int(fx0 + math.sin(a2) * 10)
            fy = int(fy0 + math.cos(a2 * 2) * 5)
            if (f + ph) % 5 != 0:
                rect(px, w, h, fx, fy, 3, 3, p["gold_hi"] if mode == "dark" else p["brass"])

        draw_double_bezel_border(fr, p, u=3, mid_clasp=True)
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"hero-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 2. SUTAN · GUILD ARCHITECT MACHINED DOUBLE-BEZEL JRPG DIALOG BOX (1200x198)
# ---------------------------------------------------------------------------
def render_dialog(mode: str) -> None:
    w, h = 1200, 198
    p = palettes(mode)

    port_src = Image.open(ART_FILES[f"portrait_{mode}"]).convert("RGB")
    port_img = crisp_pixel_resize(port_src, 132, 132, pixel_grid=2)

    slides = [
        ("Welcome, traveler. I'm Sutan Arlie Johan,", "a Backend & Full-Stack Builder from Depok."),
        ("Web Developer Intern at PT Kamiko Cipta", "Solusi, building Laravel & TypeScript apps."),
        ("Explore Selected Quests below for live work,", "or summon me via Email & LinkedIn anytime."),
    ]

    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        row_c = blend(p["bg_hi"], p["bg_deep"], t)
        for x in range(w):
            bpx[x, y] = row_c
    draw_double_bezel_border(base, p, u=3, mid_clasp=False)

    # Iconic nameplate "SUTAN · GUILD ARCHITECT"
    np_txt = "SUTAN · GUILD ARCHITECT"
    np_w = measure_3x5(np_txt, scale=3) + 40
    rect(bpx, w, h, 38, 0, np_w, 32, p["frame_out"])
    rect(bpx, w, h, 41, 3, np_w - 6, 26, p["brass"])
    rect(bpx, w, h, 44, 6, np_w - 12, 20, p["bg_deep"])
    rect(bpx, w, h, 41, 3, 6, 6, p["brass_hi"])
    rect(bpx, w, h, 38 + np_w - 9, 3, 6, 6, p["brass_hi"])
    draw_3x5(bpx, w, h, 58, 9, np_txt, p["gold_hi"] if mode == "dark" else p["gold"], scale=3)

    # Double-bezel portrait housing
    rect(bpx, w, h, 35, 41, 144, 144, p["frame_out"])
    rect(bpx, w, h, 38, 44, 138, 138, p["brass"])
    rect(bpx, w, h, 38, 44, 9, 9, p["brass_hi"])
    rect(bpx, w, h, 167, 44, 9, 9, p["brass_hi"])
    base.paste(port_img, (41, 47))

    frames: list[Image.Image] = []
    durations: list[int] = []

    for s_idx, (line1, line2) in enumerate(slides):
        total = len(line1) + len(line2)
        steps = list(range(6, total, 6)) + [total]

        for ti, shown in enumerate(steps):
            fr = base.copy()
            px = fr.load()
            if shown < total and ti % 2 == 0:
                rect(px, w, h, 38, 44, 138, 3, p["gold_hi"])
                rect(px, w, h, 38, 179, 138, 3, p["gold_hi"])
            if mode == "dark" and ti % 3 == 0:
                draw_pixel_sparkle(px, w, h, 58, 60, 1, p["gold_hi"], p["star"], u=2)

            s1 = line1[:min(shown, len(line1))]
            s2 = line2[:max(0, shown - len(line1))]
            w1 = draw_5x7(px, w, h, 204, 62, s1, p["text"], p["text_sh"], scale=4)
            if s2:
                w2 = draw_5x7(px, w, h, 204, 108, s2, p["text"], p["text_sh"], scale=4)
                if shown < total:
                    rect(px, w, h, 204 + w2 + 8, 108, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])
            elif shown < total:
                rect(px, w, h, 204 + w1 + 8, 62, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])

            for pip in range(3):
                pxc = 1024 + pip * 24
                rect(px, w, h, pxc, 160, 12, 12, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 3, 163, 6, 6, p["gold_hi"])

            frames.append(fr)
            durations.append(75)

        for hi_i in range(8):
            fr = base.copy()
            px = fr.load()
            if hi_i in (2, 3, 4):
                draw_pixel_sparkle(px, w, h, 156, 138, 1 if hi_i == 3 else 0, p["gold_hi"], p["gold"], u=2)
            if mode == "dark" and hi_i % 2 == 0:
                draw_pixel_sparkle(px, w, h, 152, 62, 1, p["gold_hi"], p["star"], u=2)

            draw_5x7(px, w, h, 204, 62, line1, p["text"], p["text_sh"], scale=4)
            draw_5x7(px, w, h, 204, 108, line2, p["text"], p["text_sh"], scale=4)

            for pip in range(3):
                pxc = 1024 + pip * 24
                rect(px, w, h, pxc, 160, 12, 12, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 3, 163, 6, 6, p["gold_hi"])

            cy = 154 + (hi_i % 2) * 4
            tri = ["#######", ".#####.", "..###..", "...#..."]
            draw_sprite(px, w, h, 1118, cy + 3, tri, {"#": p["text_sh"]}, cell=3)
            draw_sprite(px, w, h, 1118, cy, tri, {"#": p["gold_hi"] if (hi_i % 2 == 0) else p["gold"]}, cell=3)

            frames.append(fr)
            durations.append(420)

    save_quantized_apng(frames, OUT_DIR / f"dialog-{mode}.png", durations=durations, colors=192)


# ---------------------------------------------------------------------------
# 3. CRAFT ARCHITECTURE: 3 LEVITATING 3D ISOMETRIC HD-2D ISLANDS (1200x480)
#    ZERO cheap "01 ·" meta-label; independent phase-offset levitation + breathing shadows!
# ---------------------------------------------------------------------------
def render_architecture(mode: str) -> None:
    w, h = 1200, 480
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 28)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_node = load_font(("georgiab.ttf", "georgia.ttf"), 20)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12.5)

    # Load & extract our 3 matching 3D isometric floating voxel-pixel islands
    islands = [
        extract_floating_island_rgba(ART_FILES["island_data"], (130, 130, 894, 894), (214, 214), pixel_grid=2),
        extract_floating_island_rgba(ART_FILES["island_api"], (130, 116, 894, 880), (214, 214), pixel_grid=2),
        extract_floating_island_rgba(ART_FILES["island_ui"], (130, 120, 894, 884), (214, 214), pixel_grid=2),
    ]

    # Build clean base frame
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    # Recessed twilight observatory diorama bay (y=164..394) so glowing 3D islands pop identically in BOTH modes!
    bay_x0, bay_y0, bay_w, bay_h = 38, 166, 1124, 226
    stage_bg = hex_rgb("#121622")
    stage_hi = hex_rgb("#1a2033")
    rect(bpx, w, h, bay_x0 - 3, bay_y0 - 3, bay_w + 6, bay_h + 6, p["frame_out"])
    rect(bpx, w, h, bay_x0, bay_y0, bay_w, bay_h, p["brass"] if mode == "dark" else p["frame_mid"])
    for yy in range(bay_y0 + 3, bay_y0 + bay_h - 3):
        t = (yy - bay_y0) / max(1, bay_h)
        sc = blend(stage_hi, stage_bg, abs(t - 0.45) * 1.4)
        for xx in range(bay_x0 + 3, bay_x0 + bay_w - 3):
            bpx[xx, yy] = sc
    # Subtle astral blueprint dot-grid & celestial rings inside diorama bay
    grid_c = hex_rgb("#2c3552")
    for yy in range(bay_y0 + 18, bay_y0 + bay_h - 14, 24):
        for xx in range(bay_x0 + 20, bay_x0 + bay_w - 16, 24):
            rect(bpx, w, h, xx, yy, 2, 2, grid_c)
    for rad in (148, 260):
        for deg in range(0, 360, 4):
            r = math.radians(deg)
            gx = int(600 + math.cos(r) * rad)
            gy = int(280 + math.sin(r) * rad * 0.34)
            if bay_x0 + 6 < gx < bay_x0 + bay_w - 6 and bay_y0 + 6 < gy < bay_y0 + bay_h - 6:
                rect(bpx, w, h, gx, gy, 2, 2, grid_c)

    # Clean editorial micro-HUD eyebrow (ZERO "01 ·" meta-label!)
    draw_3x5(bpx, w, h, 42, 34, "CRAFT ARCHITECTURE", p["gold"], p["text_sh"], scale=3)
    rmeta = "ISOMETRIC PIPELINE · DATA · API · UI"
    draw_3x5(bpx, w, h, 1158 - measure_3x5(rmeta, scale=2), 38, rmeta, p["text_mut"], scale=2)
    rect(bpx, w, h, 42, 56, 1116, 2, p["divider"])
    rect(bpx, w, h, 42, 55, 138, 3, p["brass"])
    rect(bpx, w, h, 180, 55, 8, 3, p["brass_hi"])

    draw_b = ImageDraw.Draw(base)
    draw_b.text((42, 70), "From database schema to deployed product.", fill=p["text"], font=font_title)
    draw_b.text((42, 108), "Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.", fill=p["text_sub"], font=font_sub)
    draw_b.text((42, 130), "Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.", fill=p["text_sub"], font=font_sub)

    centers = (224, 600, 976)
    for lx, title, sub in (
        (centers[0], "Data & Domain", "PostgreSQL · MySQL · Supabase"),
        (centers[1], "API & Automation", "Laravel · PHP · REST API · Workflows"),
        (centers[2], "Product Interface", "TypeScript · Next.js · Tailwind CSS"),
    ):
        draw_b.text((lx, 404), title, fill=p["text"], font=font_node, anchor="mt")
        draw_b.text((lx, 434), sub, fill=p["text_mut"], font=font_mono, anchor="mt")

    draw_double_bezel_border(base, p, u=3, mid_clasp=True)

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi = hex_rgb("#fff2c2")
    gold_mid = hex_rgb("#f0b954")
    brass_lo = hex_rgb("#875c1d")
    ember = hex_rgb("#e57a52")
    rune = hex_rgb("#65e0cc")

    for f in range(n_frames):
        ang = (f / n_frames) * math.tau
        fr = base.copy()
        px = fr.load()

        # Flowing golden 3D mana conduits connecting Data -> API -> UI
        for x_start in (338, 714):
            y_beam = 278
            rect(px, w, h, x_start, y_beam, 148, 3, hex_rgb("#26304a"))
            for dx in range(6, 142, 14):
                rect(px, w, h, x_start + dx, y_beam, 8, 3, brass_lo)
            # Twin animated glowing mana comets traveling left-to-right
            for wave_off in (0, 74):
                ox = x_start + ((f * 7 + wave_off) % 142)
                for trail, col in ((0, gold_hi), (-6, gold_mid), (-12, ember), (-18, brass_lo)):
                    tx = ox + trail
                    if x_start <= tx < x_start + 144:
                        sz = 7 if trail == 0 else (5 if trail == -6 else 3)
                        rect(px, w, h, tx, y_beam + 1 - sz // 2, sz, sz, col)
            # Arrowhead entering next island
            ax = x_start + 142
            rect(px, w, h, ax, y_beam - 2, 4, 7, gold_mid)
            rect(px, w, h, ax + 4, y_beam, 4, 3, gold_hi)

        # Render each of the 3 3D isometric floating islands with phase-shifted levitation + breathing contact shadow!
        for idx, (cx, isl) in enumerate(zip(centers, islands)):
            phase = ang + idx * 2.1
            dy = int(round(math.sin(phase) * 5))
            pulse = math.sin(phase)

            # Inverse-phase breathing contact shadow on diorama bay floor
            sh_rx = int(76 - dy * 2.4)
            sh_ry = int(12 - dy * 0.4)
            draw_contact_shadow(fr, cx, 372, sh_rx, sh_ry, hex_rgb("#04060c"), peak_alpha=0.72, step=3)

            # Soft ambient under-glow & paste floating 3D island
            gcol = rune if idx == 0 else (gold_mid if idx == 1 else rune)
            add_radial_glow(fr, cx, 274 + dy, 96, gcol, int(30 + pulse * 10), pixel_step=4)
            fr.paste(isl, (cx - isl.width // 2, 174 + dy), isl)
            px = fr.load()

            # Localized animated accents moving WITH each floating island
            if idx == 0:
                # Rising cyan-gold data sparks above open grimoire & crystals
                add_radial_glow(fr, cx, 250 + dy, 46, gold_mid, int(42 + pulse * 14), pixel_step=3)
                for si in range(3):
                    prog = (f + si * 7) % n_frames
                    rect(px, w, h, cx - 54 + si * 54, 266 + dy - prog * 3, 3, 3, rune if si != 1 else gold_hi)
            elif idx == 1:
                # Pulsing central golden API energy conduit ring + tiny rising steam puffs
                add_radial_glow(fr, cx, 224 + dy, int(54 + pulse * 8), gold_mid, int(68 + pulse * 22), pixel_step=3)
                if f % 4 < 2:
                    draw_pixel_sparkle(px, w, h, cx, 220 + dy, 1, gold_hi, ember, u=2)
                for sx_off in (-58, 58):
                    prog = (f + (0 if sx_off < 0 else 10)) % n_frames
                    rect(px, w, h, cx + sx_off, 248 + dy - prog * 2, 3, 3, hex_rgb("#b0bedb"))
            else:
                # Radiant UI crystal lantern core + rising golden sparkles
                add_radial_glow(fr, cx, 268 + dy, int(52 + pulse * 8), rune, int(64 + pulse * 20), pixel_step=3)
                for si in range(3):
                    prog = (f + si * 6) % n_frames
                    rect(px, w, h, cx - 44 + si * 44, 268 + dy - prog * 3, 3, 3, gold_hi if si == 1 else rune)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"architecture-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 4. HD-2D 3D ISOMETRIC FLOATING MAU'S KITCHEN DIORAMA (1200x416)
# ---------------------------------------------------------------------------
def render_maus_kitchen(mode: str) -> None:
    w, h = 1200, 416
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 50)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consolab.ttf", "consola.ttf"), 14)

    # Extract 3D floating tavern-kitchen island cleanly (1344x756 -> crop 606..1316, 48..728 -> 336x322)
    kitchen_rgba = extract_floating_island_rgba(
        ART_FILES["maus"], (606, 48, 1316, 728), (336, 322), pixel_grid=2, lo_dist=13.0, hi_dist=32.0,
    )
    kx0, ky0 = 780, 22

    base = Image.new("RGB", (w, h), hex_rgb("#111520") if mode == "dark" else p["bg"])
    bpx = base.load()
    if mode == "dark":
        for y in range(h):
            rc = blend(hex_rgb("#151a28"), hex_rgb("#0e121c"), y / max(1, h - 1))
            for x in range(w):
                bpx[x, y] = rc
        add_radial_glow(base, 948, 194, 200, p["lantern_glow"], 34, pixel_step=4)
    else:
        for y in range(h):
            rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
            for x in range(w):
                bpx[x, y] = rc
        # Recessed Double-Bezel twilight hearth diorama window on the right half for crisp Light-mode harmony
        wx0, wy0, ww, wh = 706, 16, 466, 384
        rect(bpx, w, h, wx0 - 3, wy0 - 3, ww + 6, wh + 6, p["frame_out"])
        rect(bpx, w, h, wx0, wy0, ww, wh, p["brass"])
        rect(bpx, w, h, wx0 + 3, wy0 + 3, ww - 6, wh - 6, hex_rgb("#121622"))
        add_radial_glow(base, 948, 194, 190, hex_rgb("#ffcb6b"), 34, pixel_step=4)

    # Left Quest Plaque copy & crisp wide typography
    bw = measure_3x5("LIVE REALM", scale=3) + 42
    rect(bpx, w, h, 44, 38, bw, 33, p["emerald"])
    rect(bpx, w, h, 47, 41, bw - 6, 27, p["emerald_bg"])
    draw_3x5(bpx, w, h, 78, 47, "LIVE REALM", p["emerald"], scale=3)

    draw_b = ImageDraw.Draw(base)
    draw_b.text((44 + bw + 18, 46), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
    if mode == "dark":
        draw_b.text((46, 94), "Mau's Kitchen", fill=p["text_sh"], font=font_title)
    draw_b.text((44, 92), "Mau's Kitchen", fill=p["text"], font=font_title)
    draw_b.text((44, 174), "Customer menu discovery, structured ordering, and daily", fill=p["text_sub"], font=font_body)
    draw_b.text((44, 200), "kitchen admin operations running live in production.", fill=p["text_sub"], font=font_body)

    # Subtle bottom metadata tags on left
    tx = 44
    for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
        tw = measure_3x5(tag, scale=3) + 22
        rect(bpx, w, h, tx, 266, tw, 33, p["tag_bd"])
        rect(bpx, w, h, tx + 3, 269, tw - 6, 27, p["tag_bg"])
        rect(bpx, w, h, tx + 3, 269, tw - 6, 2, p["inner_hi"])
        draw_3x5(bpx, w, h, tx + 11, 275, tag, p["text"], scale=3)
        tx += tw + 12

    # Subtle engraved divider & live operations caption on left bottom
    rect(bpx, w, h, 44, 332, 580, 2, p["divider"])
    draw_3x5(bpx, w, h, 44, 352, "LIVE ORDER PIPELINE · MENU TO KITCHEN TO SERVED", p["text_mut"], scale=2)

    draw_double_bezel_border(base, p, u=3, mid_clasp=True)

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi = hex_rgb("#fff2c2")
    gold_mid = hex_rgb("#f0b954")
    ember = hex_rgb("#e57a52")
    emerald = hex_rgb("#68c992")
    steam_c = hex_rgb("#f2e8ce")

    for f in range(n_frames):
        ang = (f / n_frames) * math.tau
        pulse = math.sin(ang)
        dy = int(round(math.sin(ang) * 4))

        fr = base.copy()
        # Breathing elliptical shadow beneath the floating 3D kitchen island
        draw_contact_shadow(
            fr, 949, 344, int(124 - dy * 3), int(14 - dy * 0.4),
            hex_rgb("#05070e"), peak_alpha=0.72, step=3,
        )
        fr.paste(kitchen_rgba, (kx0, ky0 + dy), kitchen_rgba)
        px = fr.load()

        # Pulsing emerald live indicator dot
        rect(px, w, h, 56, 50, 9, 9, p["gold_hi"] if (f % 8) < 2 else p["emerald"])

        # 1. Brick hearth oven lively fire glow & rising ember sparks (scaled cleanly to 336x322)
        add_radial_glow(fr, kx0 + 111, ky0 + 136 + dy, int(48 + pulse * 8), hex_rgb("#ffcb6b"), int(74 + pulse * 24), pixel_step=3)
        for ei in range(3):
            ey = ky0 + 142 + dy - ((f * 3 + ei * 12) % 32)
            ex = kx0 + 104 + ei * 7 + int(math.sin((f + ei * 3) * 0.7) * 3)
            rect(px, w, h, ex, ey, 3, 3, gold_hi if ei % 2 == 0 else ember)

        # 2. Three hanging brass kitchen lanterns flickering warmly
        for lx, ly in ((kx0 + 92, ky0 + 112), (kx0 + 168, ky0 + 81), (kx0 + 233, ky0 + 108)):
            add_radial_glow(fr, lx, ly + dy, int(26 + pulse * 4), hex_rgb("#ffcb6b"), int(54 + pulse * 16), pixel_step=3)

        # 3. Curling pixel steam wisps from copper ramen pot AND counter ramen bowl
        for sx0, sy0 in ((kx0 + 215, ky0 + 134), (kx0 + 185, ky0 + 184)):
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = sy0 + dy - prog * 2
                sx = sx0 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                rect(px, w, h, sx, sy, 3, 3, steam_c)

        # 4. Gleaming golden cloche sparkle on oak counter
        if f % 6 < 3:
            draw_pixel_sparkle(px, w, h, kx0 + 141, ky0 + 180 + dy, 1 if f % 6 == 1 else 0, gold_hi, gold_mid, u=2)

        # 5. Cute ginger pixel cat on wooden stool purr-sparkle
        if 10 <= f <= 15:
            draw_pixel_sparkle(px, w, h, kx0 + 202, ky0 + 198 + dy - (f - 10) * 2, 1 if f in (12, 13) else 0, gold_hi, gold_mid, u=2)

        # 6. Double-Bezel illuminated order pipeline HUD cleanly centered below floating island (y=356..386)
        act = (f // 7) % 3
        for st_i, (sx, lbl, scol) in enumerate(((744, "MENU", hex_rgb("#68789c")), (882, "QUEUE", ember), (1020, "SERVED", emerald))):
            is_a = (st_i == act)
            rect(px, w, h, sx, 356, 114, 30, hex_rgb("#06080e"))
            rect(px, w, h, sx + 3, 359, 108, 24, hex_rgb("#dba446") if is_a else hex_rgb("#26304a"))
            rect(px, w, h, sx + 6, 362, 102, 18, hex_rgb("#0d111b"))
            rect(px, w, h, sx + 51, 352, 12, 4, gold_hi if is_a else scol)
            lw = measure_3x5(lbl, scale=2)
            draw_3x5(px, w, h, sx + 57 - lw // 2, 366, lbl, gold_hi if is_a else hex_rgb("#c4bba7"), scale=2)
        for ax in (860, 998):
            rect(px, w, h, ax, 370, 20, 3, hex_rgb("#875c1d"))
            rect(px, w, h, ax + ((f * 2) % 16), 370, 5, 3, gold_hi)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-maus-kitchen-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 5 & 6. SKILL PATH AI (684x312) & SOLAR SYSTEM AR (498x312) — DOUBLE-BEZEL + ORBITAL DEPTH
# ---------------------------------------------------------------------------
def render_skill_path(mode: str) -> None:
    w, h = 684, 312
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 29)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    art = crisp_pixel_resize(Image.open(ART_FILES["skill"]).convert("RGB"), 264, 264, pixel_grid=2)
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    # Recessed Double-Bezel gilded diorama showcase
    rect(bpx, w, h, 389, 17, 280, 280, p["frame_out"])
    rect(bpx, w, h, 392, 20, 274, 274, p["brass"])
    rect(bpx, w, h, 395, 23, 268, 268, p["frame_in"])
    rect(bpx, w, h, 392, 20, 9, 9, p["brass_hi"])
    base.paste(art, (397, 25))

    draw_3x5(bpx, w, h, 36, 36, "QUEST · 3 STARS", p["gold"], p["text_sh"], scale=3)
    tx = 36
    for tag in ("TYPESCRIPT", "CAREER ENGINE"):
        tw = measure_3x5(tag, scale=2) + 18
        rect(bpx, w, h, tx, 206, tw, 28, p["tag_bd"])
        rect(bpx, w, h, tx + 2, 208, tw - 4, 24, p["tag_bg"])
        draw_3x5(bpx, w, h, tx + 9, 215, tag, p["text"], scale=2)
        tx += tw + 10
    draw_sprite(bpx, w, h, 194, 258, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]}, cell=2)

    draw = ImageDraw.Draw(base)
    draw.text((36, 68), "Skill Path AI", fill=p["text"], font=font_title)
    draw.text((36, 114), "Turns an existing developer profile into", fill=p["text_sub"], font=font_body)
    draw.text((36, 137), "a structured skill roadmap, portfolio guide,", fill=p["text_sub"], font=font_body)
    draw.text((36, 160), "and clear career direction.", fill=p["text_sub"], font=font_body)
    draw.text((36, 256), "Inspect repository", fill=p["ember"], font=font_link)
    draw_double_bezel_border(base, p, u=3, mid_clasp=False)

    frames: list[Image.Image] = []
    n_frames = 20
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        add_radial_glow(fr, 594, 94, int(54 + pulse * 10), p["lantern_glow"], int(74 + pulse * 26), pixel_step=3)
        for sx, sy, ph in ((562, 74, 0), (622, 86, 4), (576, 124, 8), (434, 62, 12), (496, 54, 16)):
            if (f // 2 + ph) % 5 == 0:
                draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["gold"], u=2)
        for mi in range(5):
            prog = (f + mi * 4) % n_frames
            mx = 420 + mi * 44 + int(math.sin((f + mi) * 0.7) * 5)
            my = 256 - prog * 7
            if 36 < my < 280:
                rect(px, w, h, mx, my, 3, 3, p["gold_hi"])
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-skill-path-{mode}.png", durations=125, colors=192)


def render_solar_ar(mode: str) -> None:
    """Solar System AR with true Front/Back 3D Orbital Depth Ring occlusion & depth scaling."""
    w, h = 498, 312
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 23)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 13)

    art = crisp_pixel_resize(Image.open(ART_FILES["solar"]).convert("RGB"), 226, 226, pixel_grid=2)
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    rect(bpx, w, h, 247, 37, 242, 242, p["frame_out"])
    rect(bpx, w, h, 250, 40, 236, 236, p["brass"])
    rect(bpx, w, h, 253, 43, 230, 230, p["frame_in"])
    rect(bpx, w, h, 250, 40, 9, 9, p["brass_hi"])
    base.paste(art, (255, 45))

    draw_3x5(bpx, w, h, 30, 36, "WEBAR · AR.JS", p["gold"], p["text_sh"], scale=3)
    tw = measure_3x5("TYPESCRIPT", scale=2) + 18
    rect(bpx, w, h, 30, 206, tw, 28, p["tag_bd"])
    rect(bpx, w, h, 32, 208, tw - 4, 24, p["tag_bg"])
    draw_3x5(bpx, w, h, 39, 215, "TYPESCRIPT", p["text"], scale=2)
    draw_sprite(bpx, w, h, 188, 258, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]}, cell=2)

    draw = ImageDraw.Draw(base)
    draw.text((30, 70), "Solar System AR", fill=p["text"], font=font_title)
    draw.text((30, 114), "Browser learning tool", fill=p["text_sub"], font=font_body)
    draw.text((30, 137), "uniting product UI with", fill=p["text_sub"], font=font_body)
    draw.text((30, 160), "3D augmented reality.", fill=p["text_sub"], font=font_body)
    draw.text((30, 256), "Inspect repository", fill=p["ember"], font=font_link)
    draw_double_bezel_border(base, p, u=3, mid_clasp=False)

    frames: list[Image.Image] = []
    n_frames = 20
    cx, cy = 368, 158
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        add_radial_glow(fr, cx, cy, int(46 + pulse * 8), p["ember"], int(48 + pulse * 18), pixel_step=3)

        # True Front/Back 3D Orbital Depth Ring: front arc renders larger & luminous, back arc dims behind sphere
        ang1 = (f / n_frames) * math.tau
        mx1 = int(cx + math.cos(ang1) * 90)
        my1 = int(cy + math.sin(ang1) * 38 - math.cos(ang1) * 18)
        in_front = math.sin(ang1) >= -0.15
        dist_center = math.hypot(mx1 - cx, my1 - cy)
        if 258 < mx1 < 476 and 48 < my1 < 268 and (in_front or dist_center > 46):
            r_sz = 10 if in_front else 6
            col_outer = p["glow_rune"] if in_front else p["steel_2"]
            col_core = p["star"] if in_front else p["glow_rune"]
            rect(px, w, h, mx1 - r_sz // 2, my1 - r_sz // 2, r_sz, r_sz, col_outer)
            rect(px, w, h, mx1 - 2, my1 - 2, 4, 4, col_core)

        ang2 = -(f / n_frames) * math.tau + 1.5
        mx2 = int(cx + math.cos(ang2) * 66)
        my2 = int(cy + math.sin(ang2) * 74)
        in_front2 = math.sin(ang2) >= 0.0
        if 258 < mx2 < 476 and 48 < my2 < 268 and (in_front2 or math.hypot(mx2 - cx, my2 - cy) > 46):
            rect(px, w, h, mx2 - 3, my2 - 3, 6, 6, p["gold_hi"] if in_front2 else p["brass"])

        for sx, sy, ph in ((272, 66, 0), (460, 72, 4), (276, 246, 8), (456, 242, 12)):
            if (f // 2 + ph) % 4 == 0:
                draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["glow_rune"], u=2)
        if 6 <= f <= 12:
            k = f - 6
            sx, sy = 272 + k * 24, 62 + k * 8
            if sx < 474:
                rect(px, w, h, sx, sy, 3, 3, p["gold_hi"])
                rect(px, w, h, sx - 4, sy - 1, 3, 2, p["glow_rune"])
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-solar-ar-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 7-9. ROW 3 ANIMATED 3D ISOMETRIC PLINTH QUEST CARDS (381x246)
# ---------------------------------------------------------------------------
def draw_iso_plinth(px, w: int, h: int, cx: int, cy: int, p: dict[str, tuple[int, int, int]]) -> None:
    """Draw a crisp 3D isometric stone-and-brass miniature floating pedestal in low-res pixel space."""
    # Top diamond (16 wide x 8 tall)
    for dy in range(-4, 5):
        span = 8 - abs(dy) * 2
        if span > 0:
            rect(px, w, h, cx - span, cy + dy, span * 2, 1, p["steel_2"] if dy < 0 else p["steel_1"])
    # Left lit bevel + right shaded bevel
    for i in range(8):
        rect(px, w, h, cx - 8 + i, cy + 1 + i // 2, 1, 4, p["steel_1"])
        rect(px, w, h, cx + i, cy + 4 - i // 2, 1, 4, p["steel_0"])
    # Brass trim corner glint
    put(px, w, h, cx, cy - 4, p["brass_hi"])
    put(px, w, h, cx - 8, cy, p["brass"])
    put(px, w, h, cx + 7, cy, p["brass_lo"])


def render_row3_cards(mode: str) -> None:
    w, h = 127, 82
    scale = 3
    p = palettes(mode)
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 20)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 13)
    font_link = load_font(("consolab.ttf", "consola.ttf"), 12)

    specs = [
        ("project-press-release", "Press Release", "Generator", ("Turns structured 5W+1H field notes", "into consistent press release drafts."), ["TYPESCRIPT"], "quill"),
        ("project-fresh-fish", "Fresh Fish", "E-Commerce", ("Online storefront and order workflow", "built with Laravel, Blade, and MySQL."), ["LARAVEL", "MYSQL", "BLADE"], "fish"),
        ("project-hmti", "HMTI", "Margonda", ("Public website for the Informatics", "Student Association, UBSI Margonda."), ["TYPESCRIPT"], "banner"),
    ]

    for slug, t1, t2, lines, tags, kind in specs:
        frames: list[Image.Image] = []
        for f in range(20):
            img = Image.new("RGB", (w, h), p["bg"])
            px = img.load()
            for yy in range(h):
                rc = blend(p["bg_hi"], p["bg_deep"], yy / max(1, h - 1))
                for xx in range(w):
                    px[xx, yy] = rc

            # Double-bezel recessed 3D miniature stage (x=86..120, y=7..41)
            dx0, dy0, dx1, dy1 = 86, 7, 120, 41
            rect(px, w, h, dx0 - 2, dy0 - 2, dx1 - dx0 + 4, dy1 - dy0 + 4, p["frame_out"])
            rect(px, w, h, dx0 - 1, dy0 - 1, dx1 - dx0 + 2, dy1 - dy0 + 2, p["brass"])
            rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, hex_rgb("#111522"))

            bob = -1 if (f % 10) < 5 else 0
            # Breathing contact shadow on floor of miniature stage
            rect(px, w, h, 96 + (1 if bob < 0 else 0), 37, 14 - (2 if bob < 0 else 0), 2, hex_rgb("#05070e"))
            # 3D isometric stone plinth levitating inside stage
            draw_iso_plinth(px, w, h, 103, 30 + bob, p)

            if kind == "quill":
                rect(px, w, h, 96, 14 + bob, 14, 14, p["page"])
                rect(px, w, h, 95, 13 + bob, 16, 2, p["brass"])
                rect(px, w, h, 95, 27 + bob, 16, 2, p["brass"])
                written = 1 + (f // 3) % 6
                for li in range(min(3, (written + 1) // 2)):
                    lw = min(9, max(2, (written - li * 2) * 4))
                    rect(px, w, h, 98, 17 + bob + li * 3, lw, 1, p["ember"] if li == 0 else p["text_mut"])
                qx, qy = 104 + (f % 4), 11 + bob + ((f // 7) % 3) * 2
                draw_sprite(px, w, h, qx, qy, ["...HH", "..Hgg", ".Hg..", "g0..."], {"H": p["gold_hi"], "g": p["gold"], "0": p["frame_out"]})
                if f % 4 < 2:
                    put(px, w, h, qx - 1, qy + 3, hex_rgb("#65e0cc"))
            elif kind == "fish":
                # Rippling isometric water top & floating wooden crate + pixel fish with continuous foam shimmer
                rect(px, w, h, 94, 24 + bob, 18, 6, hex_rgb("#1f5470"))
                sh = f % 10
                rect(px, w, h, 95 + (sh % 7), 26 + bob, 5, 1, hex_rgb("#52a8c2"))
                rect(px, w, h, 108 - (sh % 8), 28 + bob, 4, 1, hex_rgb("#52a8c2"))
                put(px, w, h, 94 + ((f * 2) % 17), 25 + bob, p["page"])
                rect(px, w, h, 96, 18 + bob, 15, 7, p["wood_2"])
                rect(px, w, h, 97, 19 + bob, 13, 5, p["wood_3"])
                draw_sprite(px, w, h, 97, 12 + bob, ["...00000....", ".00TTTTT00..", "0T2TTTTTT00T", ".00TTTTT00.."], {"0": p["frame_out"], "T": hex_rgb("#65e0cc"), "2": p["page"]})
                rect(px, w, h, 102, 20 + bob, 3, 3, p["gold"])
                put(px, w, h, 102 + (f % 3), 20 + bob, p["gold_hi"])
            else:
                rect(px, w, h, 94, 10 + bob, 19, 2, p["brass_hi"])
                wave = 1 if (f % 8) < 4 else 0
                for by in range(12, 26):
                    wx = wave if by > 18 else 0
                    rect(px, w, h, 98 + wx, by + bob, 11, 1, p["crimson"])
                    if 15 <= by <= 21:
                        rect(px, w, h, 101 + wx, by + bob, 5, 1, p["gold"])
                put(px, w, h, 103, 18 + bob, p["gold_hi"])
                for tx_t in (92, 113):
                    rect(px, w, h, tx_t, 21 + bob, 2, 7, p["wood_3"])
                    put(px, w, h, tx_t, 19 + bob - (f % 2), p["gold_hi"])
                    put(px, w, h, tx_t + 1, 20 + bob, p["ember"])

            tx = 9
            for tg in tags:
                tw = measure_3x5(tg) + 4
                rect(px, w, h, tx, 53, tw, 9, p["tag_bd"])
                rect(px, w, h, tx + 1, 54, tw - 2, 7, p["tag_bg"])
                draw_3x5(px, w, h, tx + 2, 55, tg, p["text"])
                tx += tw + 3
            draw_sprite(px, w, h, 56, 68, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

            hi = img.resize((w * scale, h * scale), Image.NEAREST)
            draw_double_bezel_border(hi, p, u=3, mid_clasp=False)
            draw = ImageDraw.Draw(hi)
            draw.text((26, 24), t1, fill=p["text"], font=font_title)
            draw.text((26, 48), t2, fill=p["text"], font=font_title)
            draw.text((26, 94), lines[0], fill=p["text_sub"], font=font_body)
            draw.text((26, 114), lines[1], fill=p["text_sub"], font=font_body)
            draw.text((26, 202), "Inspect repository", fill=p["ember"], font=font_link)
            frames.append(hi)

        save_quantized_apng(frames, OUT_DIR / f"{slug}-{mode}.png", durations=125, colors=128)


# ---------------------------------------------------------------------------
# 10. ANIMATED 3D ISOMETRIC VOXEL-PIXEL LANGUAGE MONUMENT & WORKING GRIMOIRE (1200x388)
# ---------------------------------------------------------------------------
def draw_iso_pillar(
    draw: ImageDraw.ImageDraw,
    cx: int,
    base_y: int,
    height: int,
    half_w: int,
    half_d: int,
    top_c: tuple[int, int, int],
    left_c: tuple[int, int, int],
    right_c: tuple[int, int, int],
    outline: tuple[int, int, int],
    cap_hi: tuple[int, int, int],
) -> None:
    """Draw a crisp 3D isometric hexagonal/cubic voxel-pixel crystal pillar with beveled brass cap."""
    ty = base_y - height
    # Ground contact shadow
    shadow = [(cx, base_y + half_d + 4), (cx + half_w + 5, base_y + 2), (cx, base_y - half_d + 2), (cx - half_w - 5, base_y + 2)]
    draw.polygon(shadow, fill=outline)
    # Left illuminated vertical face
    left_poly = [(cx - half_w, ty), (cx, ty + half_d), (cx, base_y + half_d), (cx - half_w, base_y)]
    # Right shaded vertical face
    right_poly = [(cx, ty + half_d), (cx + half_w, ty), (cx + half_w, base_y), (cx, base_y + half_d)]
    # Top isometric diamond face
    top_poly = [(cx, ty - half_d), (cx + half_w, ty), (cx, ty + half_d), (cx - half_w, ty)]

    draw.polygon(left_poly, fill=left_c, outline=outline)
    draw.polygon(right_poly, fill=right_c, outline=outline)
    draw.polygon(top_poly, fill=top_c, outline=outline)

    # Machined top specular inner diamond rim
    inner_top = [(cx, ty - half_d + 4), (cx + half_w - 5, ty), (cx, ty + half_d - 4), (cx - half_w + 5, ty)]
    draw.polygon(inner_top, fill=cap_hi)
    # Crisp vertical center ridge highlight
    draw.line([(cx, ty + half_d), (cx, base_y + half_d)], fill=cap_hi, width=2)


def render_stack_monument(mode: str) -> None:
    """Open Illuminated Grimoire housing animated 3D Isometric Voxel Language Pillars + Working Stack."""
    w, h = 1200, 388
    p = palettes(mode)
    font_h = load_font(("georgiab.ttf", "georgia.ttf"), 21)
    font_item = load_font(("georgiab.ttf", "georgia.ttf"), 18)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12.5)
    font_mono_b = load_font(("consolab.ttf", "consola.ttf"), 13)
    font_foot = load_font(("consola.ttf", "cour.ttf"), 11)

    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    # Twin open grimoire pages shading softly into center spine
    for x in range(15, 596):
        t = (x - 15) / 581.0
        col = blend(p["bg_hi"], p["bg_deep"], (t ** 2.4) * 0.85)
        for y in range(15, h - 15):
            bpx[x, y] = col
    for x in range(604, w - 15):
        t = (x - 604) / 581.0
        col = blend(p["bg_deep"], p["bg_hi"], min(1.0, (t ** 0.45) * 0.92))
        for y in range(15, h - 15):
            bpx[x, y] = col

    # Subtle astral grid dots across both pages
    dot_c = blend(p["bg"], p["frame_hi"], 0.25)
    for y in range(28, h - 24, 28):
        for x in range(28, w - 24, 28):
            if abs(x - 600) > 14:
                rect(bpx, w, h, x, y, 2, 2, dot_c)

    # Carved book spine + hanging crimson-gold forked bookmark ribbon
    rect(bpx, w, h, 594, 15, 12, h - 30, p["frame_in"])
    rect(bpx, w, h, 597, 15, 6, h - 30, p["wood_2"])
    rect(bpx, w, h, 599, 15, 2, h - 30, p["brass_lo"])
    rect(bpx, w, h, 593, 15, 14, 46, p["crimson_dk"])
    rect(bpx, w, h, 595, 15, 10, 42, p["crimson"])
    rect(bpx, w, h, 599, 15, 2, 38, p["brass_hi"])
    rect(bpx, w, h, 593, 61, 4, 7, p["crimson"])
    rect(bpx, w, h, 603, 61, 4, 7, p["crimson"])

    # Left Recessed 3D Isometric Obsidian Monument Stage (x=38..572, y=74..332)
    sx0, sy0, sw, sh = 38, 74, 534, 256
    stage_bg = hex_rgb("#101420")
    rect(bpx, w, h, sx0 - 3, sy0 - 3, sw + 6, sh + 6, p["frame_out"])
    rect(bpx, w, h, sx0, sy0, sw, sh, p["brass"] if mode == "dark" else p["frame_mid"])
    rect(bpx, w, h, sx0 + 3, sy0 + 3, sw - 6, sh - 6, stage_bg)

    draw_b = ImageDraw.Draw(base)
    # Isometric perspective floor deck inside left monument stage
    deck_poly = [(sx0 + 18, 280), (sx0 + sw - 18, 280), (sx0 + sw - 46, 308), (sx0 + 46, 308)]
    draw_b.polygon(deck_poly, fill=hex_rgb("#182034"), outline=hex_rgb("#354161"))
    for gx in range(sx0 + 68, sx0 + sw - 40, 68):
        draw_b.line([(gx, 280), (gx - 12, 308)], fill=hex_rgb("#26314c"), width=1)
    draw_b.line([(sx0 + 32, 294), (sx0 + sw - 32, 294)], fill=hex_rgb("#26314c"), width=1)

    langs = [
        ("TS", 9, hex_rgb("#f7a960"), hex_rgb("#e57a52"), hex_rgb("#a84a2a"), hex_rgb("#fff0b5")),
        ("JS", 4, hex_rgb("#fce08b"), hex_rgb("#f0b954"), hex_rgb("#9e6e1e"), hex_rgb("#fff6cc")),
        ("PY", 2, hex_rgb("#88efe0"), hex_rgb("#53b8a8"), hex_rgb("#286e66"), hex_rgb("#d6fff8")),
        ("CSS", 2, hex_rgb("#9ab0d9"), hex_rgb("#68789c"), hex_rgb("#3b4763"), hex_rgb("#d8e4fa")),
        ("PHP", 1, hex_rgb("#e57a68"), hex_rgb("#c9533e"), hex_rgb("#7a2c20"), hex_rgb("#ffd1c7")),
        ("BLD", 1, hex_rgb("#f2c86b"), hex_rgb("#dba446"), hex_rgb("#875c1d"), hex_rgb("#fff0b5")),
        ("HTML", 1, hex_rgb("#c99463"), hex_rgb("#9c643c"), hex_rgb("#5c3622"), hex_rgb("#f0cca8")),
    ]

    pillar_coords: list[tuple[int, int, str, int]] = []
    for idx, (code, count, top_c, left_c, right_c, cap_hi) in enumerate(langs):
        px_c = sx0 + 54 + idx * 71
        bh = 22 + int((count / 9.0) * 144)
        base_y = 288
        draw_iso_pillar(draw_b, px_c, base_y, bh, half_w=20, half_d=9, top_c=top_c, left_c=left_c, right_c=right_c, outline=hex_rgb("#07090f"), cap_hi=cap_hi)
        draw_b.text((px_c, 310), code, fill=hex_rgb("#c4bba7"), font=font_mono_b, anchor="mt")
        pillar_coords.append((px_c, base_y - bh, code, count))

    # Page titles & footer source
    draw_b.text((40, 38), "Language distribution", fill=p["text"], font=font_h)
    draw_b.text((570, 44), "20 original repos (22 public)", fill=p["text_mut"], font=font_mono, anchor="rt")
    draw_b.text((40, 346), "Source: github.com/Sutannn13 public original repositories · Verified Dec 2026", fill=p["text_mut"], font=font_foot)

    draw_b.text((634, 38), "Working grimoire", fill=p["text"], font=font_h)
    draw_b.text((1158, 44), "Daily tools", fill=p["ember"], font=font_mono, anchor="rt")

    # Right page: CV-synced Working Stack with 3D isometric gilded diamond rune markers (NO cheap 01/02/03/04!)
    stacks = [
        ("Backend systems", "Laravel 12 · PHP · REST API · PostgreSQL · MySQL", p["ember"]),
        ("Product interface", "TypeScript · React · Next.js · Tailwind CSS", p["gold"]),
        ("Workflow & ops", "Git · GitHub Actions · Laravel Reverb · Postman", p["glow_rune"]),
        ("Extending next", "Supabase · Realtime systems · Automated testing", p["steel_2"]),
    ]
    for idx, (title, items, gem_c) in enumerate(stacks):
        ry = 98 + idx * 66
        # 3D isometric faceted gem marker
        mx, my = 648, ry + 10
        draw_b.polygon([(mx, my - 11), (mx + 11, my), (mx, my + 11), (mx - 11, my)], fill=p["frame_out"])
        draw_b.polygon([(mx, my - 8), (mx + 8, my), (mx, my + 8), (mx - 8, my)], fill=p["brass"])
        draw_b.polygon([(mx, my - 5), (mx + 5, my), (mx, my + 5), (mx - 5, my)], fill=gem_c)
        draw_b.text((674, ry - 4), title, fill=p["text"], font=font_item)
        draw_b.text((674, ry + 20), items, fill=p["text_sub"], font=font_mono)
        if idx < len(stacks) - 1:
            rect(bpx, w, h, 634, ry + 48, 524, 1, p["divider"])

    draw_double_bezel_border(base, p, u=3, mid_clasp=True)

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi = hex_rgb("#fff2c2")
    gold_mid = hex_rgb("#f0b954")
    rune = hex_rgb("#65e0cc")

    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)

        # Warm glowing beacons pulsing atop the 2 flagship 3D isometric pillars (TS 9 & JS 4)
        ts_x, ts_y, _, _ = pillar_coords[0]
        js_x, js_y, _, _ = pillar_coords[1]
        py_x, py_y, _, _ = pillar_coords[2]
        add_radial_glow(fr, ts_x, ts_y - 4, int(36 + pulse * 7), hex_rgb("#ffcb6b"), int(64 + pulse * 20), pixel_step=3)
        add_radial_glow(fr, js_x, js_y - 4, int(28 + pulse * 5), hex_rgb("#ffcb6b"), int(46 + pulse * 16), pixel_step=3)

        # Rising golden & cyan mana motes floating up from the 3D pillars
        for mi, (mx0, my0, col) in enumerate(((ts_x, ts_y, gold_hi), (js_x, js_y, gold_mid), (py_x, py_y, rune))):
            prog = (f + mi * 7) % n_frames
            my = my0 - 8 - prog * 3
            mx = mx0 + int(math.sin((f + mi * 4) * 0.65) * 6)
            if 82 < my < 280:
                rect(px, w, h, mx, my, 3, 3, col)

        # Subtle twinkle beside TS & JS pillar peaks
        if f % 6 < 2:
            draw_pixel_sparkle(px, w, h, ts_x + 22, ts_y - 8, 1, gold_hi, gold_mid, u=2)
        if (f + 3) % 6 < 2:
            draw_pixel_sparkle(px, w, h, js_x + 20, js_y - 6, 1, gold_hi, rune, u=2)

        # Draw razor-sharp count numerals AFTER glow so radial pulse never dithers typography!
        draw_f = ImageDraw.Draw(fr)
        for px_c, top_y, _, count in pillar_coords:
            draw_f.text((px_c, top_y - 28), str(count), fill=hex_rgb("#f5eedc"), font=font_mono_b, anchor="mt")

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"stack-monument-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 11. FULL-BLEED ILLUSTRATED CASTLE BALCONY & STARGAZING CAT FOOTER (1200x366)
# ---------------------------------------------------------------------------
def build_footer_base(mode: str) -> Image.Image:
    w, h = 1200, 366
    p = palettes(mode)
    src = Image.open(ART_FILES[f"footer_{mode}"]).convert("RGB")
    full = crisp_pixel_resize(src, w, 670, pixel_grid=2)

    base = Image.new("RGB", (w, h))
    top_sky = full.crop((0, 0, w, 138))
    bot_scene = full.crop((0, 670 - 260, w, 670))
    base.paste(top_sky, (0, 0))
    base.paste(bot_scene, (0, h - 260))

    tpx = top_sky.load()
    bpx = base.load()
    for y in range(106, 138):
        a = (y - 106) / 32.0
        for x in range(w):
            bpx[x, y] = blend(tpx[x, y], bpx[x, y], a)

    scrim = hex_rgb("#0d1221") if mode == "dark" else hex_rgb("#f7f1e3")
    for y in range(16, 166):
        wy = max(0.0, 1.0 - abs((y - 90) / 76.0)) ** 0.7
        for x in range(130, 1070):
            wx = max(0.0, 1.0 - abs((x - 600) / 470.0)) ** 0.6
            a = wx * wy * (0.44 if mode == "dark" else 0.60)
            if a > 0.01:
                bpx[x, y] = blend(bpx[x, y], scrim, a)

    font_motto = load_font(("georgiab.ttf", "georgia.ttf"), 30)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15.5)
    font_meta = load_font(("consola.ttf", "cour.ttf"), 12)
    draw = ImageDraw.Draw(base)
    if mode == "dark":
        draw.text((602, 36), "Observe the problem · Design the flow · Ship the system", fill=p["text_sh"], font=font_motto, anchor="mt")
    draw.text((600, 34), "Observe the problem · Design the flow · Ship the system", fill=p["text"], font=font_motto, anchor="mt")
    draw.text((600, 84), "Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.", fill=p["text_sub"], font=font_sub, anchor="mt")
    draw.text((600, 116), "Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com", fill=p["text_mut"], font=font_meta, anchor="mt")

    draw_double_bezel_border(base, p, u=3, mid_clasp=True)
    return base


def render_footer(mode: str) -> None:
    p = palettes(mode)
    base = build_footer_base(mode)
    w, h = base.size
    frames: list[Image.Image] = []
    n_frames = 20

    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)

        add_radial_glow(fr, 320, 228, int(76 + pulse * 12), p["lantern_glow"], int(78 + pulse * 26) if mode == "dark" else int(44 + pulse * 18), pixel_step=3)
        for ei in range(5):
            prog = (f + ei * 4) % n_frames
            ey = 220 - prog * 3
            ex = 304 + ei * 8 + int(math.sin((f + ei * 3) * 0.7) * 5)
            if ey > 142:
                rect(px, w, h, ex, ey, 3, 3, p["gold_hi"] if ei % 2 == 0 else p["ember"])

        if f % 4 < 3:
            rect(px, w, h, 766, 248, 3, 3, p["gold_hi"])
            rect(px, w, h, 774, 256, 3, 3, p["gold"])

        for fx0, fy0, ph in ((190, 204, 0), (412, 192, 3), (586, 270, 6), (674, 280, 10), (924, 206, 14), (1092, 190, 17)):
            ang = ((f + ph) / n_frames) * math.tau
            fx = int(fx0 + math.sin(ang) * 11)
            fy = int(fy0 + math.cos(ang * 2) * 5)
            if (f + ph) % 5 != 0:
                rect(px, w, h, fx, fy, 3, 3, p["gold_hi"] if mode == "dark" else p["brass"])

        if mode == "dark":
            for sx, sy, ph in ((82, 46, 0), (146, 86, 3), (1026, 48, 6), (1142, 74, 9), (980, 96, 12)):
                if (f // 2 + ph) % 5 == 0:
                    draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["star"], u=2)
            if 6 <= f <= 13:
                k = f - 6
                sx, sy = 880 + k * 24, 34 + k * 6
                if sx < 1060:
                    rect(px, w, h, sx, sy, 3, 3, p["gold_hi"])
                    rect(px, w, h, sx - 4, sy - 1, 3, 2, p["star"])
        else:
            for sx, sy, ph in ((96, 44, 0), (1096, 52, 6)):
                if (f + ph) % 6 < 3:
                    draw_pixel_sparkle(px, w, h, sx, sy, 1, p["star"], p["gold_hi"], u=2)

        if 8 <= f <= 15:
            k = f - 8
            draw_pixel_sparkle(px, w, h, 1016, 186 - k * 2, 1 if k in (2, 3, 4) else 0, p["gold_hi"], p["gold"], u=2)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"footer-{mode}.png", durations=125, colors=192)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    targets = set(sys.argv[1:]) or {"hero", "dialog", "arch", "maus", "skill", "solar", "row3", "stack", "footer"}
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
        if "stack" in targets:
            render_stack_monument(mode)
        if "footer" in targets:
            render_footer(mode)


if __name__ == "__main__":
    main()
