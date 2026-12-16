#!/usr/bin/env python3
"""Generate 24 authentic Pixel MMORPG diegetic SVGs into assets/rpg-v5/.

Eliminates uniform 'card soup' by giving each UI region its own tactile RPG physical material:
  - 4-Slot MMORPG Action Hotbar with [1]-[4] keybind sockets & glossy beveled relic slots
  - Carved-Iron & Gilded Crest Chapter Banners using crisp SVG pixel-bitmap display titles
  - Forged-Gold Primary vs Carved-Iron Secondary Wide Quest/Summon Action Plaques
  - Mahogany & Brass Guild Trophy Cabinet with velvet-lined achievement alcoves & ribbon badges
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "rpg-v5"

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Crisp 5x7 pixel display font rendered as vector crispEdges rects so RPG headers never fall back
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
    "y": [".....", ".....", "#...#", "#...#", ".####", "....#", ".###."],
    "&": [".##..", "#..#.", ".##..", "#.#.#", "#..#.", "#..#.", ".##.#"],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def theme(mode: str) -> dict[str, str]:
    if mode == "dark":
        return {
            "mode": "dark",
            "bg": "#141824",
            "bg_hi": "#1e2538",
            "bg_deep": "#0c101a",
            "bg_shell": "#101420",
            "wood_bg": "#1c1514",
            "wood_hi": "#2a1e1a",
            "wood_deep": "#120d0c",
            "velvet": "#1a1829",
            "velvet_hi": "#242138",
            "frame_out": "#06080e",
            "frame_hi": "#5c6b8e",
            "frame_mid": "#35405c",
            "frame_lo": "#20273b",
            "frame_in": "#090c14",
            "inner_hi": "#34405e",
            "inner_lo": "#0b0e17",
            "brass_hi": "#fff2bd",
            "brass": "#dfa846",
            "brass_lo": "#8a5e1c",
            "text": "#f5eedc",
            "sub": "#c4bba7",
            "mut": "#9e9686",
            "text_sh": "#06080e",
            "gold": "#f0b954",
            "gold_hi": "#fff3c4",
            "ember": "#e57a52",
            "emerald": "#68c992",
            "emerald_bg": "#132921",
            "primary_hi": "#2e2416",
            "primary_lo": "#1a140d",
            "divider": "#2c3650",
            "wood_0": "#211310",
            "wood_1": "#3b2318",
            "wood_2": "#613924",
            "wood_3": "#9e663d",
            "steel_0": "#1f2638",
            "steel_1": "#3b4763",
            "steel_2": "#68789c",
            "steel_3": "#b0bedb",
            "page": "#f2e8ce",
            "crimson": "#c9533e",
            "crimson_dk": "#7a2c20",
            "teal": "#53b8a8",
            "grid_dot": "#3a4666",
            "pill_bg": "#1a2133",
        }
    return {
        "mode": "light",
        "bg": "#f6efe0",
        "bg_hi": "#fcf7ec",
        "bg_deep": "#ebe1cc",
        "bg_shell": "#efe6d3",
        "wood_bg": "#efe4cf",
        "wood_hi": "#f7efe0",
        "wood_deep": "#e2d3b8",
        "velvet": "#f5ecda",
        "velvet_hi": "#fbf5e8",
        "frame_out": "#4a331d",
        "frame_hi": "#b58e60",
        "frame_mid": "#8c6840",
        "frame_lo": "#694a2b",
        "frame_in": "#3d2916",
        "inner_hi": "#fffdf7",
        "inner_lo": "#d6c5a7",
        "brass_hi": "#fae298",
        "brass": "#c48a2b",
        "brass_lo": "#784e14",
        "text": "#1b1611",
        "sub": "#473c30",
        "mut": "#615344",
        "text_sh": "#dfd2b8",
        "gold": "#8c5611",
        "gold_hi": "#c78524",
        "ember": "#ad3f18",
        "emerald": "#1c6940",
        "emerald_bg": "#dfede3",
        "primary_hi": "#f8ebd0",
        "primary_lo": "#ebd8b3",
        "divider": "#d4c4a8",
        "wood_0": "#362014",
        "wood_1": "#543421",
        "wood_2": "#784d30",
        "wood_3": "#b37c4d",
        "steel_0": "#3d4659",
        "steel_1": "#5e6a82",
        "steel_2": "#8694b0",
        "steel_3": "#c4cedf",
        "page": "#fffaf0",
        "crimson": "#b53f2a",
        "crimson_dk": "#7d2618",
        "teal": "#227a6e",
        "grid_dot": "#c2b193",
        "pill_bg": "#e8ddc6",
    }


def svg_wrap(w: int, h: int, title: str, style: str, defs: str, body: str) -> str:
    dblock = f"  <defs>\n{defs}\n  </defs>\n" if defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"{dblock}"
        f"  <style>\n"
        f"{style}\n"
        f"    @media (prefers-reduced-motion: reduce) {{\n"
        f"      *, *::before, *::after {{ animation: none !important; transition: none !important; }}\n"
        f"    }}\n"
        f"  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def svg_pixel_text(text: str, x0: int, y0: int, cell: int, fill: str, shadow: str, bevel: str | None = None) -> str:
    """Render crisp beveled pixel-art display lettering directly as SVG crispEdges rects."""
    out = ['  <g shape-rendering="crispEdges">']
    cx = x0
    for ch in text:
        g = FONT_5X7.get(ch, FONT_5X7[" "])
        gw = len(g[0])
        for ry, row in enumerate(g):
            for rx, bit in enumerate(row):
                if bit != "#":
                    continue
                tx, ty = cx + rx * cell, y0 + ry * cell
                out.append(f'    <rect x="{tx + cell}" y="{ty + cell}" width="{cell}" height="{cell}" fill="{shadow}"/>')
                if bevel and ry == 0:
                    out.append(f'    <rect x="{tx}" y="{ty}" width="{cell}" height="{max(1, cell // 2)}" fill="{bevel}"/>')
                    if cell > 1:
                        out.append(f'    <rect x="{tx}" y="{ty + cell // 2}" width="{cell}" height="{cell - cell // 2}" fill="{fill}"/>')
                else:
                    out.append(f'    <rect x="{tx}" y="{ty}" width="{cell}" height="{cell}" fill="{fill}"/>')
        cx += (gw + 1) * cell
    out.append("  </g>")
    return "\n".join(out)


def rpg_forged_frame(
    w: int, h: int, p: dict[str, str], u: int = 2,
    gold_trim: bool = False, wood_trim: bool = False, mid_clasp: bool = False,
    fill_ref: str | None = None,
) -> str:
    """Diegetic MMORPG forged-iron, gilded-brass, or carved-timber frame with corner rivets."""
    hi = p["brass"] if gold_trim else (p["wood_3"] if wood_trim else p["frame_hi"])
    mid = p["brass_lo"] if gold_trim else (p["wood_2"] if wood_trim else p["frame_mid"])
    lo = p["brass_lo"] if gold_trim else (p["wood_1"] if wood_trim else p["frame_lo"])
    bg_fill = fill_ref if fill_ref else p["bg"]
    pad = u * 3
    parts = [
        '  <g shape-rendering="crispEdges">',
        f'    <rect x="{2*u}" y="{u}" width="{w - 4*u}" height="{h - 2*u}" fill="{mid}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{w - 2*u}" height="{h - 4*u}" fill="{mid}"/>',
        # Outer dark pixel chamfer
        f'    <rect x="{3*u}" y="0" width="{w - 6*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{3*u}" y="{h - u}" width="{w - 6*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="0" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 3*u}" y="{u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{h - 2*u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{h - 3*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 3*u}" y="{h - 2*u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{h - 3*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        # Forged outer bevel
        f'    <rect x="{3*u}" y="{u}" width="{w - 6*u}" height="{u}" fill="{hi}"/>',
        f'    <rect x="{u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{hi}"/>',
        f'    <rect x="{3*u}" y="{h - 2*u}" width="{w - 6*u}" height="{u}" fill="{lo}"/>',
        f'    <rect x="{w - 2*u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{lo}"/>',
        # Recessed inner socket
        f'    <rect x="{pad}" y="{pad}" width="{w - 2*pad}" height="{h - 2*pad}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{pad + u}" y="{pad + u}" width="{w - 2*pad - 2*u}" height="{h - 2*pad - 2*u}" fill="{bg_fill}"/>',
        f'    <rect x="{pad + u}" y="{pad + u}" width="{w - 2*pad - 2*u}" height="{u}" fill="{p["brass"] if gold_trim else p["inner_hi"]}"/>',
        f'    <rect x="{pad + u}" y="{h - pad - 2*u}" width="{w - 2*pad - 2*u}" height="{u}" fill="{p["inner_lo"]}"/>',
    ]
    # 4 gilded corner clasps with bright rivet studs
    for cx, cy, dx, dy in (
        (2 * u, 2 * u, u, u),
        (w - 3 * u, 2 * u, -u, u),
        (2 * u, h - 3 * u, u, -u),
        (w - 3 * u, h - 3 * u, -u, -u),
    ):
        parts.extend([
            f'    <rect x="{cx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
            f'    <rect x="{cx + dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
            f'    <rect x="{cx}" y="{cy + dy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
            f'    <rect x="{cx + dx}" y="{cy + dy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
            f'    <rect x="{cx + 2*dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
            f'    <rect x="{cx}" y="{cy + 2*dy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
        ])
    if mid_clasp:
        mx = w // 2
        for yy in (u, h - 2 * u):
            parts.extend([
                f'    <rect x="{mx - 3*u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
                f'    <rect x="{mx - 2*u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
                f'    <rect x="{mx - u}" y="{yy}" width="{2*u}" height="{u}" fill="{p["brass_hi"]}"/>',
                f'    <rect x="{mx + u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
                f'    <rect x="{mx + 2*u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
            ])
    parts.append("  </g>")
    return "\n".join(parts)


def pixel_sprite(rows: list[str], pal: dict[str, str], x0: int, y0: int, cell: int, cls: str = "") -> str:
    attr = f' class="{cls}"' if cls else ""
    out = [f'  <g{attr} shape-rendering="crispEdges">']
    for ry, row in enumerate(rows):
        rx, n = 0, len(row)
        while rx < n:
            ch = row[rx]
            if ch not in pal:
                rx += 1
                continue
            end = rx + 1
            while end < n and row[end] == ch:
                end += 1
            out.append(
                f'    <rect x="{x0 + rx * cell}" y="{y0 + ry * cell}" '
                f'width="{(end - rx) * cell}" height="{cell}" fill="{pal[ch]}"/>'
            )
            rx = end
    out.append("  </g>")
    return "\n".join(out)


def trailing_socket(cx: int, cy: int, p: dict[str, str], primary: bool = False, cls: str = "") -> str:
    rim = p["brass"] if primary else p["frame_hi"]
    core = p["bg_deep"] if primary else p["pill_bg"]
    arrow_c = p["gold_hi"] if (primary and p["mode"] == "dark") else (p["gold"] if primary else p["sub"])
    parts = [
        '  <g shape-rendering="crispEdges">',
        f'    <rect x="{cx - 12}" y="{cy - 14}" width="24" height="28" fill="{p["frame_out"]}"/>',
        f'    <rect x="{cx - 14}" y="{cy - 12}" width="28" height="24" fill="{p["frame_out"]}"/>',
        f'    <rect x="{cx - 10}" y="{cy - 12}" width="20" height="24" fill="{rim}"/>',
        f'    <rect x="{cx - 12}" y="{cy - 10}" width="24" height="20" fill="{rim}"/>',
        f'    <rect x="{cx - 8}" y="{cy - 10}" width="16" height="20" fill="{core}"/>',
        f'    <rect x="{cx - 10}" y="{cy - 8}" width="20" height="16" fill="{core}"/>',
        f'    <rect x="{cx - 8}" y="{cy - 10}" width="16" height="2" fill="{p["brass_hi"] if primary else p["inner_hi"]}"/>',
        '  </g>',
        pixel_sprite(["..#..", "...#.", "#####", "...#.", "..#.."], {"#": arrow_c}, cx - 5, cy - 5, 2, cls=cls),
    ]
    return "\n".join(parts)


SPRITE_COMPASS = [
    "....0000....", "..00bggb00..", ".0bggggggb0.", ".0g22rr22g0.",
    "0g22rrrr22g0", "0g22rHhr22g0", "0g22wHHw22g0", "0g22wwww22g0",
    ".0g22ww22g0.", ".0bggggggb0.", "..00bggb00..", "....0000....",
]
SPRITE_CHEST = [
    "..00000000..", ".0wwwwwwww0.", "0wWggggggWw0", "0wWgWWWWgWw0",
    "0000gggg0000", "0wW0gHHg0Ww0", "0wW0gggg0Ww0", "0wWggggggWw0",
    "0wWWWWWWWWw0", "0wwwwwwwwww0", ".0000000000.",
]
SPRITE_SHIELD = [
    ".0000000000.", "0gggggggggg0", "0g222HH222g0", "0g222HH222g0",
    "0g2HHHHHH2g0", "0g222HH222g0", ".0g22HH22g0.", ".0g22HH22g0.",
    "..0g2222g0..", "...0g22g0...", "....0gg0....", ".....00.....",
]
SPRITE_LETTER = [
    "............", "000000000000", "0pppppppppp0", "0p0pppppp0p0",
    "0pp0pppp0pp0", "0ppp0rr0ppp0", "0ppppRRpppp0", "0ppp0rr0ppp0",
    "0pp0pppp0pp0", "0pppppppppp0", "000000000000",
]
SPRITE_GRIMOIRE = [
    "...0000000000...", "..0rrrrrrrrrr0..", ".0rRggggggggRr0.", ".0rRgppppppgRr0.",
    ".0rRgpTTTTpgRr0.", ".0rRgppTTppgRr0.", ".0rRgpTTTTpgRr0.", ".0rRgppppppgRr0.",
    ".0rRggggggggRr0.", ".0rrrrrrrrrrrr0.", ".00pppppppppp00.", "..000000000000..",
]
SPRITE_TROPHY = [
    "..0000000000..", ".0gHHHHHHHHg0.", "0g0gHHHHHHg0g0", "0g0gHggggHg0g0",
    ".00gHggggHg00.", "..0gHggggHg0..", "...0gggggg0...", "....00gg00....",
    ".....0gg0.....", "...00gggg00...", "..0wwwwwwww0..", "..0000000000..",
]
SPRITE_HKI_SCROLL = [
    "..0000000000..", ".0gppppppppg0.", "..0pppppppp0..", "..0p222222p0..",
    "..0pppppppp0..", "..0p222rr2p0..", "..0ppprRRrp0..", "..0pppprrp0...",
    ".0gppppppppg0.", "..0000000000..",
]
SPRITE_BEACON = [
    "....0H00H0....", "..00..00..00..", ".....0TT0.....", "....0THHT0....",
    ".....0TT0.....", "....022220....", "...02322320...", "...02222220...",
    "..0232222320..", "..0222222220..", ".000000000000.",
]
SPRITE_SWORDS = [
    "00........00", "0H0......0H0", ".030....030.", "..030..030..",
    "...030030...", "....0HH0....", "...0bggb0...", "..0g0000g0..",
    ".0w0....0w0.", "0b0......0b0",
]
SPRITE_CROWN = [
    "............", "00...00...00", "0H0.0HH0.0H0", "0g00gHHg00g0",
    "0ggHggggHgg0", "0gRRggggRRg0", "0gggggggggg0", "0bHHbbbbHHb0",
    "000000000000",
]
SPRITE_STARBOOK = [
    ".0000000000.", "0rrrrrrrrrr0", "0rggggggggr0", "0rgppHHppgr0",
    "0rgpHTTppgr0", "0rgppHHppgr0", "0rggggggggr0", "0rrrrrrrrrr0",
    ".00pppppp00.", "..00000000..",
]


def sprite_palette(p: dict[str, str]) -> dict[str, str]:
    return {
        "0": p["frame_out"], "1": p["steel_0"], "2": p["steel_1"], "3": p["steel_2"],
        "b": p["brass_lo"], "g": p["brass"], "H": p["brass_hi"],
        "r": p["ember"], "R": p["crimson"], "w": p["wood_1"], "W": p["wood_3"],
        "p": p["page"], "T": p["teal"],
    }


def build_hotbar_buttons(mode: str) -> None:
    """4-Slot MMORPG Skill/Action Hotbar with beveled [1]-[4] keybind caps and glossy relic sockets."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 264, 84
    items = [
        ("btn-portfolio", "1", "Portfolio", "sutan.dev", SPRITE_COMPASS, True),
        ("btn-repos", "2", "Repositories", "22 public", SPRITE_CHEST, False),
        ("btn-linkedin", "3", "LinkedIn", "Guild profile", SPRITE_SHIELD, False),
        ("btn-email", "4", "Email", "Send raven", SPRITE_LETTER, False),
    ]
    defs = (
        f'    <linearGradient id="slotBg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</linearGradient>\n'
        f'    <linearGradient id="primBg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["primary_hi"]}"/><stop offset="100%" stop-color="{p["primary_lo"]}"/>'
        f'</linearGradient>'
    )
    style = (
        ".bob { animation: bob 3.8s steps(2) infinite; }\n"
        ".glint { animation: gl 3.0s steps(2) infinite; }\n"
        "@keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-2px); } }\n"
        "@keyframes gl { 0%,100% { opacity: 0.4; } 50% { opacity: 1; } }"
    )
    for slug, key, title, sub, spr, primary in items:
        body = "\n".join([
            rpg_forged_frame(w, h, p, u=2, gold_trim=primary, fill_ref="url(#primBg)" if primary else "url(#slotBg)"),
            # MMORPG carved skill-slot socket (50x50) with top diagonal glass sheen
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="16" y="17" width="50" height="50" fill="{p["frame_out"]}"/>',
            f'    <rect x="18" y="19" width="46" height="46" fill="{p["brass"] if primary else p["frame_mid"]}"/>',
            f'    <rect x="20" y="21" width="42" height="42" fill="{p["bg_deep"]}"/>',
            f'    <rect x="20" y="21" width="42" height="4" fill="{p["inner_hi"]}" opacity="0.45"/>',
            f'    <rect x="20" y="21" width="4" height="4" fill="{p["brass_hi"]}"/>',
            f'    <rect x="58" y="59" width="4" height="4" fill="{p["brass_lo"]}"/>',
            '  </g>',
            pixel_sprite(spr, sp, 23, 24, 3, cls="bob"),
            # Miniature MMORPG keybind cap [1]..[4] tucked at top-left of skill socket
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="13" y="13" width="16" height="16" fill="{p["frame_out"]}"/>',
            f'    <rect x="15" y="15" width="12" height="12" fill="{p["brass"] if primary else p["frame_hi"]}"/>',
            f'    <rect x="16" y="16" width="10" height="10" fill="{p["bg_deep"]}"/>',
            '  </g>',
            f'  <text x="21" y="24" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{p["gold_hi"] if (primary and mode == "dark") else p["gold"]}">{key}</text>',
            f'  <text x="76" y="38" font-family="{SERIF}" font-size="16.5" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="76" y="57" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">{esc(sub)}</text>',
            trailing_socket(w - 28, h // 2, p, primary=primary, cls="glint"),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"Slot {key} - {title}: {sub}", style, defs, body), encoding="utf-8")


def build_sections(mode: str) -> None:
    """MMORPG Carved-Iron & Gilded Crest Chapter Banners with true pixel-bitmap SVG headings."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 64
    style = ".shimmer { animation: sh 3.4s steps(2) infinite; } @keyframes sh { 0%,100% { opacity: 0.55; } 50% { opacity: 1; } }"
    sections = [
        ("section-work", "QUEST BOARD", "6 VERIFIED BUILDS · 1 LIVE REALM", SPRITE_SWORDS),
        ("section-activity", "CHRONICLE & GRIMOIRE", "DAILY ACTIVITY · 20 ORIGINAL REPOS", SPRITE_STARBOOK),
        ("section-record", "GUILD HALL HONORS", "BOOTCAMP · HKI · SINTA 2 · CERTS", SPRITE_CROWN),
    ]
    for slug, heading, meta, emblem in sections:
        body = "\n".join([
            # Ornate MMORPG forged shield crest socket
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="0" y="8" width="44" height="44" fill="{p["frame_out"]}"/>',
            f'    <rect x="2" y="10" width="40" height="40" fill="{p["brass"]}"/>',
            f'    <rect x="4" y="12" width="36" height="36" fill="{p["bg_deep"]}"/>',
            f'    <rect x="2" y="10" width="6" height="6" fill="{p["brass_hi"]}"/>',
            f'    <rect x="36" y="44" width="6" height="6" fill="{p["brass_lo"]}"/>',
            # Forged brass & iron double divider bar with diamond finial
            f'    <rect x="0" y="56" width="1200" height="3" fill="{p["divider"]}"/>',
            f'    <rect x="0" y="54" width="268" height="5" fill="{p["brass"]}"/>',
            f'    <rect x="0" y="54" width="268" height="2" fill="{p["brass_hi"]}"/>',
            f'    <rect x="272" y="53" width="8" height="8" fill="{p["brass_hi"]}"/>',
            f'    <rect x="1186" y="54" width="14" height="5" fill="{p["brass_lo"]}"/>',
            '  </g>',
            pixel_sprite(emblem, sp, 10, 18, 2, cls="shimmer"),
            # Crisp vector pixel-art display heading (0% font fallback drift!)
            svg_pixel_text(heading, 58, 17, 4, p["text"], p["text_sh"], bevel=p["gold_hi"] if mode == "dark" else None),
            # Right-aligned MMORPG scroll metadata tag
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="876" y="16" width="324" height="28" fill="{p["frame_out"]}"/>',
            f'    <rect x="878" y="18" width="320" height="24" fill="{p["bg_deep"]}"/>',
            f'    <rect x="878" y="18" width="320" height="2" fill="{p["divider"]}"/>',
            '  </g>',
            f'  <text x="1038" y="34" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="0.6" fill="{p["mut"]}">{esc(meta)}</text>',
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{heading} ({meta})", style, "", body), encoding="utf-8")


def build_wide_buttons(mode: str) -> None:
    """Distinct Forged-Gold Primary vs Carved-Iron Secondary RPG Action Plaques."""
    p = theme(mode)
    w, h = 580, 68
    defs = (
        f'    <linearGradient id="primGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["primary_hi"]}"/><stop offset="100%" stop-color="{p["primary_lo"]}"/>'
        f'</linearGradient>\n'
        f'    <linearGradient id="secGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</linearGradient>'
    )
    style = ".pulse { animation: pl 2.6s steps(2) infinite; } @keyframes pl { 0%,100% { opacity: 0.45; } 50% { opacity: 1; } }"
    buttons = [
        ("btn-maus-live", "Enter maukitchen.my.id", "LIVE SERVER", True),
        ("btn-maus-source", "Inspect Mau's Kitchen source", "GITHUB REPO", False),
        ("btn-contact-email", "Send a guild raven", "EMAIL DIRECT", True),
        ("btn-contact-linkedin", "Connect on LinkedIn", "GUILD PROFILE", False),
    ]
    for slug, label, badge, primary in buttons:
        b_col = p["emerald"] if slug == "btn-maus-live" else (p["gold"] if primary else p["mut"])
        b_bg = p["emerald_bg"] if slug == "btn-maus-live" else p["bg_deep"]
        bw = len(badge) * 8 + 24
        bx = w - bw - 64
        body = "\n".join([
            rpg_forged_frame(w, h, p, u=2, gold_trim=primary, fill_ref="url(#primGrad)" if primary else "url(#secGrad)"),
            # Faceted diamond status gem on left
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="22" y="27" width="14" height="14" fill="{p["frame_out"]}"/>',
            f'    <rect x="24" y="29" width="10" height="10" fill="{b_col}"/>',
            f'    <rect class="pulse" x="27" y="32" width="4" height="4" fill="{p["brass_hi"] if primary else p["bg"]}"/>',
            '  </g>',
            f'  <text x="48" y="39" font-family="{SERIF}" font-size="17.5" font-weight="700" fill="{p["text"]}">{esc(label)}</text>',
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="{bx}" y="22" width="{bw}" height="24" fill="{b_col}"/>',
            f'    <rect x="{bx + 2}" y="24" width="{bw - 4}" height="20" fill="{b_bg}"/>',
            '  </g>',
            f'  <text x="{bx + bw // 2}" y="38" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{b_col}">{esc(badge)}</text>',
            trailing_socket(w - 32, h // 2, p, primary=primary, cls="pulse" if primary else ""),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{label} ({badge})", style, defs, body), encoding="utf-8")


def build_track_record(mode: str) -> None:
    """Carved Mahogany & Brass MMORPG Guild Trophy Cabinet with velvet-lined achievement alcoves."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 348
    defs = (
        f'    <linearGradient id="cabBg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["wood_hi"]}"/><stop offset="100%" stop-color="{p["wood_deep"]}"/>'
        f'</linearGradient>\n'
        f'    <linearGradient id="velvetGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["velvet_hi"]}"/><stop offset="100%" stop-color="{p["velvet"]}"/>'
        f'</linearGradient>\n'
        f'    <pattern id="tapestry" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M12 0 L24 12 L12 24 L0 12 Z" fill="none" stroke="{p["brass_lo"]}" stroke-width="1" opacity="0.22"/>'
        f'</pattern>'
    )
    style = (
        ".bob { animation: bob 4.0s steps(2) infinite; }\n"
        ".tw { animation: tw 2.8s steps(2) infinite; }\n"
        "@keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-3px); } }\n"
        "@keyframes tw { 0%,100% { opacity: 0.3; } 50% { opacity: 1; } }"
    )
    records = [
        (34, 30, "IT BOOTCAMP · 2ND PLACE", "2nd Place, UBSI West Java IT Bootcamp", "Built the Trash Point web application from data model", "to deployed competition demo.", SPRITE_TROPHY, p["gold"]),
        (614, 30, "HKI COPYRIGHT · REGISTERED", "Registered HKI Copyright Inventor", "Officially recorded intellectual property registration", "for the Trash Point software application.", SPRITE_HKI_SCROLL, p["ember"]),
        (34, 184, "SINTA 2 · JITK JOURNAL", "SINTA 2 Research Contributor", "Co-authored the SALI App research publication in the", "nationally accredited JITK journal.", SPRITE_GRIMOIRE, p["teal"]),
        (614, 184, "MTCNA & CISCO · CERTIFIED", "MikroTik MTCNA & Cisco Networking", "Certified in MikroTik network administration and", "Cisco Networking fundamentals.", SPRITE_BEACON, p["steel_2"]),
    ]
    parts = [
        rpg_forged_frame(w, h, p, u=3, wood_trim=True, mid_clasp=True, fill_ref="url(#cabBg)"),
        f'  <rect x="18" y="18" width="1164" height="312" fill="url(#tapestry)"/>',
        # Carved wooden cabinet center cross-beam with gilded crest rivet
        '  <g shape-rendering="crispEdges">',
        f'    <rect x="596" y="24" width="8" height="300" fill="{p["wood_1"]}"/>',
        f'    <rect x="599" y="24" width="2" height="300" fill="{p["brass_lo"]}"/>',
        f'    <rect x="24" y="170" width="1152" height="8" fill="{p["wood_1"]}"/>',
        f'    <rect x="24" y="173" width="1152" height="2" fill="{p["brass_lo"]}"/>',
        f'    <rect x="590" y="164" width="20" height="20" fill="{p["frame_out"]}"/>',
        f'    <rect x="593" y="167" width="14" height="14" fill="{p["brass"]}"/>',
        f'    <rect x="596" y="170" width="8" height="8" fill="{p["brass_hi"]}"/>',
        '  </g>',
    ]
    for rx, ry, ribbon, title, l1, l2, spr, badge_c in records:
        rw = len(ribbon) * 6.8 + 18
        parts.extend([
            # Velvet-lined recessed achievement case
            '  <g shape-rendering="crispEdges">',
            f'    <rect x="{rx}" y="{ry}" width="550" height="130" fill="{p["frame_out"]}"/>',
            f'    <rect x="{rx + 2}" y="{ry + 2}" width="546" height="126" fill="{p["wood_2"]}"/>',
            f'    <rect x="{rx + 4}" y="{ry + 4}" width="542" height="122" fill="url(#velvetGrad)"/>',
            f'    <rect x="{rx + 4}" y="{ry + 4}" width="542" height="2" fill="{p["brass_lo"]}"/>',
            # 3D relic pedestal box
            f'    <rect x="{rx + 18}" y="{ry + 22}" width="84" height="84" fill="{p["frame_out"]}"/>',
            f'    <rect x="{rx + 20}" y="{ry + 24}" width="80" height="80" fill="{p["brass"]}"/>',
            f'    <rect x="{rx + 22}" y="{ry + 26}" width="76" height="76" fill="{p["bg_deep"]}"/>',
            f'    <rect x="{rx + 34}" y="{ry + 88}" width="52" height="7" fill="{p["wood_2"]}"/>',
            f'    <rect x="{rx + 38}" y="{ry + 86}" width="44" height="2" fill="{p["brass"]}"/>',
            # Ribbon badge pill
            f'    <rect x="{rx + 118}" y="{ry + 16}" width="{int(rw)}" height="20" fill="{badge_c}"/>',
            f'    <rect x="{rx + 120}" y="{ry + 18}" width="{int(rw) - 4}" height="16" fill="{p["bg_deep"]}"/>',
            '  </g>',
            pixel_sprite(spr, sp, rx + 32, ry + 32, 4, cls="bob"),
            f'  <g class="tw" shape-rendering="crispEdges"><rect x="{rx + 88}" y="{ry + 32}" width="4" height="4" fill="{p["gold_hi"]}"/></g>',
            f'  <text x="{rx + 128}" y="{ry + 30}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{badge_c}">{esc(ribbon)}</text>',
            f'  <text x="{rx + 118}" y="{ry + 59}" font-family="{SERIF}" font-size="18.5" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="{rx + 118}" y="{ry + 84}" font-family="{SANS}" font-size="13.5" fill="{p["sub"]}">{esc(l1)}</text>',
            f'  <text x="{rx + 118}" y="{ry + 104}" font-family="{SANS}" font-size="13.5" fill="{p["sub"]}">{esc(l2)}</text>',
        ])
    (ASSETS / f"track-record-{mode}.svg").write_text(
        svg_wrap(w, h, "Guild Hall Honors: Bootcamp, HKI Copyright, SINTA 2 publication, MikroTik and Cisco", style, defs, "\n".join(parts)),
        encoding="utf-8",
    )


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        build_hotbar_buttons(mode)
        build_sections(mode)
        build_wide_buttons(mode)
        build_track_record(mode)
    count = len([f for f in ASSETS.glob("*.svg") if not f.name.startswith("snake-")])
    print(f"Generated {count} Pixel MMORPG SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
