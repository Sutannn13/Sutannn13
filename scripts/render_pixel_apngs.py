#!/usr/bin/env python3
"""Composite & animate 22 HD-2D Pixel MMORPG APNGs into assets/rpg-v5/.

Elevates the entire GitHub profile into a cohesive Pixel MMORPG Character Sheet & Guild Hall:
  - Beveled pixel-bitmap display typography with dark RPG outline across Hero, Quests & Grimoire
  - Full-world Hero Observatory with distant citadel silhouette, drifting clouds & Character Class HUD
  - Sky-Archipelago World Map Craft Architecture with compass rose, drifting clouds & 3 levitating islands
  - Carved-timber Mau's Kitchen Bounty + all 3 Row-3 Quests upgraded to levitating 3D isometric islands
  - Physical leather-bound Open Grimoire with layered page edges, 3D isometric crystal pillars & skill icons
  - Shared adaptive palette quantization for flicker-free pixels & fast GitHub README loading
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "rpg-v5"
ART_DIR = Path(r"C:\Users\Sutan Arlie Johan\.gemini\antigravity-cli\brain\d744064e-6002-46d4-aed5-188cc03b89d1")

ART_FILES = {
    "hero_dark": ART_DIR / "hd2d_hero_dark_1797060616131.jpg",
    "hero_light": ART_DIR / "hd2d_hero_light_1797060634743.jpg",
    "maus": ART_DIR / "hd2d_maus_kitchen_1797060616455.jpg",
    "island_data": ART_DIR / "hd2d_island_data_1797060616745.jpg",
    "island_api": ART_DIR / "hd2d_island_api_v2_1797060663802.jpg",
    "island_ui": ART_DIR / "hd2d_island_ui_v2_1797060673074.jpg",
    "quest_press": ART_DIR / "hd2d_quest_press_1797437329782.jpg",
    "quest_fish": ART_DIR / "hd2d_quest_fish_1797437437784.jpg",
    "quest_hmti": ART_DIR / "hd2d_quest_hmti_1797437343356.jpg",
    "portrait_dark": ART_DIR / "portrait_dark_1796181847622.jpg",
    "portrait_light": ART_DIR / "portrait_light_1796181868747.jpg",
    "skill": ART_DIR / "skill_spire_1796181862403.jpg",
    "solar": ART_DIR / "solar_orrery_1796181872992.jpg",
    "footer_dark": ART_DIR / "footer_dark_1796181854293.jpg",
    "footer_light": ART_DIR / "footer_light_1796181874040.jpg",
}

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
    ">": ["#..", ".#.", "..#", ".#.", "#.."],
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
            "bg_hi": hex_rgb("#1e2538"),
            "bg_deep": hex_rgb("#0c101a"),
            "bg_shell": hex_rgb("#101420"),
            "wood_bg": hex_rgb("#1b1413"),
            "wood_hi": hex_rgb("#261b18"),
            "wood_deep": hex_rgb("#110c0b"),
            "velvet": hex_rgb("#181728"),
            "velvet_hi": hex_rgb("#222038"),
            "frame_out": hex_rgb("#06080e"),
            "frame_hi": hex_rgb("#5c6b8e"),
            "frame_mid": hex_rgb("#35405c"),
            "frame_lo": hex_rgb("#20273b"),
            "frame_in": hex_rgb("#090c14"),
            "inner_hi": hex_rgb("#34405e"),
            "inner_lo": hex_rgb("#0b0e17"),
            "brass_hi": hex_rgb("#fff2bd"),
            "brass": hex_rgb("#dfa846"),
            "brass_lo": hex_rgb("#8a5e1c"),
            "text": hex_rgb("#f5eedc"),
            "text_sub": hex_rgb("#c4bba7"),
            "text_mut": hex_rgb("#9e9686"),
            "text_sh": hex_rgb("#06080e"),
            "gold": hex_rgb("#f0b954"),
            "gold_hi": hex_rgb("#fff3c4"),
            "ember": hex_rgb("#e57a52"),
            "crimson": hex_rgb("#c9533e"),
            "crimson_dk": hex_rgb("#7a2c20"),
            "emerald": hex_rgb("#68c992"),
            "emerald_bg": hex_rgb("#132921"),
            "tag_bg": hex_rgb("#1a2133"),
            "tag_bd": hex_rgb("#4c5b7d"),
            "glow_rune": hex_rgb("#65e0cc"),
            "lantern_glow": hex_rgb("#ffcb6b"),
            "wood_0": hex_rgb("#211310"),
            "wood_1": hex_rgb("#3b2318"),
            "wood_2": hex_rgb("#613924"),
            "wood_3": hex_rgb("#9e663d"),
            "page": hex_rgb("#f2e8ce"),
            "page_edge": hex_rgb("#c4b28e"),
            "steel_0": hex_rgb("#1f2638"),
            "steel_1": hex_rgb("#3b4763"),
            "steel_2": hex_rgb("#68789c"),
            "steel_3": hex_rgb("#b0bedb"),
            "star": hex_rgb("#fff9e3"),
            "divider": hex_rgb("#2c3650"),
        }
    return {
        "canvas": hex_rgb("#ffffff"),
        "bg": hex_rgb("#f6efe0"),
        "bg_hi": hex_rgb("#fcf7ec"),
        "bg_deep": hex_rgb("#ebe1cc"),
        "bg_shell": hex_rgb("#efe6d3"),
        "wood_bg": hex_rgb("#f2e7d2"),
        "wood_hi": hex_rgb("#faf3e6"),
        "wood_deep": hex_rgb("#e5d6ba"),
        "velvet": hex_rgb("#f5ecda"),
        "velvet_hi": hex_rgb("#fbf5e8"),
        "frame_out": hex_rgb("#4a331d"),
        "frame_hi": hex_rgb("#b58e60"),
        "frame_mid": hex_rgb("#8c6840"),
        "frame_lo": hex_rgb("#694a2b"),
        "frame_in": hex_rgb("#3d2916"),
        "inner_hi": hex_rgb("#fffdf7"),
        "inner_lo": hex_rgb("#d6c5a7"),
        "brass_hi": hex_rgb("#fae298"),
        "brass": hex_rgb("#c48a2b"),
        "brass_lo": hex_rgb("#784e14"),
        "text": hex_rgb("#1b1611"),
        "text_sub": hex_rgb("#473c30"),
        "text_mut": hex_rgb("#615344"),
        "text_sh": hex_rgb("#dfd2b8"),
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
        "page_edge": hex_rgb("#d1bfa0"),
        "steel_0": hex_rgb("#3d4659"),
        "steel_1": hex_rgb("#5e6a82"),
        "steel_2": hex_rgb("#8694b0"),
        "steel_3": hex_rgb("#c4cedf"),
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


def draw_rpg_border(
    img: Image.Image, p: dict[str, tuple[int, int, int]],
    u: int = 3, mid_clasp: bool = True, material: str = "iron",
) -> None:
    """Stamp diegetic MMORPG border in forged-iron, gilded-brass, or carved-timber."""
    w, h = img.size
    px = img.load()
    if material == "wood":
        hi, lo = p["wood_3"], p["wood_1"]
    elif material == "gold":
        hi, lo = p["brass"], p["brass_lo"]
    else:
        hi, lo = p["frame_hi"], p["frame_lo"]

    for cx, cy in ((0, 0), (w - 2 * u, 0), (0, h - 2 * u), (w - 2 * u, h - 2 * u)):
        rect(px, w, h, cx, cy, 2 * u, 2 * u, p["canvas"])
    rect(px, w, h, 3 * u, 0, w - 6 * u, u, p["frame_out"])
    rect(px, w, h, 3 * u, h - u, w - 6 * u, u, p["frame_out"])
    rect(px, w, h, 0, 3 * u, u, h - 6 * u, p["frame_out"])
    rect(px, w, h, w - u, 3 * u, u, h - 6 * u, p["frame_out"])
    for cx, cy in (
        (2 * u, u), (u, 2 * u), (w - 3 * u, u), (w - 2 * u, 2 * u),
        (2 * u, h - 2 * u), (u, h - 3 * u), (w - 3 * u, h - 2 * u), (w - 2 * u, h - 3 * u),
    ):
        rect(px, w, h, cx, cy, u, u, p["frame_out"])
    rect(px, w, h, 3 * u, u, w - 6 * u, u, hi)
    rect(px, w, h, u, 3 * u, u, h - 6 * u, hi)
    rect(px, w, h, 3 * u, h - 2 * u, w - 6 * u, u, lo)
    rect(px, w, h, w - 2 * u, 3 * u, u, h - 6 * u, lo)
    rect(px, w, h, 4 * u, 2 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 4 * u, h - 3 * u, w - 8 * u, u, p["frame_in"])
    rect(px, w, h, 2 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    rect(px, w, h, w - 3 * u, 4 * u, u, h - 8 * u, p["frame_in"])
    rect(px, w, h, 5 * u, 3 * u, w - 10 * u, max(1, u - 1), p["brass"] if material == "gold" else p["inner_hi"])
    for cx, cy, dx, dy in (
        (2 * u, 2 * u, u, u), (w - 3 * u, 2 * u, -u, u),
        (2 * u, h - 3 * u, u, -u), (w - 3 * u, h - 3 * u, -u, -u),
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
            rect(px, w, h, mx - 3 * u, yy, u, u, p["brass_lo"])
            rect(px, w, h, mx - 2 * u, yy, u, u, p["brass"])
            rect(px, w, h, mx - u, yy, 2 * u, u, p["brass_hi"])
            rect(px, w, h, mx + u, yy, u, u, p["brass"])
            rect(px, w, h, mx + 2 * u, yy, u, u, p["brass_lo"])


def add_radial_glow(
    img: Image.Image, cx: int, cy: int, radius: int,
    color: tuple[int, int, int], alpha_peak: int, pixel_step: int = 3,
) -> None:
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
    shadow_col: tuple[int, int, int], peak_alpha: float = 0.62, step: int = 3,
) -> None:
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


def draw_pixel_cloud(px, w: int, h: int, x0: int, y0: int, scale: int, c_hi: tuple[int, int, int], c_lo: tuple[int, int, int]) -> None:
    rows = [
        "....HHHHH.......",
        "..HHHHHHHHH.....",
        ".HHHHHHHHHHHH...",
        "HHHHHHHHHHHHHH..",
        "LLLLLLLLLLLLLL..",
    ]
    draw_sprite(px, w, h, x0, y0, rows, {"H": c_hi, "L": c_lo}, cell=scale)


def crisp_pixel_resize(img: Image.Image, target_w: int, target_h: int, pixel_grid: int = 2) -> Image.Image:
    gw, gh = max(1, target_w // pixel_grid), max(1, target_h // pixel_grid)
    small = img.resize((gw, gh), Image.Resampling.LANCZOS)
    return small.resize((target_w, target_h), Image.Resampling.NEAREST)


def extract_floating_island_rgba(
    src_path: Path, crop_box: tuple[int, int, int, int], target_size: tuple[int, int],
    pixel_grid: int = 2, lo_dist: float = 14.0, hi_dist: float = 34.0,
) -> Image.Image:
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


# 1. FULL-WORLD PIXEL MMORPG CHARACTER SHEET & FLOATING SKY-OBSERVATORY HERO (1200x476)
def build_hero_layers(mode: str) -> tuple[Image.Image, Image.Image, int, int]:
    w, h = 1200, 476
    p = palettes(mode)
    src = Image.open(ART_FILES[f"hero_{mode}"]).convert("RGB")
    scaled_full = crisp_pixel_resize(src, 824, 464, pixel_grid=2)
    spx = scaled_full.load()

    bg = Image.new("RGB", (w, h))
    bpx = bg.load()
    for y in range(h):
        rc = spx[368, min(463, int(y * 463 / max(1, h - 1)))]
        for x in range(w):
            bpx[x, y] = rc

    # Atmospheric distant pixel citadel spires & horizon mist across left sky (breaks empty box!)
    sil_col = hex_rgb("#161f34") if mode == "dark" else hex_rgb("#dfd0b4")
    sil_hi = hex_rgb("#212d4a") if mode == "dark" else hex_rgb("#ece0c9")
    # Distant stepped mountain ridge & guild spire silhouette along bottom-left y=396..464
    for rx, rw, rh in (
        (24, 90, 38), (104, 62, 56), (124, 22, 82), (160, 120, 44), (266, 86, 62),
        (294, 18, 96), (344, 146, 36), (476, 98, 50), (506, 20, 74), (566, 144, 32),
    ):
        rect(bpx, w, h, rx, h - 14 - rh, rw, rh, sil_col)
        rect(bpx, w, h, rx, h - 14 - rh, rw, 3, sil_hi)
    # Tiny warm distant tower windows in dark mode
    if mode == "dark":
        for wx, wy in ((132, h - 76), (132, h - 62), (301, h - 90), (301, h - 74), (513, h - 68)):
            rect(bpx, w, h, wx, wy, 4, 5, p["brass"])
        c_top = spx[368, 8]
        for sx, sy in (
            (86, 34), (218, 26), (384, 46), (540, 30), (634, 88), (650, 198),
            (602, 344), (664, 408), (488, 378), (1142, 42), (1160, 396), (718, 44),
        ):
            rect(bpx, w, h, sx, sy, 2, 2, blend(p["star"], c_top, 0.3))

    add_radial_glow(bg, 948, 232, 240, p["lantern_glow"], 30 if mode == "dark" else 22, pixel_step=4)

    island_crop = scaled_full.crop((370, 8, 822, 452))
    island_rgba = island_crop.convert("RGBA")
    ipx = island_rgba.load()
    iw, ih = island_rgba.size
    for y in range(ih):
        wy = min(1.0, min(y, ih - 1 - y) / 26.0)
        for x in range(iw):
            wx = min(1.0, x / 54.0, (iw - 1 - x) / 18.0)
            a = int(255 * max(0.0, min(1.0, wx * wy)))
            r, g, b, _ = ipx[x, y]
            ipx[x, y] = (r, g, b, a)

    # Top-left MMORPG Server & Live Presence Bar (100% factual, zero fake RPG numbers!)
    sp_pal = {"0": p["frame_out"], "g": p["brass"], "H": p["brass_hi"], "2": p["steel_1"], "b": p["brass_lo"]}
    crest = [
        ".000000.", "0gggggg0", "0g2HH2g0", "0gHHHHg0",
        "0g2HH2g0", ".0g22g0.", "..0gg0..", "...00...",
    ]
    draw_sprite(bpx, w, h, 44, 34, crest, sp_pal, cell=3)
    draw_3x5(bpx, w, h, 98, 38, "ONLINE · INTERNSHIP ACTIVE", p["emerald"], p["text_sh"], scale=2)
    draw_3x5(bpx, w, h, 356, 38, "SERVER: DEPOK · ID", p["gold"], p["text_sh"], scale=2)
    rect(bpx, w, h, 78, 56, 480, 2, p["divider"])
    rect(bpx, w, h, 78, 55, 166, 3, p["brass"])
    rect(bpx, w, h, 244, 55, 8, 3, p["brass_hi"])

    # Commanding Beveled Pixel-Art Display Nameplate (single wide line, authentic 16/32-bit MMORPG!)
    draw_5x7(
        bpx, w, h, 44, 82, "Sutan Arlie Johan",
        p["text"], p["text_sh"], scale=6,
        bevel=p["gold_hi"] if mode == "dark" else None,
    )

    # Authentic MMORPG Character Class & Guild Stat Strip (recessed forged iron / parchment ribbon)
    rect(bpx, w, h, 44, 148, 636, 62, p["frame_out"])
    rect(bpx, w, h, 47, 151, 630, 56, p["brass"] if mode == "dark" else p["frame_mid"])
    rect(bpx, w, h, 50, 154, 624, 50, p["bg_deep"])
    rect(bpx, w, h, 50, 154, 624, 2, p["inner_hi"])
    # Vertical bronze divider inside Character Sheet strip
    rect(bpx, w, h, 314, 160, 2, 38, p["divider"])
    draw_3x5(bpx, w, h, 64, 162, "CLASS", p["gold"], scale=2)
    draw_3x5(bpx, w, h, 330, 162, "GUILD", p["gold"], scale=2)

    font_val = load_font(("georgiab.ttf", "georgia.ttf"), 17)
    font_lead = load_font(("segoeui.ttf", "arial.ttf"), 16)
    draw = ImageDraw.Draw(bg)
    draw.text((64, 178), "Web Developer Intern", fill=p["text"], font=font_val)
    draw.text((330, 178), "PT Kamiko Cipta Solusi", fill=p["text"], font=font_val)

    # Concise positioning narrative
    draw.text((46, 232), "Turning operational workflows and relational data into", fill=p["text_sub"], font=font_lead)
    draw.text((46, 256), "dependable Laravel APIs and TypeScript product interfaces.", fill=p["text_sub"], font=font_lead)

    # Equipped Core Runes (4 compact MMORPG rune-tablets cleanly aligned at bottom-left)
    draw_3x5(bpx, w, h, 46, 304, "EQUIPPED CORE STACK", p["text_mut"], scale=2)
    tx = 46
    for tag, gem_c in (("LARAVEL 12", p["ember"]), ("TYPESCRIPT", p["gold"]), ("POSTGRESQL", p["glow_rune"]), ("NEXT.JS", p["steel_2"])):
        tw = measure_3x5(tag, scale=2) + 34
        rect(bpx, w, h, tx, 326, tw, 32, p["frame_out"])
        rect(bpx, w, h, tx + 2, 328, tw - 4, 28, p["tag_bd"])
        rect(bpx, w, h, tx + 4, 330, tw - 8, 24, p["tag_bg"])
        rect(bpx, w, h, tx + 10, 338, 8, 8, gem_c)
        rect(bpx, w, h, tx + 12, 340, 4, 4, p["gold_hi"] if mode == "dark" else p["page"])
        draw_3x5(bpx, w, h, tx + 24, 337, tag, p["text"], scale=2)
        tx += tw + 10

    return bg, island_rgba, 734, 14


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
        px = fr.load()

        # Subtle drifting pixel clouds behind left & center sky (2.5D atmosphere!)
        cloud_hi = hex_rgb("#222d47") if mode == "dark" else hex_rgb("#ffffff")
        cloud_lo = hex_rgb("#182036") if mode == "dark" else hex_rgb("#e9dcc3")
        cx1 = 560 + int(math.sin(ang) * 14)
        cx2 = 420 - int(math.sin(ang) * 10)
        draw_pixel_cloud(px, w, h, cx1, 386, 3, cloud_hi, cloud_lo)
        draw_pixel_cloud(px, w, h, cx2, 414, 2, cloud_hi, cloud_lo)

        # Pulsing emerald live-presence beacon dot right before ONLINE status
        rect(px, w, h, 80, 39, 9, 9, p["gold_hi"] if (f % 8) < 2 else p["emerald"])

        # Breathing contact shadow beneath floating 3D observatory island
        draw_contact_shadow(
            fr, 956, 444, int(124 - dy * 2.5), int(18 - dy * 0.4),
            hex_rgb("#05070d") if mode == "dark" else hex_rgb("#c7b596"),
            peak_alpha=0.45 if mode == "dark" else 0.32, step=3,
        )
        fr.paste(island_rgba, (ix0, iy0 + dy), island_rgba)
        px = fr.load()

        if mode == "dark":
            add_radial_glow(fr, 954, 144 + dy, int(62 + pulse * 9), p["lantern_glow"], int(76 + pulse * 24), pixel_step=3)
            add_radial_glow(fr, 994, 240 + dy, int(42 + pulse * 7), p["glow_rune"], int(62 + pulse * 20), pixel_step=3)
            for ri in range(4):
                prog = (f + ri * 5) % n_frames
                ry = 236 + dy - prog * 3
                rx = 974 + ri * 12 + int(math.sin((f + ri * 3) * 0.7) * 4)
                rect(px, w, h, rx, ry, 3, 3, p["glow_rune"] if ri % 2 == 0 else p["gold_hi"])
            add_radial_glow(fr, 1088, 258 + dy, int(34 + pulse * 5), p["lantern_glow"], int(64 + pulse * 20), pixel_step=3)
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = 302 + dy - prog * 2
                sx = 978 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                if sy > 258:
                    rect(px, w, h, sx, sy, 3, 3, p["page"])
            if 8 <= f <= 15:
                k = f - 8
                draw_pixel_sparkle(px, w, h, 956, 286 + dy - k * 2, 1 if k in (2, 3, 4) else 0, p["gold_hi"], p["gold"], u=2)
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
            add_radial_glow(fr, 938, 206 + dy, int(68 + pulse * 10), p["lantern_glow"], int(44 + pulse * 16), pixel_step=3)
            add_radial_glow(fr, 990, 234 + dy, int(36 + pulse * 6), p["lantern_glow"], int(48 + pulse * 16), pixel_step=3)
            if f % 5 < 2:
                draw_pixel_sparkle(px, w, h, 936, 194 + dy, 1, p["star"], p["gold_hi"], u=2)
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = 284 + dy - prog * 2
                sx = 860 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                if sy > 244:
                    rect(px, w, h, sx, sy, 3, 3, p["text_mut"])
            if 8 <= f <= 15:
                k = f - 8
                draw_pixel_sparkle(px, w, h, 888, 274 + dy - k * 2, 1 if k in (2, 3, 4) else 0, p["star"], p["brass"], u=2)

        for fx0, fy0, ph in ((754, 196, 0), (1122, 204, 5), (840, 82, 10), (1052, 370, 15)):
            a2 = ((f + ph) / n_frames) * math.tau
            fx = int(fx0 + math.sin(a2) * 10)
            fy = int(fy0 + math.cos(a2 * 2) * 5)
            if (f + ph) % 5 != 0:
                rect(px, w, h, fx, fy, 3, 3, p["gold_hi"] if mode == "dark" else p["brass"])

        draw_rpg_border(fr, p, u=3, mid_clasp=True, material="gold")
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"hero-{mode}.png", durations=125, colors=192)


# 2. SUTAN · GUILD ARCHITECT ROYAL-VELVET MMORPG NPC DIALOG BOX (1200x200)
def render_dialog(mode: str) -> None:
    w, h = 1200, 200
    p = palettes(mode)

    port_src = Image.open(ART_FILES[f"portrait_{mode}"]).convert("RGB")
    port_img = crisp_pixel_resize(port_src, 132, 132, pixel_grid=2)

    slides = [
        ("Welcome, traveler. I'm Sutan Arlie Johan,", "a Backend & Full-Stack Builder from Depok."),
        ("Web Developer Intern at PT Kamiko Cipta", "Solusi, building Laravel & TypeScript apps."),
        ("Check the Quest Board below for live work,", "or summon me via Email & LinkedIn anytime."),
    ]

    base = Image.new("RGB", (w, h), p["velvet"])
    bpx = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        row_c = blend(p["velvet_hi"], p["bg_deep"], t)
        for x in range(w):
            bpx[x, y] = row_c
    draw_rpg_border(base, p, u=3, mid_clasp=False, material="iron")

    np_txt = "SUTAN · GUILD ARCHITECT"
    np_w = measure_3x5(np_txt, scale=3) + 42
    rect(bpx, w, h, 38, 0, np_w, 32, p["frame_out"])
    rect(bpx, w, h, 41, 3, np_w - 6, 26, p["brass"])
    rect(bpx, w, h, 44, 6, np_w - 12, 20, p["bg_deep"])
    rect(bpx, w, h, 41, 3, 6, 6, p["brass_hi"])
    rect(bpx, w, h, 38 + np_w - 9, 3, 6, 6, p["brass_hi"])
    draw_3x5(bpx, w, h, 59, 9, np_txt, p["gold_hi"] if mode == "dark" else p["gold"], scale=3)

    rect(bpx, w, h, 35, 42, 144, 144, p["frame_out"])
    rect(bpx, w, h, 38, 45, 138, 138, p["brass"])
    rect(bpx, w, h, 38, 45, 9, 9, p["brass_hi"])
    rect(bpx, w, h, 167, 45, 9, 9, p["brass_hi"])
    base.paste(port_img, (41, 48))

    frames: list[Image.Image] = []
    durations: list[int] = []

    for s_idx, (line1, line2) in enumerate(slides):
        total = len(line1) + len(line2)
        steps = list(range(6, total, 6)) + [total]

        for ti, shown in enumerate(steps):
            fr = base.copy()
            px = fr.load()
            if shown < total and ti % 2 == 0:
                rect(px, w, h, 38, 45, 138, 3, p["gold_hi"])
                rect(px, w, h, 38, 180, 138, 3, p["gold_hi"])
            if mode == "dark" and ti % 3 == 0:
                draw_pixel_sparkle(px, w, h, 58, 61, 1, p["gold_hi"], p["star"], u=2)

            s1 = line1[:min(shown, len(line1))]
            s2 = line2[:max(0, shown - len(line1))]
            w1 = draw_5x7(px, w, h, 204, 63, s1, p["text"], p["text_sh"], scale=4)
            if s2:
                w2 = draw_5x7(px, w, h, 204, 109, s2, p["text"], p["text_sh"], scale=4)
                if shown < total:
                    rect(px, w, h, 204 + w2 + 8, 109, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])
            elif shown < total:
                rect(px, w, h, 204 + w1 + 8, 63, 10, 28, p["gold_hi"] if mode == "dark" else p["gold"])

            for pip in range(3):
                pxc = 1024 + pip * 24
                rect(px, w, h, pxc, 162, 12, 12, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 3, 165, 6, 6, p["gold_hi"])

            frames.append(fr)
            durations.append(75)

        for hi_i in range(8):
            fr = base.copy()
            px = fr.load()
            if hi_i in (2, 3, 4):
                draw_pixel_sparkle(px, w, h, 156, 139, 1 if hi_i == 3 else 0, p["gold_hi"], p["gold"], u=2)
            if mode == "dark" and hi_i % 2 == 0:
                draw_pixel_sparkle(px, w, h, 152, 63, 1, p["gold_hi"], p["star"], u=2)

            draw_5x7(px, w, h, 204, 63, line1, p["text"], p["text_sh"], scale=4)
            draw_5x7(px, w, h, 204, 109, line2, p["text"], p["text_sh"], scale=4)

            for pip in range(3):
                pxc = 1024 + pip * 24
                rect(px, w, h, pxc, 162, 12, 12, p["gold"] if pip == s_idx else p["frame_lo"])
                if pip == s_idx:
                    rect(px, w, h, pxc + 3, 165, 6, 6, p["gold_hi"])

            cy = 156 + (hi_i % 2) * 4
            tri = ["#######", ".#####.", "..###..", "...#..."]
            draw_sprite(px, w, h, 1118, cy + 3, tri, {"#": p["text_sh"]}, cell=3)
            draw_sprite(px, w, h, 1118, cy, tri, {"#": p["gold_hi"] if (hi_i % 2 == 0) else p["gold"]}, cell=3)

            frames.append(fr)
            durations.append(420)

    save_quantized_apng(frames, OUT_DIR / f"dialog-{mode}.png", durations=durations, colors=192)


# 3. CRAFT ARCHITECTURE: SKY-ARCHIPELAGO WORLD MAP & 3 LEVITATING ISLANDS (1200x500)
def render_architecture(mode: str) -> None:
    w, h = 1200, 500
    p = palettes(mode)
    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12.5)

    islands = [
        extract_floating_island_rgba(ART_FILES["island_data"], (130, 130, 894, 894), (214, 214), pixel_grid=2),
        extract_floating_island_rgba(ART_FILES["island_api"], (130, 116, 894, 880), (214, 214), pixel_grid=2),
        extract_floating_island_rgba(ART_FILES["island_ui"], (130, 120, 894, 884), (214, 214), pixel_grid=2),
    ]

    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    # Sky-Archipelago recessed world-map stage (y=166..398)
    bay_x0, bay_y0, bay_w, bay_h = 38, 166, 1124, 232
    stage_bg = hex_rgb("#111624")
    stage_hi = hex_rgb("#1a2236")
    rect(bpx, w, h, bay_x0 - 3, bay_y0 - 3, bay_w + 6, bay_h + 6, p["frame_out"])
    rect(bpx, w, h, bay_x0, bay_y0, bay_w, bay_h, p["brass"])
    for yy in range(bay_y0 + 3, bay_y0 + bay_h - 3):
        t = (yy - bay_y0) / max(1, bay_h)
        sc = blend(stage_hi, stage_bg, abs(t - 0.45) * 1.4)
        for xx in range(bay_x0 + 3, bay_x0 + bay_w - 3):
            bpx[xx, yy] = sc

    # Cartographic compass rose & subtle star-chart rings inside world map
    grid_c = hex_rgb("#2b3654")
    for yy in range(bay_y0 + 20, bay_y0 + bay_h - 14, 24):
        for xx in range(bay_x0 + 20, bay_x0 + bay_w - 16, 24):
            rect(bpx, w, h, xx, yy, 2, 2, grid_c)
    for rad in (148, 270):
        for deg in range(0, 360, 4):
            r = math.radians(deg)
            gx = int(600 + math.cos(r) * rad)
            gy = int(282 + math.sin(r) * rad * 0.34)
            if bay_x0 + 6 < gx < bay_x0 + bay_w - 6 and bay_y0 + 6 < gy < bay_y0 + bay_h - 6:
                rect(bpx, w, h, gx, gy, 2, 2, grid_c)
    # Miniature cartographic compass rose at top-right of map bay (x=1122, y=200)
    ccx, ccy = 1122, 200
    for d in range(-18, 19, 2):
        rect(bpx, w, h, ccx + d, ccy, 2, 2, hex_rgb("#5a6c94"))
        rect(bpx, w, h, ccx, ccy + d, 2, 2, hex_rgb("#5a6c94"))
    rect(bpx, w, h, ccx - 3, ccy - 3, 6, 6, hex_rgb("#dfa846"))
    draw_3x5(bpx, w, h, ccx - 2, ccy - 28, "N", hex_rgb("#f0b954"), scale=1)

    # Pixel-art display chapter header
    draw_3x5(bpx, w, h, 42, 32, "REALM ARCHITECTURE · WORLD MAP", p["gold"], p["text_sh"], scale=3)
    rmeta = "SKY ARCHIPELAGO · DATA · API · UI"
    draw_3x5(bpx, w, h, 1158 - measure_3x5(rmeta, scale=2), 36, rmeta, p["text_mut"], scale=2)
    rect(bpx, w, h, 42, 54, 1116, 2, p["divider"])
    rect(bpx, w, h, 42, 53, 210, 3, p["brass"])
    rect(bpx, w, h, 252, 53, 8, 3, p["brass_hi"])

    # Crisp beveled pixel-art title
    draw_5x7(bpx, w, h, 42, 68, "From schema to deployed realm.", p["text"], p["text_sh"], scale=4, bevel=p["gold_hi"] if mode == "dark" else None)

    draw_b = ImageDraw.Draw(base)
    draw_b.text((42, 110), "Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.", fill=p["text_sub"], font=font_sub)
    draw_b.text((42, 132), "Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.", fill=p["text_sub"], font=font_sub)

    # Carved RPG Map Scroll Nameplates beneath each floating island (y=408..476)
    centers = (224, 600, 976)
    for lx, title, sub in (
        (centers[0], "DATA & DOMAIN", "PostgreSQL · MySQL · Supabase"),
        (centers[1], "API & AUTOMATION", "Laravel · PHP · REST API · Workflows"),
        (centers[2], "PRODUCT INTERFACE", "TypeScript · Next.js · Tailwind CSS"),
    ):
        bw = 264
        bx = lx - bw // 2
        rect(bpx, w, h, bx, 408, bw, 32, p["frame_out"])
        rect(bpx, w, h, bx + 2, 410, bw - 4, 28, p["brass"])
        rect(bpx, w, h, bx + 4, 412, bw - 8, 24, p["bg_deep"])
        tw = measure_3x5(title, scale=2)
        draw_3x5(bpx, w, h, lx - tw // 2, 419, title, p["gold_hi"] if mode == "dark" else p["gold"], scale=2)
        draw_b.text((lx, 450), sub, fill=p["text_mut"], font=font_mono, anchor="mt")

    draw_rpg_border(base, p, u=3, mid_clasp=True, material="iron")

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi, gold_mid, brass_lo = hex_rgb("#fff2c2"), hex_rgb("#f0b954"), hex_rgb("#875c1d")
    ember, rune = hex_rgb("#e57a52"), hex_rgb("#65e0cc")
    cloud_hi, cloud_lo = hex_rgb("#222d47"), hex_rgb("#182036")

    for f in range(n_frames):
        ang = (f / n_frames) * math.tau
        fr = base.copy()
        px = fr.load()

        # Subtle drifting clouds inside sky-archipelago map
        draw_pixel_cloud(px, w, h, 386 + int(math.sin(ang) * 12), 196, 2, cloud_hi, cloud_lo)
        draw_pixel_cloud(px, w, h, 756 - int(math.sin(ang) * 12), 344, 2, cloud_hi, cloud_lo)

        for x_start in (338, 714):
            y_beam = 280
            rect(px, w, h, x_start, y_beam, 148, 3, hex_rgb("#26304a"))
            for dx in range(6, 142, 14):
                rect(px, w, h, x_start + dx, y_beam, 8, 3, brass_lo)
            for wave_off in (0, 74):
                ox = x_start + ((f * 7 + wave_off) % 142)
                for trail, col in ((0, gold_hi), (-6, gold_mid), (-12, ember), (-18, brass_lo)):
                    tx = ox + trail
                    if x_start <= tx < x_start + 144:
                        sz = 7 if trail == 0 else (5 if trail == -6 else 3)
                        rect(px, w, h, tx, y_beam + 1 - sz // 2, sz, sz, col)
            ax = x_start + 142
            rect(px, w, h, ax, y_beam - 2, 4, 7, gold_mid)
            rect(px, w, h, ax + 4, y_beam, 4, 3, gold_hi)

        for idx, (cx, isl) in enumerate(zip(centers, islands)):
            phase = ang + idx * 2.1
            dy = int(round(math.sin(phase) * 5))
            pulse = math.sin(phase)

            draw_contact_shadow(fr, cx, 376, int(76 - dy * 2.4), int(12 - dy * 0.4), hex_rgb("#04060c"), peak_alpha=0.72, step=3)
            gcol = rune if idx in (0, 2) else gold_mid
            add_radial_glow(fr, cx, 276 + dy, 96, gcol, int(30 + pulse * 10), pixel_step=4)
            fr.paste(isl, (cx - isl.width // 2, 176 + dy), isl)
            px = fr.load()

            if idx == 0:
                add_radial_glow(fr, cx, 252 + dy, 46, gold_mid, int(42 + pulse * 14), pixel_step=3)
                for si in range(3):
                    prog = (f + si * 7) % n_frames
                    rect(px, w, h, cx - 54 + si * 54, 268 + dy - prog * 3, 3, 3, rune if si != 1 else gold_hi)
            elif idx == 1:
                add_radial_glow(fr, cx, 226 + dy, int(54 + pulse * 8), gold_mid, int(68 + pulse * 22), pixel_step=3)
                if f % 4 < 2:
                    draw_pixel_sparkle(px, w, h, cx, 222 + dy, 1, gold_hi, ember, u=2)
                for sx_off in (-58, 58):
                    prog = (f + (0 if sx_off < 0 else 10)) % n_frames
                    rect(px, w, h, cx + sx_off, 250 + dy - prog * 2, 3, 3, hex_rgb("#b0bedb"))
            else:
                add_radial_glow(fr, cx, 270 + dy, int(52 + pulse * 8), rune, int(64 + pulse * 20), pixel_step=3)
                for si in range(3):
                    prog = (f + si * 6) % n_frames
                    rect(px, w, h, cx - 44 + si * 44, 270 + dy - prog * 3, 3, 3, gold_hi if si == 1 else rune)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"architecture-{mode}.png", durations=125, colors=192)


# 4. CARVED-TIMBER TAVERN BOUNTY: MAU'S KITCHEN (1200x420)
def render_maus_kitchen(mode: str) -> None:
    w, h = 1200, 420
    p = palettes(mode)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 17)
    font_domain = load_font(("consolab.ttf", "consola.ttf"), 14)

    kitchen_rgba = extract_floating_island_rgba(
        ART_FILES["maus"], (606, 48, 1316, 728), (336, 322), pixel_grid=2, lo_dist=13.0, hi_dist=32.0,
    )
    kx0, ky0 = 780, 22

    # Warm dark-timber tavern wood backdrop (distinct from flat navy boxes!)
    base = Image.new("RGB", (w, h), p["wood_bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["wood_hi"], p["wood_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    # Recessed obsidian hearth showcase stage on right half (works identically in Dark & Light!)
    wx0, wy0, ww, wh = 706, 18, 466, 384
    rect(bpx, w, h, wx0 - 3, wy0 - 3, ww + 6, wh + 6, p["frame_out"])
    rect(bpx, w, h, wx0, wy0, ww, wh, p["brass"])
    rect(bpx, w, h, wx0 + 3, wy0 + 3, ww - 6, wh - 6, hex_rgb("#111520"))
    add_radial_glow(base, 948, 196, 195, hex_rgb("#ffcb6b"), 34, pixel_step=4)

    # Top-left Live Server badge + domain
    bw = measure_3x5("LIVE SERVER", scale=3) + 42
    rect(bpx, w, h, 44, 38, bw, 33, p["emerald"])
    rect(bpx, w, h, 47, 41, bw - 6, 27, p["emerald_bg"])
    draw_3x5(bpx, w, h, 78, 47, "LIVE SERVER", p["emerald"], scale=3)

    # Beveled Pixel Display Title "Mau's Kitchen"
    draw_5x7(bpx, w, h, 44, 98, "Mau's Kitchen", p["text"], p["text_sh"], scale=7, bevel=p["gold_hi"] if mode == "dark" else None)

    draw_b = ImageDraw.Draw(base)
    draw_b.text((44 + bw + 18, 46), "maukitchen.my.id", fill=p["text_mut"], font=font_domain)
    draw_b.text((44, 178), "Customer menu discovery, structured ordering, and daily", fill=p["text_sub"], font=font_body)
    draw_b.text((44, 204), "kitchen admin operations running live in production.", fill=p["text_sub"], font=font_body)

    tx = 44
    for tag in ("TYPESCRIPT", "OPERATIONS UI", "ORDER FLOW"):
        tw = measure_3x5(tag, scale=3) + 22
        rect(bpx, w, h, tx, 266, tw, 33, p["frame_out"])
        rect(bpx, w, h, tx + 2, 268, tw - 4, 29, p["brass_lo"])
        rect(bpx, w, h, tx + 4, 270, tw - 8, 25, p["tag_bg"])
        draw_3x5(bpx, w, h, tx + 11, 276, tag, p["text"], scale=3)
        tx += tw + 12

    rect(bpx, w, h, 44, 334, 622, 2, p["divider"])
    draw_3x5(bpx, w, h, 44, 354, "FEATURED GUILD BOUNTY · MENU TO KITCHEN TO SERVED", p["gold"], scale=2)

    draw_rpg_border(base, p, u=3, mid_clasp=True, material="wood")

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi, gold_mid, ember, emerald, steam_c = (
        hex_rgb("#fff2c2"), hex_rgb("#f0b954"), hex_rgb("#e57a52"), hex_rgb("#68c992"), hex_rgb("#f2e8ce"),
    )

    for f in range(n_frames):
        ang = (f / n_frames) * math.tau
        pulse = math.sin(ang)
        dy = int(round(math.sin(ang) * 4))

        fr = base.copy()
        draw_contact_shadow(fr, 949, 344, int(124 - dy * 3), int(14 - dy * 0.4), hex_rgb("#05070e"), peak_alpha=0.72, step=3)
        fr.paste(kitchen_rgba, (kx0, ky0 + dy), kitchen_rgba)
        px = fr.load()

        rect(px, w, h, 56, 50, 9, 9, p["gold_hi"] if (f % 8) < 2 else p["emerald"])

        add_radial_glow(fr, kx0 + 111, ky0 + 136 + dy, int(48 + pulse * 8), hex_rgb("#ffcb6b"), int(74 + pulse * 24), pixel_step=3)
        for ei in range(3):
            ey = ky0 + 142 + dy - ((f * 3 + ei * 12) % 32)
            ex = kx0 + 104 + ei * 7 + int(math.sin((f + ei * 3) * 0.7) * 3)
            rect(px, w, h, ex, ey, 3, 3, gold_hi if ei % 2 == 0 else ember)

        for lx, ly in ((kx0 + 92, ky0 + 112), (kx0 + 168, ky0 + 81), (kx0 + 233, ky0 + 108)):
            add_radial_glow(fr, lx, ly + dy, int(26 + pulse * 4), hex_rgb("#ffcb6b"), int(54 + pulse * 16), pixel_step=3)

        for sx0, sy0 in ((kx0 + 215, ky0 + 134), (kx0 + 185, ky0 + 184)):
            for si in range(3):
                prog = (f + si * 7) % n_frames
                sy = sy0 + dy - prog * 2
                sx = sx0 + si * 4 + int(math.sin((f + si * 4) * 0.6) * 3)
                rect(px, w, h, sx, sy, 3, 3, steam_c)

        if f % 6 < 3:
            draw_pixel_sparkle(px, w, h, kx0 + 141, ky0 + 180 + dy, 1 if f % 6 == 1 else 0, gold_hi, gold_mid, u=2)
        if 10 <= f <= 15:
            draw_pixel_sparkle(px, w, h, kx0 + 202, ky0 + 198 + dy - (f - 10) * 2, 1 if f in (12, 13) else 0, gold_hi, gold_mid, u=2)

        act = (f // 7) % 3
        for st_i, (sx, lbl, scol) in enumerate(((744, "MENU", hex_rgb("#68789c")), (882, "QUEUE", ember), (1020, "SERVED", emerald))):
            is_a = (st_i == act)
            rect(px, w, h, sx, 358, 114, 30, hex_rgb("#06080e"))
            rect(px, w, h, sx + 3, 361, 108, 24, hex_rgb("#dfa846") if is_a else hex_rgb("#26304a"))
            rect(px, w, h, sx + 6, 364, 102, 18, hex_rgb("#0d111b"))
            rect(px, w, h, sx + 51, 354, 12, 4, gold_hi if is_a else scol)
            lw = measure_3x5(lbl, scale=2)
            draw_3x5(px, w, h, sx + 57 - lw // 2, 368, lbl, gold_hi if is_a else hex_rgb("#c4bba7"), scale=2)
        for ax in (860, 998):
            rect(px, w, h, ax, 372, 20, 3, hex_rgb("#875c1d"))
            rect(px, w, h, ax + ((f * 2) % 16), 372, 5, 3, gold_hi)

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-maus-kitchen-{mode}.png", durations=125, colors=192)


# 5 & 6. RIVETED QUEST TOME CARDS: SKILL PATH AI (684x326) & SOLAR SYSTEM AR (498x326)
def render_skill_path(mode: str) -> None:
    w, h = 684, 326
    p = palettes(mode)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 15)

    art = crisp_pixel_resize(Image.open(ART_FILES["skill"]).convert("RGB"), 272, 272, pixel_grid=2)
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    rect(bpx, w, h, 383, 19, 286, 286, p["frame_out"])
    rect(bpx, w, h, 386, 22, 280, 280, p["brass"])
    rect(bpx, w, h, 389, 25, 274, 274, p["frame_in"])
    rect(bpx, w, h, 386, 22, 9, 9, p["brass_hi"])
    base.paste(art, (390, 26))

    # Quest ribbon pill
    rect(bpx, w, h, 34, 30, 176, 26, p["brass"])
    rect(bpx, w, h, 36, 32, 172, 22, p["bg_deep"])
    draw_3x5(bpx, w, h, 46, 38, "QUEST · 3 STARS", p["gold_hi"] if mode == "dark" else p["gold"], scale=2)

    # Beveled Pixel Display Title
    draw_5x7(bpx, w, h, 34, 72, "Skill Path AI", p["text"], p["text_sh"], scale=4, bevel=p["gold_hi"] if mode == "dark" else None)

    tx = 34
    for tag in ("TYPESCRIPT", "CAREER ENGINE"):
        tw = measure_3x5(tag, scale=2) + 18
        rect(bpx, w, h, tx, 206, tw, 28, p["tag_bd"])
        rect(bpx, w, h, tx + 2, 208, tw - 4, 24, p["tag_bg"])
        draw_3x5(bpx, w, h, tx + 9, 215, tag, p["text"], scale=2)
        tx += tw + 10

    # Tactile MMORPG quest action footer pill
    rect(bpx, w, h, 34, 258, 224, 34, p["frame_out"])
    rect(bpx, w, h, 36, 260, 220, 30, p["brass_lo"])
    rect(bpx, w, h, 38, 262, 216, 26, p["bg_deep"])
    draw_3x5(bpx, w, h, 50, 270, "> INSPECT QUEST", p["ember"], scale=2)

    draw = ImageDraw.Draw(base)
    draw.text((34, 118), "Turns an existing developer profile into", fill=p["text_sub"], font=font_body)
    draw.text((34, 141), "a structured skill roadmap, portfolio guide,", fill=p["text_sub"], font=font_body)
    draw.text((34, 164), "and clear career direction.", fill=p["text_sub"], font=font_body)
    draw_rpg_border(base, p, u=3, mid_clasp=False, material="iron")

    frames: list[Image.Image] = []
    n_frames = 20
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        add_radial_glow(fr, 594, 96, int(54 + pulse * 10), p["lantern_glow"], int(74 + pulse * 26), pixel_step=3)
        for sx, sy, ph in ((562, 76, 0), (622, 88, 4), (576, 126, 8), (434, 64, 12), (496, 56, 16)):
            if (f // 2 + ph) % 5 == 0:
                draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["gold"], u=2)
        for mi in range(5):
            prog = (f + mi * 4) % n_frames
            mx = 414 + mi * 44 + int(math.sin((f + mi) * 0.7) * 5)
            my = 264 - prog * 7
            if 36 < my < 288:
                rect(px, w, h, mx, my, 3, 3, p["gold_hi"])
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-skill-path-{mode}.png", durations=125, colors=192)


def render_solar_ar(mode: str) -> None:
    w, h = 498, 326
    p = palettes(mode)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 14.5)

    art = crisp_pixel_resize(Image.open(ART_FILES["solar"]).convert("RGB"), 226, 226, pixel_grid=2)
    base = Image.new("RGB", (w, h), p["bg"])
    bpx = base.load()
    for y in range(h):
        rc = blend(p["bg_hi"], p["bg_deep"], y / max(1, h - 1))
        for x in range(w):
            bpx[x, y] = rc

    rect(bpx, w, h, 247, 45, 242, 242, p["frame_out"])
    rect(bpx, w, h, 250, 48, 236, 236, p["brass"])
    rect(bpx, w, h, 253, 51, 230, 230, p["frame_in"])
    rect(bpx, w, h, 250, 48, 9, 9, p["brass_hi"])
    base.paste(art, (255, 53))

    rect(bpx, w, h, 28, 30, 152, 26, p["brass"])
    rect(bpx, w, h, 30, 32, 148, 22, p["bg_deep"])
    draw_3x5(bpx, w, h, 40, 38, "WEBAR · AR.JS", p["gold_hi"] if mode == "dark" else p["gold"], scale=2)

    draw_5x7(bpx, w, h, 28, 70, "Solar", p["text"], p["text_sh"], scale=4, bevel=p["gold_hi"] if mode == "dark" else None)
    draw_5x7(bpx, w, h, 28, 102, "System AR", p["gold"] if mode == "dark" else p["text"], p["text_sh"], scale=3)

    tw = measure_3x5("TYPESCRIPT", scale=2) + 18
    rect(bpx, w, h, 28, 210, tw, 28, p["tag_bd"])
    rect(bpx, w, h, 30, 212, tw - 4, 24, p["tag_bg"])
    draw_3x5(bpx, w, h, 37, 219, "TYPESCRIPT", p["text"], scale=2)

    rect(bpx, w, h, 28, 258, 198, 34, p["frame_out"])
    rect(bpx, w, h, 30, 260, 194, 30, p["brass_lo"])
    rect(bpx, w, h, 32, 262, 190, 26, p["bg_deep"])
    draw_3x5(bpx, w, h, 42, 270, "> INSPECT QUEST", p["ember"], scale=2)

    draw = ImageDraw.Draw(base)
    draw.text((28, 136), "Browser learning tool", fill=p["text_sub"], font=font_body)
    draw.text((28, 158), "uniting product UI with", fill=p["text_sub"], font=font_body)
    draw.text((28, 180), "3D augmented reality.", fill=p["text_sub"], font=font_body)
    draw_rpg_border(base, p, u=3, mid_clasp=False, material="iron")

    frames: list[Image.Image] = []
    n_frames = 20
    cx, cy = 368, 166
    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)
        add_radial_glow(fr, cx, cy, int(46 + pulse * 8), p["ember"], int(48 + pulse * 18), pixel_step=3)

        ang1 = (f / n_frames) * math.tau
        mx1 = int(cx + math.cos(ang1) * 90)
        my1 = int(cy + math.sin(ang1) * 38 - math.cos(ang1) * 18)
        in_front = math.sin(ang1) >= -0.15
        if 258 < mx1 < 476 and 56 < my1 < 276 and (in_front or math.hypot(mx1 - cx, my1 - cy) > 46):
            r_sz = 10 if in_front else 6
            rect(px, w, h, mx1 - r_sz // 2, my1 - r_sz // 2, r_sz, r_sz, p["glow_rune"] if in_front else p["steel_2"])
            rect(px, w, h, mx1 - 2, my1 - 2, 4, 4, p["star"] if in_front else p["glow_rune"])

        ang2 = -(f / n_frames) * math.tau + 1.5
        mx2 = int(cx + math.cos(ang2) * 66)
        my2 = int(cy + math.sin(ang2) * 74)
        in_front2 = math.sin(ang2) >= 0.0
        if 258 < mx2 < 476 and 56 < my2 < 276 and (in_front2 or math.hypot(mx2 - cx, my2 - cy) > 46):
            rect(px, w, h, mx2 - 3, my2 - 3, 6, 6, p["gold_hi"] if in_front2 else p["brass"])

        for sx, sy, ph in ((272, 74, 0), (460, 80, 4), (276, 254, 8), (456, 250, 12)):
            if (f // 2 + ph) % 4 == 0:
                draw_pixel_sparkle(px, w, h, sx, sy, 1, p["gold_hi"], p["glow_rune"], u=2)
        if 6 <= f <= 12:
            k = f - 6
            sx, sy = 272 + k * 24, 70 + k * 8
            if sx < 474:
                rect(px, w, h, sx, sy, 3, 3, p["gold_hi"])
                rect(px, w, h, sx - 4, sy - 1, 3, 2, p["glow_rune"])
        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"project-solar-ar-{mode}.png", durations=125, colors=192)


# 7-9. ROW 3: FULL HD-2D 3D ISOMETRIC FLOATING ISLAND QUEST CARDS (384x364)
def render_row3_cards(mode: str) -> None:
    w, h = 384, 364
    p = palettes(mode)
    font_body = load_font(("segoeui.ttf", "arial.ttf"), 13.5)

    specs = [
        ("project-press-release", "quest_press", "Press Release", "Generator",
         ("Turns structured 5W+1H field notes", "into consistent press release drafts."),
         ["TYPESCRIPT"], "press"),
        ("project-fresh-fish", "quest_fish", "Fresh Fish", "E-Commerce",
         ("Online storefront and order workflow", "built with Laravel, Blade, and MySQL."),
         ["LARAVEL", "MYSQL", "BLADE"], "fish"),
        ("project-hmti", "quest_hmti", "HMTI", "Margonda",
         ("Public website for the Informatics", "Student Association, UBSI Margonda."),
         ["TYPESCRIPT"], "hmti"),
    ]

    gold_hi, gold_mid, ember, rune = hex_rgb("#fff2c2"), hex_rgb("#f0b954"), hex_rgb("#e57a52"), hex_rgb("#65e0cc")

    for card_idx, (slug, art_key, t1, t2, lines, tags, kind) in enumerate(specs):
        # Extract matching HD-2D 3D isometric quest island cleanly (150x150 fits 164px stage with float room!)
        isl = extract_floating_island_rgba(ART_FILES[art_key], (116, 116, 908, 908), (154, 154), pixel_grid=2)

        base = Image.new("RGB", (w, h), p["bg"])
        bpx = base.load()
        for yy in range(h):
            rc = blend(p["bg_hi"], p["bg_deep"], yy / max(1, h - 1))
            for xx in range(w):
                bpx[xx, yy] = rc

        # Upper Recessed HD-2D 3D Isometric Diorama Stage (x=18..366, y=18..184)
        sx0, sy0, sw, sh = 18, 18, 348, 166
        rect(bpx, w, h, sx0 - 3, sy0 - 3, sw + 6, sh + 6, p["frame_out"])
        rect(bpx, w, h, sx0, sy0, sw, sh, p["brass"])
        rect(bpx, w, h, sx0 + 3, sy0 + 3, sw - 6, sh - 6, hex_rgb("#121622"))
        # Subtle astral grid inside diorama stage
        for gy in range(sy0 + 18, sy0 + sh - 12, 22):
            for gx in range(sx0 + 18, sx0 + sw - 12, 22):
                rect(bpx, w, h, gx, gy, 2, 2, hex_rgb("#26304a"))

        # Beveled Pixel Display Quest Title (2 crisp lines max)
        draw_5x7(bpx, w, h, 24, 198, t1, p["text"], p["text_sh"], scale=3, bevel=p["gold_hi"] if mode == "dark" else None)
        draw_5x7(bpx, w, h, 24, 222, t2, p["gold"] if mode == "dark" else p["text"], p["text_sh"], scale=3)

        # Riveted tech tags
        tx = 24
        for tg in tags:
            tw = measure_3x5(tg, scale=2) + 14
            rect(bpx, w, h, tx, 286, tw, 24, p["tag_bd"])
            rect(bpx, w, h, tx + 2, 288, tw - 4, 20, p["tag_bg"])
            draw_3x5(bpx, w, h, tx + 7, 293, tg, p["text"], scale=2)
            tx += tw + 8

        # Bottom MMORPG quest action strip
        rect(bpx, w, h, 24, 320, 336, 26, p["frame_out"])
        rect(bpx, w, h, 26, 322, 332, 22, p["bg_deep"])
        draw_3x5(bpx, w, h, 36, 328, "> INSPECT QUEST", p["ember"], scale=2)
        draw_3x5(bpx, w, h, 314, 328, "REPO", p["text_mut"], scale=2)

        draw_b = ImageDraw.Draw(base)
        draw_b.text((24, 248), lines[0], fill=p["text_sub"], font=font_body)
        draw_b.text((24, 265), lines[1], fill=p["text_sub"], font=font_body)
        draw_rpg_border(base, p, u=3, mid_clasp=False, material="iron")

        frames: list[Image.Image] = []
        n_frames = 20
        cx_isl = w // 2
        for f in range(n_frames):
            ang = (f / n_frames) * math.tau + card_idx * 1.9
            pulse = math.sin(ang)
            dy = int(round(math.sin(ang) * 4))

            fr = base.copy()
            # Breathing contact shadow beneath floating 3D quest island
            draw_contact_shadow(fr, cx_isl, 170, int(56 - dy * 2), int(8 - dy * 0.3), hex_rgb("#04060c"), peak_alpha=0.72, step=2)
            gcol = gold_mid if kind == "press" else (rune if kind == "fish" else ember)
            add_radial_glow(fr, cx_isl, 100 + dy, 68, gcol, int(30 + pulse * 10), pixel_step=3)
            fr.paste(isl, (cx_isl - isl.width // 2, 24 + dy), isl)
            px = fr.load()

            if kind == "press":
                # Hovering golden feather quill sparkle + banker's lantern glow
                add_radial_glow(fr, cx_isl + 10, 62 + dy, int(26 + pulse * 5), gold_mid, int(62 + pulse * 20), pixel_step=3)
                if f % 4 < 2:
                    draw_pixel_sparkle(px, w, h, cx_isl - 12, 66 + dy, 1, gold_hi, gold_mid, u=2)
                for mi in range(3):
                    prog = (f + mi * 7) % n_frames
                    rect(px, w, h, cx_isl - 18 + mi * 18, 86 + dy - prog * 2, 3, 3, gold_hi)
            elif kind == "fish":
                # Harbor lantern warm flicker + shimmering turquoise voxel water highlights
                add_radial_glow(fr, cx_isl - 16, 84 + dy, int(24 + pulse * 4), gold_mid, int(58 + pulse * 18), pixel_step=3)
                for wi in range(4):
                    wx = cx_isl - 24 + ((f * 3 + wi * 17) % 66)
                    wy = 122 + dy + (wi % 2) * 8
                    rect(px, w, h, wx, wy, 4, 2, rune if wi % 2 == 0 else hex_rgb("#d6fff8"))
                if f % 5 < 2:
                    draw_pixel_sparkle(px, w, h, cx_isl - 10, 96 + dy, 1, hex_rgb("#ffffff"), rune, u=2)
            else:
                # Twin crackling flame braziers + glowing turquoise crystal beacon
                add_radial_glow(fr, cx_isl - 20, 74 + dy, int(22 + pulse * 4), ember, int(66 + pulse * 20), pixel_step=3)
                add_radial_glow(fr, cx_isl + 36, 94 + dy, int(22 + pulse * 4), ember, int(66 + pulse * 20), pixel_step=3)
                add_radial_glow(fr, cx_isl, 114 + dy, int(24 + pulse * 5), rune, int(64 + pulse * 20), pixel_step=3)
                for ei in range(3):
                    prog = (f + ei * 7) % n_frames
                    rect(px, w, h, cx_isl - 22 + ei * 28, 80 + dy - prog * 2, 3, 3, gold_hi if ei != 1 else rune)

            frames.append(fr)

        save_quantized_apng(frames, OUT_DIR / f"{slug}-{mode}.png", durations=125, colors=192)


# 10. PHYSICAL LEATHER-BOUND OPEN MMORPG GRIMOIRE & 3D ISOMETRIC CRYSTAL PILLARS (1200x404)
def draw_iso_pillar(
    draw: ImageDraw.ImageDraw, cx: int, base_y: int, height: int, half_w: int, half_d: int,
    top_c: tuple[int, int, int], left_c: tuple[int, int, int], right_c: tuple[int, int, int],
    outline: tuple[int, int, int], cap_hi: tuple[int, int, int],
) -> None:
    ty = base_y - height
    shadow = [(cx, base_y + half_d + 4), (cx + half_w + 5, base_y + 2), (cx, base_y - half_d + 2), (cx - half_w - 5, base_y + 2)]
    draw.polygon(shadow, fill=outline)
    left_poly = [(cx - half_w, ty), (cx, ty + half_d), (cx, base_y + half_d), (cx - half_w, base_y)]
    right_poly = [(cx, ty + half_d), (cx + half_w, ty), (cx + half_w, base_y), (cx, base_y + half_d)]
    top_poly = [(cx, ty - half_d), (cx + half_w, ty), (cx, ty + half_d), (cx - half_w, ty)]
    draw.polygon(left_poly, fill=left_c, outline=outline)
    draw.polygon(right_poly, fill=right_c, outline=outline)
    draw.polygon(top_poly, fill=top_c, outline=outline)
    inner_top = [(cx, ty - half_d + 4), (cx + half_w - 5, ty), (cx, ty + half_d - 4), (cx - half_w + 5, ty)]
    draw.polygon(inner_top, fill=cap_hi)
    draw.line([(cx, ty + half_d), (cx, base_y + half_d)], fill=cap_hi, width=2)


def render_stack_monument(mode: str) -> None:
    w, h = 1200, 404
    p = palettes(mode)
    font_item = load_font(("georgiab.ttf", "georgia.ttf"), 18)
    font_mono = load_font(("consola.ttf", "cour.ttf"), 12.5)
    font_mono_b = load_font(("consolab.ttf", "consola.ttf"), 13)
    font_foot = load_font(("consola.ttf", "cour.ttf"), 11)

    base = Image.new("RGB", (w, h), p["wood_1"])
    bpx = base.load()

    # Physical stacked parchment page edges on left & right of open leather spellbook!
    for layer in range(3):
        off = 12 + layer * 4
        col = p["page_edge"] if layer % 2 == 0 else p["wood_2"]
        rect(bpx, w, h, off, 14 + layer * 2, w - 2 * off, h - 28 - layer * 4, col)

    # Twin open grimoire pages shading softly into center leather spine (x=24..594 & 606..1176)
    for x in range(24, 594):
        t = (x - 24) / 570.0
        col = blend(p["bg_hi"], p["bg_deep"], (t ** 2.4) * 0.85)
        for y in range(20, h - 20):
            bpx[x, y] = col
    for x in range(606, w - 24):
        t = (x - 606) / 570.0
        col = blend(p["bg_deep"], p["bg_hi"], min(1.0, (t ** 0.45) * 0.92))
        for y in range(20, h - 20):
            bpx[x, y] = col

    dot_c = blend(p["bg"], p["frame_hi"], 0.25)
    for y in range(32, h - 26, 28):
        for x in range(34, w - 34, 28):
            if abs(x - 600) > 16:
                rect(bpx, w, h, x, y, 2, 2, dot_c)

    # Leather & brass center book spine + hanging crimson-gold forked bookmark ribbon
    rect(bpx, w, h, 592, 14, 16, h - 28, p["frame_in"])
    rect(bpx, w, h, 596, 14, 8, h - 28, p["wood_2"])
    rect(bpx, w, h, 599, 14, 2, h - 28, p["brass_lo"])
    rect(bpx, w, h, 592, 14, 16, 48, p["crimson_dk"])
    rect(bpx, w, h, 594, 14, 12, 44, p["crimson"])
    rect(bpx, w, h, 599, 14, 2, 40, p["brass_hi"])
    rect(bpx, w, h, 592, 62, 5, 8, p["crimson"])
    rect(bpx, w, h, 603, 62, 5, 8, p["crimson"])

    # Left Recessed 3D Isometric Crystal Monument Stage (x=44..574, y=78..342)
    sx0, sy0, sw, sh = 44, 78, 530, 262
    rect(bpx, w, h, sx0 - 3, sy0 - 3, sw + 6, sh + 6, p["frame_out"])
    rect(bpx, w, h, sx0, sy0, sw, sh, p["brass"])
    rect(bpx, w, h, sx0 + 3, sy0 + 3, sw - 6, sh - 6, hex_rgb("#101420"))

    draw_b = ImageDraw.Draw(base)
    deck_poly = [(sx0 + 18, 288), (sx0 + sw - 18, 288), (sx0 + sw - 46, 316), (sx0 + 46, 316)]
    draw_b.polygon(deck_poly, fill=hex_rgb("#182034"), outline=hex_rgb("#354161"))
    for gx in range(sx0 + 68, sx0 + sw - 40, 68):
        draw_b.line([(gx, 288), (gx - 12, 316)], fill=hex_rgb("#26314c"), width=1)
    draw_b.line([(sx0 + 32, 302), (sx0 + sw - 32, 302)], fill=hex_rgb("#26314c"), width=1)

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
        px_c = sx0 + 52 + idx * 71
        bh = 22 + int((count / 9.0) * 144)
        base_y = 296
        draw_iso_pillar(draw_b, px_c, base_y, bh, half_w=20, half_d=9, top_c=top_c, left_c=left_c, right_c=right_c, outline=hex_rgb("#07090f"), cap_hi=cap_hi)
        draw_b.text((px_c, 318), code, fill=hex_rgb("#c4bba7"), font=font_mono_b, anchor="mt")
        pillar_coords.append((px_c, base_y - bh, code, count))

    # Crisp Pixel Display Book Chapter Headings
    draw_5x7(bpx, w, h, 44, 40, "Language Spires", p["text"], p["text_sh"], scale=3, bevel=p["gold_hi"] if mode == "dark" else None)
    draw_b.text((572, 46), "20 original repos (22 public)", fill=p["text_mut"], font=font_mono, anchor="rt")
    draw_b.text((44, 356), "Source: github.com/Sutannn13 public original repositories · Verified Dec 2026", fill=p["text_mut"], font=font_foot)

    draw_5x7(bpx, w, h, 632, 40, "Working Grimoire", p["text"], p["text_sh"], scale=3, bevel=p["gold_hi"] if mode == "dark" else None)
    draw_b.text((1154, 46), "Equipped tools", fill=p["ember"], font=font_mono, anchor="rt")

    # Right page: 4 bespoke 8x8 pixel skill icons + CV-synced stack categories
    icon_pal = {"0": p["frame_out"], "g": p["brass"], "H": p["brass_hi"], "r": p["ember"], "T": p["glow_rune"], "s": p["steel_2"], "p": p["page"]}
    skill_icons = [
        ["..0000..", ".0rrrr0.", "0rHHHHr0", "0rrrrrr0", ".0gggg0.", "..0gg0..", ".00gg00.", "00000000"],
        ["...00...", "..0HH0..", ".0HggH0.", "0HggggH0", ".0HggH0.", "..0gg0..", "...00...", "........"],
        [".00..00.", "0TT00TT0", ".0TTTT0.", "00THHT00", "00THHT00", ".0TTTT0.", "0TT00TT0", ".00..00."],
        ["...00...", "..0ss0..", ".0sHHs0.", "0sHppHs0", ".0sHHs0.", "..0ss0..", "...00...", "........"],
    ]
    stacks = [
        ("Backend systems", "Laravel 12 · PHP · REST API · PostgreSQL · MySQL"),
        ("Product interface", "TypeScript · React · Next.js · Tailwind CSS"),
        ("Workflow & ops", "Git · GitHub Actions · Laravel Reverb · Postman"),
        ("Extending next", "Supabase · Realtime systems · Automated testing"),
    ]
    for idx, ((title, items), spr) in enumerate(zip(stacks, skill_icons)):
        ry = 98 + idx * 70
        # Recessed pixel skill icon socket
        rect(bpx, w, h, 632, ry - 4, 42, 42, p["frame_out"])
        rect(bpx, w, h, 634, ry - 2, 38, 38, p["brass"])
        rect(bpx, w, h, 636, ry, 34, 34, p["bg_deep"])
        draw_sprite(bpx, w, h, 641, ry + 5, spr, icon_pal, cell=3)
        draw_b.text((688, ry - 4), title, fill=p["text"], font=font_item)
        draw_b.text((688, ry + 20), items, fill=p["text_sub"], font=font_mono)
        if idx < len(stacks) - 1:
            rect(bpx, w, h, 632, ry + 50, 522, 1, p["divider"])

    draw_rpg_border(base, p, u=3, mid_clasp=True, material="wood")

    frames: list[Image.Image] = []
    n_frames = 20
    gold_hi, gold_mid, rune = hex_rgb("#fff2c2"), hex_rgb("#f0b954"), hex_rgb("#65e0cc")

    for f in range(n_frames):
        fr = base.copy()
        px = fr.load()
        pulse = math.sin((f / n_frames) * math.tau)

        ts_x, ts_y, _, _ = pillar_coords[0]
        js_x, js_y, _, _ = pillar_coords[1]
        py_x, py_y, _, _ = pillar_coords[2]
        add_radial_glow(fr, ts_x, ts_y - 4, int(34 + pulse * 7), hex_rgb("#ffcb6b"), int(64 + pulse * 20), pixel_step=3)
        add_radial_glow(fr, js_x, js_y - 4, int(26 + pulse * 5), hex_rgb("#ffcb6b"), int(46 + pulse * 16), pixel_step=3)

        for mi, (mx0, my0, col) in enumerate(((ts_x, ts_y, gold_hi), (js_x, js_y, gold_mid), (py_x, py_y, rune))):
            prog = (f + mi * 7) % n_frames
            my = my0 - 8 - prog * 3
            mx = mx0 + int(math.sin((f + mi * 4) * 0.65) * 6)
            if 86 < my < 288:
                rect(px, w, h, mx, my, 3, 3, col)

        if f % 6 < 2:
            draw_pixel_sparkle(px, w, h, ts_x + 22, ts_y - 8, 1, gold_hi, gold_mid, u=2)
        if (f + 3) % 6 < 2:
            draw_pixel_sparkle(px, w, h, js_x + 20, js_y - 6, 1, gold_hi, rune, u=2)

        draw_f = ImageDraw.Draw(fr)
        for px_c, top_y, _, count in pillar_coords:
            draw_f.text((px_c, top_y - 28), str(count), fill=hex_rgb("#f5eedc"), font=font_mono_b, anchor="mt")

        frames.append(fr)

    save_quantized_apng(frames, OUT_DIR / f"stack-monument-{mode}.png", durations=125, colors=192)


# 11. GRAND MMORPG CASTLE BALCONY HORIZON FOOTER (1200x374)
def build_footer_base(mode: str) -> Image.Image:
    w, h = 1200, 374
    p = palettes(mode)
    src = Image.open(ART_FILES[f"footer_{mode}"]).convert("RGB")
    full = crisp_pixel_resize(src, w, 670, pixel_grid=2)

    base = Image.new("RGB", (w, h))
    top_sky = full.crop((0, 0, w, 144))
    bot_scene = full.crop((0, 670 - 262, w, 670))
    base.paste(top_sky, (0, 0))
    base.paste(bot_scene, (0, h - 262))

    tpx = top_sky.load()
    bpx = base.load()
    for y in range(112, 144):
        a = (y - 112) / 32.0
        for x in range(w):
            bpx[x, y] = blend(tpx[x, y], bpx[x, y], a)

    scrim = hex_rgb("#0d1221") if mode == "dark" else hex_rgb("#f7f1e3")
    for y in range(16, 174):
        wy = max(0.0, 1.0 - abs((y - 94) / 80.0)) ** 0.7
        for x in range(120, 1080):
            wx = max(0.0, 1.0 - abs((x - 600) / 480.0)) ** 0.6
            a = wx * wy * (0.48 if mode == "dark" else 0.62)
            if a > 0.01:
                bpx[x, y] = blend(bpx[x, y], scrim, a)

    # Centered beveled pixel-art motto banner
    motto = "Observe · Design · Ship"
    mw = measure_5x7(motto, scale=4)
    draw_5x7(bpx, w, h, 600 - mw // 2, 32, motto, p["text"], p["text_sh"], scale=4, bevel=p["gold_hi"] if mode == "dark" else None)

    font_sub = load_font(("segoeui.ttf", "arial.ttf"), 15.5)
    font_meta = load_font(("consolab.ttf", "consola.ttf"), 12.5)
    draw = ImageDraw.Draw(base)
    draw.text((600, 82), "Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.", fill=p["text_sub"], font=font_sub, anchor="mt")
    draw.text((600, 114), "Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com", fill=p["gold"] if mode == "dark" else p["text_mut"], font=font_meta, anchor="mt")

    draw_rpg_border(base, p, u=3, mid_clasp=True, material="gold")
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

        add_radial_glow(fr, 320, 234, int(76 + pulse * 12), p["lantern_glow"], int(78 + pulse * 26) if mode == "dark" else int(44 + pulse * 18), pixel_step=3)
        for ei in range(5):
            prog = (f + ei * 4) % n_frames
            ey = 226 - prog * 3
            ex = 304 + ei * 8 + int(math.sin((f + ei * 3) * 0.7) * 5)
            if ey > 146:
                rect(px, w, h, ex, ey, 3, 3, p["gold_hi"] if ei % 2 == 0 else p["ember"])

        if f % 4 < 3:
            rect(px, w, h, 766, 254, 3, 3, p["gold_hi"])
            rect(px, w, h, 774, 262, 3, 3, p["gold"])

        for fx0, fy0, ph in ((190, 210, 0), (412, 198, 3), (586, 276, 6), (674, 286, 10), (924, 212, 14), (1092, 196, 17)):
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
            draw_pixel_sparkle(px, w, h, 1016, 192 - k * 2, 1 if k in (2, 3, 4) else 0, p["gold_hi"], p["gold"], u=2)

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
