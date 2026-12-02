#!/usr/bin/env python3
"""Composite & animate 20 museum-grade illustrated 16/32-bit JRPG pixel-art APNGs into assets/rpg-v3/.

Combines hand-crafted 16/32-bit JRPG pixel-art illustrations (Hero Observatory Dark/Light,
Scholar+Cat Dialogue Portraits Dark/Light, Cozy Tavern-Kitchen, Runic Skill Spire, Celestial
Brass Orrery, and Panoramic Castle Balcony Horizons Dark/Light) with crisp localized 2D pixel
animations (flickering lantern/hearth/brazier glows, drifting fireflies, shooting stars, curling
steam wisps, glowing grimoire runes, twinkling stars, orbiting moons, and 3-slide RPG typewriter
dialogue) and shared adaptive palette quantization so static pixels are 100% flicker-free and
file sizes stay fast for GitHub README loading.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "rpg-v3"
ART_DIR = Path(r"C:\Users\Sutan Arlie Johan\.gemini\antigravity-cli\brain\d744064e-6002-46d4-aed5-188cc03b89d1")

ART_FILES = {
    "hero_dark": ART_DIR / "hero_dark_1796181849128.jpg",
    "hero_light": ART_DIR / "hero_light_1796181875065.jpg",
    "portrait_dark": ART_DIR / "portrait_dark_1796181847622.jpg",
    "portrait_light": ART_DIR / "portrait_light_1796181868747.jpg",
    "maus": ART_DIR / "maus_kitchen_1796181854131.jpg",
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


def load_font(names: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for d in (Path("C:/Windows/Fonts"), Path("/usr/share/fonts")):
        for n in names:
            fp = d / n
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=size)
    return ImageFont.load_default()


def palettes(mode: str) -> dict[str, tuple[int, int, int]]:
    if mode == "dark":
        return {
            "canvas": hex_rgb("#0d1117"),
            "bg": hex_rgb("#141824"),
            "bg_hi": hex_rgb("#1c2235"),
            "bg_deep": hex_rgb("#0e111a"),
            "bg_panel": hex_rgb("#181d2c"),
            "frame_out": hex_rgb("#07090f"),
            "frame_hi": hex_rgb("#556282"),
            "frame_mid": hex_rgb("#353e56"),
            "frame_lo": hex_rgb("#22293b"),
            "frame_in": hex_rgb("#0a0d14"),
            "inner_hi": hex_rgb("#293248"),
            "inner_lo": hex_rgb("#0e121c"),
            "brass_hi": hex_rgb("#fff0b5"),
            "brass": hex_rgb("#dba446"),
            "brass_lo": hex_rgb("#875c1d"),
            "text": hex_rgb("#f5eedc"),
            "text_sub": hex_rgb("#c4bba7"),
            "text_mut": hex_rgb("#9a9384"),
            "text_sh": hex_rgb("#070910"),
            "gold": hex_rgb("#f0b954"),
            "gold_hi": hex_rgb("#fff4c7"),
            "ember": hex_rgb("#e57a52"),
            "crimson": hex_rgb("#c9533e"),
            "emerald": hex_rgb("#68c992"),
            "emerald_bg": hex_rgb("#162c24"),
            "tag_bg": hex_rgb("#171d2e"),
            "tag_bd": hex_rgb("#485575"),
            "glow_rune": hex_rgb("#6be3d1"),
            "lantern_glow": hex_rgb("#f7b748"),
            "wood_0": hex_rgb("#211310"),
            "wood_1": hex_rgb("#3a2218"),
            "wood_2": hex_rgb("#5c3622"),
            "wood_3": hex_rgb("#855233"),
            "page": hex_rgb("#f2e8ce"),
            "steel_0": hex_rgb("#1f2638"),
            "steel_1": hex_rgb("#3b4763"),
            "steel_2": hex_rgb("#68789c"),
            "water_0": hex_rgb("#163042"),
            "water_1": hex_rgb("#24526e"),
            "water_2": hex_rgb("#4c96b0"),
            "star": hex_rgb("#fff8e6"),
        }
    return {
        "canvas": hex_rgb("#ffffff"),
        "bg": hex_rgb("#f6efe0"),
        "bg_hi": hex_rgb("#fcf7ec"),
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
        "text_sh": hex_rgb("#e5d9c1"),
        "gold": hex_rgb("#8c5611"),
        "gold_hi": hex_rgb("#d4922a"),
        "ember": hex_rgb("#ad3f18"),
        "crimson": hex_rgb("#b53f2a"),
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
        "water_0": hex_rgb("#3b738f"),
        "water_1": hex_rgb("#5c9cb8"),
        "water_2": hex_rgb("#9cd2e3"),
        "star": hex_rgb("#ffffff"),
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


def draw_jrpg_border(img: Image.Image, p: dict[str, tuple[int, int, int]], u: int = 3, mid_clasp: bool = True) -> None:
    """Stamp crisp gilded brass & stone RPG pixel border around any high-res illustrated frame."""
    w, h = img.size
    px = img.load()
    # Chamfer outer corners with canvas color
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
    # Bevel ring
    rect(px, w, h, 3 * u, u, w - 6 * u, u, p["frame_hi"])
    rect(px, w, h, u, 3 * u, u, h - 6 * u, p["frame_hi"])
    rect(px, w, h, 3 * u, h - 2 * u, w - 6 * u, u, p["frame_lo"])
    rect(px, w, h, w - 2 * u, 3 * u, u, h - 6 * u, p["frame_lo"])
    # Inner shadow groove
    rect(px, w, h, 4 * u, 2 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 4 * u, h - 3 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 2 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    rect(px, w, h, w - 3 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    # 4 ornate gilded brass corner filigree brackets
    for cx, cy, dx, dy in ((2 * u, 2 * u, u, u), (w - 3 * u, 2 * u, -u, u), (2 * u, h - 3 * u, u, -u), (w - 3 * u, h - 3 * u, -u, -u)):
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


def add_radial_glow(img: Image.Image, cx: int, cy: int, radius: int, color: tuple[int, int, int], alpha_peak: int, pixel_step: int = 3) -> None:
    """Pixel-stepped radial warm light pulse (pure crisp pixel-art aesthetic, zero blurry smear)."""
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
            # Subtle 2x2 pixel-art Bayer dither modulation
            b = bayer[(yy // pixel_step) & 1][(xx // pixel_step) & 1]
            if a * 3.0 < b * 0.65:
                continue
            c0 = px[xx, yy]
            # Screen-like warm brighten
            nc = (
                min(255, int(c0[0] + (color[0] - c0[0] * 0.35) * a)),
                min(255, int(c0[1] + (color[1] - c0[1] * 0.35) * a)),
                min(255, int(c0[2] + (color[2] - c0[2] * 0.35) * a)),
            )
            rect(px, w, h, xx, yy, pixel_step, pixel_step, nc)


def draw_pixel_sparkle(px, w: int, h: int, cx: int, cy: int, size: int, hi: tuple[int, int, int], mid: tuple[int, int, int], u: int = 3) -> None:
    rect(px, w, h, cx, cy, u, u, hi)
    if size >= 1:
        for dx, dy in ((-u, 0), (u, 0), (0, -u), (0, u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, mid)
    if size >= 2:
        for dx, dy in ((-2 * u, 0), (2 * u, 0), (0, -2 * u), (0, 2 * u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, mid)
        for dx, dy in ((-u, 0), (u, 0), (0, -u), (0, u)):
            rect(px, w, h, cx + dx, cy + dy, u, u, hi)


def save_quantized_apng(frames_rgb: list[Image.Image], out_path: Path, durations: int | list[int], colors: int = 192) -> None:
    """Quantize all frames against a shared flicker-free palette so static pixels delta-compress to tiny APNGs."""
    # Build shared palette from first + middle + last frame so animation highlight colors are all represented
    sample_w = frames_rgb[0].width
    sample_h = frames_rgb[0].height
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


def crisp_pixel_resize(img: Image.Image, target_w: int, target_h: int, pixel_grid: int = 3) -> Image.Image:
    """Downsample cleanly onto crisp pixel grid then nearest-neighbor upscale so artwork locks to our pixel aesthetic."""
    gw, gh = max(1, target_w // pixel_grid), max(1, target_h // pixel_grid)
    small = img.resize((gw, gh), Image.Resampling.LANCZOS)
    return small.resize((target_w, target_h), Image.Resampling.NEAREST)


# ---------------------------------------------------------------------------
# 1. FULL-BLEED ILLUSTRATED HERO OBSERVATORY + LIVE ANIMATIONS (1200x444)
# ---------------------------------------------------------------------------
def build_hero_base(mode: str) -> Image.Image:
    w, h = 1200, 444
    p = palettes(mode)
    src = Image.open(ART_FILES[f"hero_{mode}"]).convert("RGB")
    # Scale to 960x536 and crop y=10..454 (keeps 100% of hanging lantern, gothic window, scholar, glowing book, mug, calico cat & oak desk!)
    scaled = crisp_pixel_resize(src, 960, 536, pixel_grid=2)
    cropped = scaled.crop((0, 12, 960, 12 + h))

    base = Image.new("RGB", (w, h), p["bg_deep"] if mode == "dark" else p["bg"])
    base.paste(cropped, (w - 960, 0))

    # Feathered horizontal scrim over left 46% so identity text has >= 12:1 contrast with zero hard seam
    scrim_col = hex_rgb("#0d111c") if mode == "dark" else hex_rgb("#f5eedc")
    bpx = base.load()
    for x in range(0, 610):
        if x < 245:
            alpha = 0.96
        elif x < 500:
            alpha = 0.92 - 0.14 * ((x - 245) / 255.0)
        else:
            alpha = max(0.0, 0.78 * (1.0 - (x - 500) / 110.0))
        if alpha > 0.01:
            for y in range(h):
                bpx[x, y] = blend(bpx[x, y], scrim_col, alpha)

    # Crisp pixel typography & stack pills on left alcove (baked cleanly onto base)
    draw_3x5(bpx, w, h, 42, 46, "DEPOK · GUILD OBSERVATORY", p["gold"], p["text_sh"], scale=3)
    rect(bpx, w, h, 42, 70, 444, 3, p["brass_lo"])
    rect(bpx, w, h, 42, 70, 130, 3, p["brass"])
    rect(bpx, w, h, 172, 70, 6, 3, p["brass_hi"])

    draw_5x7(bpx, w, h, 42, 96, "Sutan Arlie", p["text"], p["text_sh"], scale=7, bevel=p["gold_hi"] if mode == "dark" else None)
    jw = draw_5x7(bpx, w, h, 42, 166, "Johan", p["text"], p["text_sh"], scale=7, bevel=p["gold_hi"] if mode == "dark" else None)
    ox = 42 + jw + 24
    rect(bpx, w, h, ox, 190, 128, 3, p["brass_lo"])
    rect(bpx, w, h, ox + 3, 187, 9, 9, p["brass"])
    rect(bpx, w, h, ox + 6, 190, 3, 3, p["gold_hi"])

    draw_5x7(bpx, w, h, 42, 246, "Web Developer Intern", p["text_sub"], p["text_sh"], scale=4)
    draw_5x7(bpx, w, h, 42, 286, "PT Kamiko Cipta Solusi", p["gold"], p["text_sh"], scale=4)

    tx = 42
    for tag in ("LARAVEL", "TS", "PGSQL", "NEXT.JS"):
        tw = measure_3x5(tag, scale=3) + 22
        rect(bpx, w, h, tx, 344, tw, 33, p["tag_bd"])
        rect(bpx, w, h, tx + 3, 347, tw - 6, 27, p["tag_bg"])
        rect(bpx, w, h, tx + 3, 347, tw - 6, 3, p["inner_hi"])
        draw_3x5(bpx, w, h, tx + 11, 353, tag, p["text"], scale=3)
        tx += tw + 12

    draw_jrpg_border(base, p, u=3, mid_clasp=True)
    return base


def render_hero(mode: str) -> None:
    p = palettes(mode)
    base = build_hero_base(mode)
    w, h = base.size
    frames: list[Image.Image] = []
    n_frames = 20

    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)

        # 1. Hanging brass lantern warm flicker (around x=958, y=72)
        add_radial_glow(fr, 958, 72, int(74 + pulse * 10), p["lantern_glow"], int(78 + pulse * 24) if mode == "dark" else int(42 + pulse * 16), pixel_step=3)
        if f % 4 in (0, 1):
            rect(px, w, h, 954, 66, 6, 9, p["gold_hi"])

        # 2. Glowing open spellbook magic pulse & rising cyan runes (around x=980, y=354)
        add_radial_glow(fr, 982, 354, int(46 + pulse * 8), p["glow_rune"], int(68 + pulse * 22) if mode == "dark" else int(36 + pulse * 14), pixel_step=3)
        for ri in range(4):
            prog = (f + ri * 5) % n_frames
            ry = 352 - prog * 3
            rx = 958 + ri * 16 + int(math.sin((f + ri * 3) * 0.7) * 5)
            col = p["glow_rune"] if ri % 2 == 0 else p["gold_hi"]
            rect(px, w, h, rx, ry, 3, 3, col)

        # 3. Glowing emerald potion bottles on bookshelf (x=762..890, y=185..265)
        for bx, by, ph in ((756, 250, 0), (846, 198, 4), (866, 200, 9), (890, 198, 14)):
            by_off = ((f + ph) % 10) * 2
            if (f + ph) % 4 < 3:
                rect(px, w, h, bx, by - by_off, 3, 3, p["emerald"])
                if (f + ph) % 8 == 0:
                    draw_pixel_sparkle(px, w, h, bx, by - 4, 1, p["gold_hi"], p["emerald"], u=2)

        # 4. Arched gothic window stars & shooting star (dark) or sunlit dust motes (light) (x=1040..1156, y=80..270)
        if mode == "dark":
            for sx, sy, ph in ((1058, 108, 0), (1126, 142, 3), (1076, 192, 6), (1140, 178, 9), (1062, 240, 12)):
                tw = (f // 2 + ph) % 5
                if tw == 0:
                    draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["star"], u=2)
                elif tw in (1, 2):
                    rect(px, w, h, sx, sy, 3, 3, p["star"])
            if 5 <= f <= 11:
                k = f - 5
                sx, sy = 1044 + k * 14, 118 + k * 6
                if sx < 1152:
                    rect(px, w, h, sx, sy, 3, 3, p["gold_hi"])
                    rect(px, w, h, sx - 3, sy - 1, 3, 3, p["star"])
                    rect(px, w, h, sx - 6, sy - 3, 3, 2, p["glow_rune"])
        else:
            for mx, my, ph in ((1020, 150, 0), (1065, 205, 5), (995, 260, 10), (1090, 275, 15)):
                ang = ((f + ph) / n_frames) * math.tau
                rect(px, w, h, int(mx + math.cos(ang) * 8), int(my + math.sin(ang) * 5), 3, 3, p["gold_hi"])

        # 5. Steaming ceramic tea mug beside cute calico cat (x=1052, y=354)
        for si in range(3):
            prog = (f + si * 7) % n_frames
            sy = 356 - prog * 2
            sx = 1048 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
            if sy > 316:
                rect(px, w, h, sx, sy, 3, 3, p["page"] if mode == "dark" else p["text_mut"])

        # 6. Cute calico pixel cat happy purr-sparkle (around x=1118, y=322)
        if 8 <= f <= 15:
            k = f - 8
            draw_pixel_sparkle(px, w, h, 1118, 322 - k * 3, 1 if k in (2, 3, 4, 5) else 0, p["gold_hi"], p["gold"], u=2)

        # 7. Drifting warm golden lantern fireflies around the study room
        for fx0, fy0, ph in ((920, 96, 0), (992, 112, 4), (915, 165, 8), (1015, 232, 12), (795, 125, 16)):
            ang = ((f + ph) / n_frames) * math.tau
            fx = int(fx0 + math.sin(ang) * 9)
            fy = int(fy0 + math.cos(ang * 2) * 5)
            if (f + ph) % 5 != 0:
                rect(px, w, h, fx, fy, 3, 3, p["gold_hi"] if mode == "dark" else p["brass"])

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"hero-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 2. SUTAN · GUILD ARCHITECT ILLUSTRATED 16-BIT JRPG DIALOG BOX (1200x198)
# ---------------------------------------------------------------------------
def render_dialog(mode: str) -> None:
    w, h = 1200, 198
    p = palettes(mode)

    # Prepare crisp 16-bit illustrated Scholar + peeking cat portrait (132x132)
    port_src = Image.open(ART_FILES[f"portrait_{mode}"]).convert("RGB")
    port_img = crisp_pixel_resize(port_src, 132, 132, pixel_grid=2)

    slides = [
        ("Welcome, traveler. I'm Sutan Arlie Johan,", "a Backend & Full-Stack Builder from Depok."),
        ("Web Developer Intern at PT Kamiko Cipta", "Solusi, building Laravel & TypeScript apps."),
        ("Check the Quest Board below for live work,", "or summon me via Email & LinkedIn anytime."),
    ]

    # Build static base HUD box (subtle radial vignette so it isn't a flat solid fill)
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        row_c = blend(p["bg_hi"], p["bg_deep"], t)
        for x in range(w):
            bpx[x, y] = row_c
    draw_jrpg_border(base, p, u=3, mid_clasp=False)

    # Iconic floating nameplate "SUTAN · GUILD ARCHITECT"
    np_txt = "SUTAN · GUILD ARCHITECT"
    np_w = measure_3x5(np_txt, scale=3) + 40
    rect(bpx, w, h, 38, 0, np_w, 32, p["frame_out"])
    rect(bpx, w, h, 41, 3, np_w - 6, 26, p["brass"])
    rect(bpx, w, h, 44, 6, np_w - 12, 20, p["bg_deep"])
    rect(bpx, w, h, 41, 3, 6, 6, p["brass_hi"])
    rect(bpx, w, h, 38 + np_w - 9, 3, 6, 6, p["brass_hi"])
    draw_3x5(bpx, w, h, 58, 9, np_txt, p["gold_hi"] if mode == "dark" else p["gold"], scale=3)

    # Ornate Portrait Frame (x=38..178, y=44..184)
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

        # Typing frames
        for ti, shown in enumerate(steps):
            fr = base.copy()
            px = fr.load()
            # Subtle golden speaking aura ripple along portrait border while typing!
            if shown < total and ti % 2 == 0:
                rect(px, w, h, 38, 44, 138, 3, p["gold_hi"])
                rect(px, w, h, 38, 179, 138, 3, p["gold_hi"])
            # Twinkling star inside portrait sky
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

        # Reading hold frames (8 frames * 420ms = 3.36s with bouncing gold ▼ & peeking cat sparkle)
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
# 3. CRAFT ARCHITECTURE: ASTRAL CONSTELLATION BLUEPRINT & MANA PIPELINE (1200x420)
# ---------------------------------------------------------------------------
def render_architecture(mode: str) -> None:
    w, h = 400, 140
    scale = 3
    p = palettes(mode)
    frames: list[Image.Image] = []
    font_title = load_font(("georgiab.ttf", "georgia.ttf"), 27)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_node = load_font(("georgiab.ttf", "georgia.ttf"), 19)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12)

    sp_pal = {
        "0": p["frame_out"], "1": p["steel_0"], "2": p["steel_1"], "3": p["steel_2"],
        "g": p["brass"], "H": p["brass_hi"], "r": p["ember"], "R": p["crimson"],
        "w": p["wood_1"], "W": p["wood_3"], "p": p["page"], "T": p["glow_rune"],
    }
    grimoire = [
        "...000000000000...", "..0rrrrrrrrrrrr0..", ".0rRggggggggggRr0.", ".0rRgppppppppgRr0.",
        ".0rRgppTTTTppgRr0.", ".0rRgppTggTppgRr0.", ".0rRgppTTTTppgRr0.", ".0rRgppppppppgRr0.",
        ".0rRggggggggggRr0.", ".0rrrrrrrrrrrrrr0.", ".00pppppppppppp00.", "..00000000000000..",
    ]
    lantern = [
        "......000000......", ".....0gggggg0.....", "....0gHHHHHHg0....", "...00gggggggg00...",
        "...0gHppppppHg0...", "...0gpHHHHHHpg0...", "...0gpHHrrHHpg0...", "...0gpHHHHHHpg0...",
        "...0gHppppppHg0...", "...00gggggggg00...", "....0gwwwwwwg0....", ".....00000000.....",
    ]

    # Build richly textured Astral Constellation Blueprint background once!
    bg_small = Image.new("RGB", (w, h), p["bg"])
    bpx = bg_small.load()
    for y in range(h):
        for x in range(w):
            dx = (x - w * 0.5) / (w * 0.5)
            dy = (y - h * 0.52) / (h * 0.55)
            d = min(1.0, math.sqrt(dx * dx + dy * dy))
            bpx[x, y] = blend(p["bg_hi"], p["bg_deep"], d * 0.85)
    # Subtle antique celestial star-chart rings & blueprint dot grid
    grid_c = blend(p["bg"], p["frame_hi"], 0.28)
    for y in range(18, h - 12, 16):
        for x in range(18, w - 12, 16):
            put(bpx, w, h, x, y, grid_c)
    for rad in (52, 86):
        for deg in range(0, 360, 4):
            r = math.radians(deg)
            put(bpx, w, h, int(200 + math.cos(r) * rad), int(84 + math.sin(r) * rad * 0.55), grid_c)
    # Continuous carved stone workshop shelf beneath all 3 shrines
    rect(bpx, w, h, 26, 102, 348, 3, p["wood_2"])
    rect(bpx, w, h, 26, 101, 348, 1, p["brass_lo"])

    draw_3x5(bpx, w, h, 14, 12, "01 · CRAFT ARCHITECTURE", p["gold"], p["text_sh"])
    rmeta = "ASTRAL BLUEPRINT · DATA · API · UI"
    draw_3x5(bpx, w, h, 386 - measure_3x5(rmeta), 12, rmeta, p["text_mut"])
    rect(bpx, w, h, 14, 20, 372, 1, p["frame_lo"])
    rect(bpx, w, h, 14, 20, 44, 1, p["brass"])
    put(bpx, w, h, 58, 20, p["brass_hi"])

    for f in range(20):
        img = bg_small.copy()
        px = img.load()
        centers = (72, 200, 328)
        glows = (p["glow_rune"], p["lantern_glow"], p["ember"])

        # Multi-particle flowing golden mana streams
        for x_start in (110, 238):
            rect(px, w, h, x_start, 83, 52, 1, p["frame_lo"])
            for dx in range(2, 50, 5):
                rect(px, w, h, x_start + dx, 83, 3, 1, p["brass_lo"])
            for trail, col in ((0, p["gold_hi"]), (-3, p["gold"]), (-6, p["brass"]), (-9, p["ember"])):
                ox = x_start + ((f * 3 + trail) % 50)
                if trail == 0:
                    rect(px, w, h, ox - 1, 82, 3, 3, p["gold"])
                    put(px, w, h, ox, 83, col)
                else:
                    put(px, w, h, ox, 83, col)
            ax = x_start + 48
            put(px, w, h, ax, 83, p["brass_hi"])
            put(px, w, h, ax - 1, 82, p["brass"])
            put(px, w, h, ax - 1, 84, p["brass"])

        for idx, (cx, gcol) in enumerate(zip(centers, glows)):
            bob = -1 if ((f + idx * 7) % 10) < 5 else 0
            rect(px, w, h, cx - 34, 60, 68, 42, p["frame_in"])
            rect(px, w, h, cx - 32, 62, 64, 38, p["bg_deep"])
            rect(px, w, h, cx - 32, 62, 64, 1, p["brass_lo"])
            for rx, ry in ((cx - 32, 62), (cx + 31, 62), (cx - 32, 99), (cx + 31, 99)):
                put(px, w, h, rx, ry, p["brass_hi"])
            rect(px, w, h, cx - 20, 95, 40, 3, p["wood_2"])
            rect(px, w, h, cx - 16, 94, 32, 1, p["brass_hi"])

            if idx == 0:
                draw_sprite(px, w, h, cx - 9, 73 + bob, grimoire, sp_pal)
                for si in range(2):
                    ang = (f / 20.0) * math.tau + si * math.pi
                    sx, sy = int(cx + math.cos(ang) * 20), int(80 + math.sin(ang) * 8)
                    rect(px, w, h, sx - 1, sy - 1, 2, 2, p["glow_rune"])
                    put(px, w, h, sx - 1, sy - 1, p["gold_hi"])
            elif idx == 1:
                acx, acy = cx, 80 + bob
                for deg in range(0, 360, 15):
                    r = math.radians(deg + f * 18)
                    put(px, w, h, int(acx + math.cos(r) * 12), int(acy + math.sin(r) * 12), p["brass_hi"] if (deg % 90 == 0) else p["brass"])
                for deg in range(0, 360, 24):
                    r = math.radians(deg - f * 18)
                    put(px, w, h, int(acx + math.cos(r) * 8), int(acy + math.sin(r) * 5), p["gold_hi"])
                rect(px, w, h, acx - 3, acy - 3, 7, 7, p["frame_out"])
                rect(px, w, h, acx - 2, acy - 2, 5, 5, p["glow_rune"] if (f % 6) < 3 else p["gold"])
                put(px, w, h, acx, acy, p["gold_hi"])
            else:
                draw_sprite(px, w, h, cx - 9, 73 + bob, lantern, sp_pal)
                for fi in range(3):
                    fy = 90 - ((f * 2 + fi * 7) % 24)
                    fx = cx - 14 + fi * 14 + int(math.sin((f + fi * 4) * 0.6) * 2)
                    put(px, w, h, fx, fy, p["gold_hi"] if mode == "dark" else p["ember"])

        hi = img.resize((w * scale, h * scale), Image.NEAREST)
        for idx, (cx, gcol) in enumerate(zip(centers, glows)):
            add_radial_glow(hi, cx * scale, 80 * scale, 64, gcol, 52 if mode == "dark" else 26, pixel_step=3)
        draw_jrpg_border(hi, p, u=3, mid_clasp=True)

        draw = ImageDraw.Draw(hi)
        draw.text((42, 74), "From database schema to deployed product.", fill=p["text"], font=font_title)
        draw.text((42, 114), "Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.", fill=p["text_sub"], font=font_sub)
        draw.text((42, 137), "Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.", fill=p["text_sub"], font=font_sub)
        for lx, title, sub in (
            (72 * scale, "Data & Domain", "PostgreSQL · MySQL · Supabase"),
            (200 * scale, "API & Automation", "Laravel · PHP · REST API · Workflows"),
            (328 * scale, "Product Interface", "TypeScript · Next.js · Tailwind CSS"),
        ):
            draw.text((lx, 336), title, fill=p["text"], font=font_node, anchor="mt")
            draw.text((lx, 366), sub, fill=p["text_mut"], font=font_mono, anchor="mt")
        frames.append(hi)

    save_quantized_apng(frames, OUT_DIR / f"architecture-{mode}.png", durations=125, colors=160)


# ---------------------------------------------------------------------------
# 4. FULL-BLEED ILLUSTRATED MAU'S KITCHEN TAVERN-KITCHEN (1200x360)
# ---------------------------------------------------------------------------
def render_maus_kitchen(mode: str) -> None:
    w, h = 1200, 360
    p = palettes(mode)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consola.ttf", "cour.ttf"), 14)

    # Crop right kitchen scene cleanly (x=420..1376, y=72..756 -> 956x684 -> 503x360) + seamless left wall!
    src = Image.open(ART_FILES["maus"]).convert("RGB")
    if mode == "light":
        src = ImageEnhance.Brightness(src).enhance(1.16)
        src = ImageEnhance.Contrast(src).enhance(0.95)
    # Scale full width to 1080x603 so left beam + spice shelf + hearth + ramen + cloche + cat sit luxuriously across right 600px!
    crop_box = src.crop((320, 62, 1376, 760))
    right_art = crisp_pixel_resize(crop_box, 546, h, pixel_grid=2)

    base = Image.new("RGB", (w, h), hex_rgb("#10141f") if mode == "dark" else p["bg"])
    base.paste(right_art, (w - 546, 0))

    # Seamless feathered scrim across left panel into wood post (x=654..730)
    scrim = hex_rgb("#10141f") if mode == "dark" else p["bg"]
    bpx = base.load()
    for x in range(654, 736):
        a = 1.0 - (x - 654) / 82.0
        for y in range(h):
            bpx[x, y] = blend(bpx[x, y], scrim, a)

    # Left Quest Plaque copy & crisp pixel title
    bw = measure_3x5("LIVE REALM", scale=3) + 40
    rect(bpx, w, h, 42, 34, bw, 33, p["emerald"])
    rect(bpx, w, h, 45, 37, bw - 6, 27, p["emerald_bg"])
    draw_3x5(bpx, w, h, 76, 43, "LIVE REALM", p["emerald"], scale=3)
    draw_5x7(bpx, w, h, 42, 86, "Mau's Kitchen", p["text"], p["text_sh"], scale=7, bevel=p["gold_hi"] if mode == "dark" else None)

    tx = 42
    for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
        tw = measure_3x5(tag, scale=3) + 20
        rect(bpx, w, h, tx, 276, tw, 33, p["tag_bd"])
        rect(bpx, w, h, tx + 3, 279, tw - 6, 27, p["tag_bg"])
        draw_3x5(bpx, w, h, tx + 10, 285, tag, p["text"], scale=3)
        tx += tw + 12

    draw_b = ImageDraw.Draw(base)
    draw_b.text((42 + bw + 18, 43), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
    draw_b.text((42, 168), "Customer menu discovery, structured ordering, and daily", fill=p["text_sub"], font=font_body)
    draw_b.text((42, 194), "kitchen admin operations running live in production.", fill=p["text_sub"], font=font_body)
    draw_jrpg_border(base, p, u=3, mid_clasp=True)

    frames: list[Image.Image] = []
    n_frames = 20
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)

        # Pulsing emerald live indicator dot
        rect(px, w, h, 54, 46, 9, 9, p["gold_hi"] if (f % 8) < 2 else p["emerald"])

        # Brick hearth oven flickering fire glow + rising embers (around x=1075, y=188)
        add_radial_glow(fr, 1075, 186, int(68 + pulse * 10), p["lantern_glow"], int(72 + pulse * 26), pixel_step=3)
        for ei in range(4):
            ey = 198 - ((f * 3 + ei * 11) % 44)
            ex = 1062 + ei * 8 + int(math.sin((f + ei * 3) * 0.7) * 4)
            rect(px, w, h, ex, ey, 3, 3, p["gold_hi"] if ei % 2 == 0 else p["ember"])

        # Brass counter lantern pulse (x=926, y=248)
        add_radial_glow(fr, 926, 248, int(40 + pulse * 6), p["lantern_glow"], int(55 + pulse * 20), pixel_step=3)

        # Steaming ramen bowl curling wisps (x=1030, y=224)
        for si in range(3):
            prog = (f + si * 7) % n_frames
            sy = 236 - prog * 2
            sx = 1022 + si * 7 + int(math.sin((f + si * 4) * 0.6) * 4)
            rect(px, w, h, sx, sy, 3, 3, p["page"])

        # Gleaming golden serving cloche sparkle (x=1092, y=242)
        if f % 6 < 3:
            draw_pixel_sparkle(px, w, h, 1096, 232, 1 if f % 6 == 1 else 0, p["gold_hi"], p["gold"], u=2)

        # Cute ginger cat stool happy sparkle (x=1142, y=260)
        if 10 <= f <= 15:
            draw_pixel_sparkle(px, w, h, 1146, 256 - (f - 10) * 2, 1 if f in (12, 13) else 0, p["gold_hi"], p["gold"], u=2)

        # Illuminated bottom counter RPG pipeline badges: MENU -> QUEUE -> SERVED
        act = (f // 7) % 3
        for st_i, (sx, lbl, scol) in enumerate(((738, "MENU", p["steel_2"]), (868, "QUEUE", p["ember"]), (998, "SERVED", p["emerald"]))):
            is_a = (st_i == act)
            rect(px, w, h, sx, 314, 108, 30, p["frame_out"])
            rect(px, w, h, sx + 3, 317, 102, 24, p["brass"] if is_a else p["frame_lo"])
            rect(px, w, h, sx + 6, 320, 96, 18, p["bg_deep"])
            rect(px, w, h, sx + 48, 309, 12, 5, p["gold_hi"] if is_a else scol)
            lw = measure_3x5(lbl, scale=2)
            draw_3x5(px, w, h, sx + 54 - lw // 2, 324, lbl, p["gold_hi"] if (is_a and mode == "dark") else (p["gold"] if is_a else p["text_sub"]), scale=2)
        for ax in (848, 978):
            rect(px, w, h, ax, 328, 18, 3, p["brass_lo"])
            rect(px, w, h, ax + ((f * 2) % 16), 328, 4, 3, p["gold_hi"])

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-maus-kitchen-{mode}.png", durations=125, colors=192)


# ---------------------------------------------------------------------------
# 5 & 6. ILLUSTRATED SKILL PATH AI (684x312) & SOLAR SYSTEM AR (498x312)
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

    # Ornate brass showcase frame for illustrated Skill Spire (x=394..664, y=22..292)
    rect(bpx, w, h, 391, 19, 276, 276, p["frame_out"])
    rect(bpx, w, h, 394, 22, 270, 270, p["brass"])
    rect(bpx, w, h, 394, 22, 9, 9, p["brass_hi"])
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
    draw_jrpg_border(base, p, u=3, mid_clasp=False)

    frames: list[Image.Image] = []
    n_frames = 20
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        # Radiant golden crystal pulse (centered on crystal around x=594, y=94)
        add_radial_glow(fr, 594, 94, int(52 + pulse * 10), p["lantern_glow"], int(72 + pulse * 26), pixel_step=3)
        for sx, sy, ph in ((562, 74, 0), (622, 86, 4), (576, 124, 8), (434, 62, 12), (496, 54, 16)):
            tw = (f // 2 + ph) % 5
            if tw == 0:
                draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["gold"], u=2)
        # Rising golden magic motes climbing up the runic stairs!
        for mi in range(5):
            prog = (f + mi * 4) % n_frames
            mx = 420 + mi * 44 + int(math.sin((f + mi) * 0.7) * 5)
            my = 256 - prog * 7
            if 36 < my < 280:
                rect(px, w, h, mx, my, 3, 3, p["gold_hi"])
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-skill-path-{mode}.png", durations=125, colors=192)


def render_solar_ar(mode: str) -> None:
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

    rect(bpx, w, h, 249, 39, 238, 238, p["frame_out"])
    rect(bpx, w, h, 252, 42, 232, 232, p["brass"])
    rect(bpx, w, h, 252, 42, 9, 9, p["brass_hi"])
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
    draw_jrpg_border(base, p, u=3, mid_clasp=False)

    frames: list[Image.Image] = []
    n_frames = 20
    cx, cy = 368, 158
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        add_radial_glow(fr, cx, cy, int(46 + pulse * 8), p["ember"], int(48 + pulse * 18), pixel_step=3)
        ang1 = (f / n_frames) * math.tau
        mx1, my1 = int(cx + math.cos(ang1) * 88), int(cy + math.sin(ang1) * 42 - math.cos(ang1) * 18)
        if 258 < mx1 < 476 and 48 < my1 < 268:
            rect(px, w, h, mx1 - 4, my1 - 4, 8, 8, p["glow_rune"])
            rect(px, w, h, mx1 - 2, my1 - 2, 4, 4, p["star"])
        ang2 = -(f / n_frames) * math.tau + 1.5
        mx2, my2 = int(cx + math.cos(ang2) * 66), int(cy + math.sin(ang2) * 74)
        if 258 < mx2 < 476 and 48 < my2 < 268:
            rect(px, w, h, mx2 - 3, my2 - 3, 6, 6, p["gold_hi"])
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
# 7-9. ROW 3 ANIMATED PIXEL QUEST CARDS (381x237)
# ---------------------------------------------------------------------------
def render_row3_cards(mode: str) -> None:
    w, h = 127, 79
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

            dx0, dy0, dx1, dy1 = 88, 8, 119, 36
            rect(px, w, h, dx0 - 1, dy0 - 1, dx1 - dx0 + 2, dy1 - dy0 + 2, p["brass"])
            rect(px, w, h, dx0, dy0, dx1 - dx0, dy1 - dy0, p["bg_deep"])

            if kind == "quill":
                rect(px, w, h, 93, 15, 16, 17, p["page"])
                rect(px, w, h, 92, 14, 18, 2, p["brass"])
                rect(px, w, h, 92, 31, 18, 2, p["brass"])
                written = 1 + (f // 3) % 6
                for li in range(min(3, (written + 1) // 2)):
                    lw = min(10, max(2, (written - li * 2) * 5))
                    rect(px, w, h, 96, 19 + li * 4, lw, 1, p["ember"] if li == 0 else p["text_mut"])
                qx, qy = 103 + (f % 4), 13 + ((f // 7) % 3) * 3
                draw_sprite(px, w, h, qx, qy, ["...HH", "..Hgg", ".Hg..", "g0..."], {"H": p["gold_hi"], "g": p["gold"], "0": p["frame_out"]})
                if f % 4 < 2:
                    put(px, w, h, qx - 1, qy + 3, p["glow_rune"])
            elif kind == "fish":
                rect(px, w, h, dx0, 27, dx1 - dx0, 9, p["water_0"])
                sh = (f // 3) % 6
                rect(px, w, h, dx0 + 2 + sh, 29, 8, 1, p["water_2"])
                rect(px, w, h, dx0 + 16 - sh, 33, 7, 1, p["water_1"])
                bob = -1 if (f % 10) < 5 else 0
                rect(px, w, h, 94, 21 + bob, 19, 9, p["wood_2"])
                rect(px, w, h, 95, 22 + bob, 17, 7, p["wood_3"])
                draw_sprite(px, w, h, 97, 13 + bob, ["...00000....", ".00TTTTT00..", "0T2TTTTTT00T", ".00TTTTT00.."], {"0": p["frame_out"], "T": p["glow_rune"], "2": p["page"]})
                rect(px, w, h, 101, 23 + bob, 4, 4, p["gold"])
                put(px, w, h, 102 + (f % 2), 24 + bob, p["gold_hi"])
            else:
                rect(px, w, h, 93, 11, 21, 2, p["brass_hi"])
                wave = 1 if (f % 8) < 4 else 0
                for by in range(13, 29):
                    wx = wave if by > 20 else 0
                    rect(px, w, h, 97 + wx, by, 13, 1, p["crimson"])
                    if 16 <= by <= 23:
                        rect(px, w, h, 101 + wx, by, 5, 1, p["gold"])
                put(px, w, h, 103, 19, p["gold_hi"])
                for tx_t in (92, 114):
                    rect(px, w, h, tx_t, 24, 2, 7, p["wood_3"])
                    put(px, w, h, tx_t, 22 - (f % 2), p["gold_hi"])
                    put(px, w, h, tx_t + 1, 23, p["ember"])

            tx = 9
            for tg in tags:
                tw = measure_3x5(tg) + 4
                rect(px, w, h, tx, 50, tw, 9, p["tag_bd"])
                rect(px, w, h, tx + 1, 51, tw - 2, 7, p["tag_bg"])
                draw_3x5(px, w, h, tx + 2, 52, tg, p["text"])
                tx += tw + 3
            draw_sprite(px, w, h, 56, 65, ["#..", "##.", "###", "##.", "#.."], {"#": p["ember"]})

            hi = img.resize((w * scale, h * scale), Image.NEAREST)
            draw_jrpg_border(hi, p, u=3, mid_clasp=False)
            draw = ImageDraw.Draw(hi)
            draw.text((26, 24), t1, fill=p["text"], font=font_title)
            draw.text((26, 48), t2, fill=p["text"], font=font_title)
            draw.text((26, 92), lines[0], fill=p["text_sub"], font=font_body)
            draw.text((26, 112), lines[1], fill=p["text_sub"], font=font_body)
            draw.text((26, 194), "Inspect repository", fill=p["ember"], font=font_link)
            frames.append(hi)

        save_quantized_apng(frames, OUT_DIR / f"{slug}-{mode}.png", durations=125, colors=128)


# ---------------------------------------------------------------------------
# 10. FULL-BLEED ILLUSTRATED CASTLE BALCONY & STARGAZING CAT FOOTER (1200x360)
# ---------------------------------------------------------------------------
def build_footer_base(mode: str) -> Image.Image:
    w, h = 1200, 360
    p = palettes(mode)
    src = Image.open(ART_FILES[f"footer_{mode}"]).convert("RGB")
    full = crisp_pixel_resize(src, w, 670, pixel_grid=2)

    # Smart sky compression: keep top 120px (with moon in Dark mode) + bottom 240px (entire mountain valley, castle, glowing brazier, balcony & ginger pixel cat!)
    # and smoothly cross-blend the featureless sky band at y=105..155!
    base = Image.new("RGB", (w, h))
    top_sky = full.crop((0, 0, w, 136))
    bot_scene = full.crop((0, 670 - 256, w, 670))  # y=414..670 -> 100% of brazier, mountains, castle & cat!
    base.paste(top_sky, (0, 0))
    base.paste(bot_scene, (0, h - 256))

    # Seamless 32px vertical feather blend between top sky and lower horizon sky (y=104..136)
    tpx = top_sky.load()
    bpx = base.load()
    for y in range(104, 136):
        a = (y - 104) / 32.0
        for x in range(w):
            bpx[x, y] = blend(tpx[x, y], bpx[x, y], a)

    # Soft subtle upper-center contrast backing for editorial motto (zero box edges!)
    scrim = hex_rgb("#0d1221") if mode == "dark" else hex_rgb("#f7f1e3")
    for y in range(16, 162):
        wy = 1.0 - abs((y - 88) / 76.0)
        wy = max(0.0, wy) ** 0.7
        for x in range(140, 1060):
            wx = 1.0 - abs((x - 600) / 460.0)
            wx = max(0.0, wx) ** 0.6
            a = wx * wy * (0.42 if mode == "dark" else 0.58)
            if a > 0.01:
                bpx[x, y] = blend(bpx[x, y], scrim, a)

    font_motto = load_font(("georgiab.ttf", "georgia.ttf"), 29)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_meta = load_font(("consola.ttf", "cour.ttf"), 12)
    draw = ImageDraw.Draw(base)
    if mode == "dark":
        draw.text((602, 36), "Observe the problem · Design the flow · Ship the system", fill=p["text_sh"], font=font_motto, anchor="mt")
    draw.text((600, 34), "Observe the problem · Design the flow · Ship the system", fill=p["text"], font=font_motto, anchor="mt")
    draw.text((600, 82), "Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.", fill=p["text_sub"], font=font_sub, anchor="mt")
    draw.text((600, 114), "Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com", fill=p["text_mut"], font=font_meta, anchor="mt")

    draw_jrpg_border(base, p, u=3, mid_clasp=True)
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

        # 1. Left Iron Brazier lively crackling flame glow & rising ember sparks (x=320, y=224)
        add_radial_glow(fr, 320, 224, int(76 + pulse * 12), p["lantern_glow"], int(78 + pulse * 26) if mode == "dark" else int(44 + pulse * 18), pixel_step=3)
        for ei in range(5):
            prog = (f + ei * 4) % n_frames
            ey = 216 - prog * 3
            ex = 304 + ei * 8 + int(math.sin((f + ei * 3) * 0.7) * 5)
            if ey > 140:
                rect(px, w, h, ex, ey, 3, 3, p["gold_hi"] if ei % 2 == 0 else p["ember"])

        # 2. Distant Castle Spires tiny warm twinkling windows (around x=768, y=246)
        if f % 4 < 3:
            rect(px, w, h, 766, 244, 3, 3, p["gold_hi"])
            rect(px, w, h, 774, 252, 3, 3, p["gold"])

        # 3. Drifting golden fireflies across the mountain valley & balcony
        for fx0, fy0, ph in ((190, 200, 0), (412, 188, 3), (586, 266, 6), (674, 276, 10), (924, 202, 14), (1092, 186, 17)):
            ang = ((f + ph) / n_frames) * math.tau
            fx = int(fx0 + math.sin(ang) * 11)
            fy = int(fy0 + math.cos(ang * 2) * 5)
            if (f + ph) % 5 != 0:
                rect(px, w, h, fx, fy, 3, 3, p["gold_hi"] if mode == "dark" else p["brass"])

        # 4. Starry night twinkling & shooting star (Dark) or drifting sunlit glints (Light)
        if mode == "dark":
            for sx, sy, ph in ((82, 46, 0), (146, 86, 3), (1026, 48, 6), (1142, 74, 9), (980, 96, 12)):
                tw = (f // 2 + ph) % 5
                if tw == 0:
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

        # 5. Cute ginger pixel cat on right stone parapet soft happy sparkle (x=1018, y=184)
        if 8 <= f <= 15:
            k = f - 8
            draw_pixel_sparkle(px, w, h, 1016, 182 - k * 2, 1 if k in (2, 3, 4) else 0, p["gold_hi"], p["gold"], u=2)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"footer-{mode}.png", durations=125, colors=192)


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
