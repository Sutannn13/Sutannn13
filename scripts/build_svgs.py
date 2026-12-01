#!/usr/bin/env python3
"""Generate 40 dual-theme High-Bit JRPG Guild / Observatory pixel-craft SVGs for Sutannn13."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def theme(mode: str) -> dict[str, str]:
    if mode == "dark":
        return {
            "mode": "dark",
            "bg": "#141824",
            "bg_deep": "#0f121b",
            "bg_panel": "#181d2c",
            "frame_out": "#080a10",
            "frame_hi": "#485370",
            "frame_lo": "#262d40",
            "frame_in": "#0c0f17",
            "inner_hi": "#242b3e",
            "inner_lo": "#10141f",
            "brass_hi": "#fae09b",
            "brass": "#d9a245",
            "brass_lo": "#875c1d",
            "text": "#f5eedc",
            "sub": "#c4bba7",
            "mut": "#9a9384",
            "gold": "#f0b954",
            "gold_hi": "#fff0ba",
            "ember": "#e57a52",
            "emerald": "#68c992",
            "emerald_bg": "#162c24",
            "tag_bg": "#1b2133",
            "tag_bd": "#39435e",
            "divider": "#262f45",
            "sky_a": "#0d1220",
            "sky_b": "#1a2238",
            "hill_1": "#0c101b",
            "hill_2": "#121829",
            "wood_0": "#241512",
            "wood_1": "#3e251b",
            "wood_2": "#663e28",
            "wood_3": "#9c643c",
            "steel_0": "#1f2638",
            "steel_1": "#3b4763",
            "steel_2": "#68789c",
            "steel_3": "#a9b7d4",
            "page": "#efe5cc",
            "crimson": "#c9533e",
            "teal": "#53b8a8",
            "cat_0": "#542818",
            "cat_2": "#de813b",
            "cat_cr": "#faebd0",
        }
    return {
        "mode": "light",
        "bg": "#f6efe0",
        "bg_deep": "#ebe1cc",
        "bg_panel": "#faf4e8",
        "frame_out": "#4a331d",
        "frame_hi": "#a88358",
        "frame_lo": "#694a2b",
        "frame_in": "#3d2916",
        "inner_hi": "#fffbf2",
        "inner_lo": "#dfd2b8",
        "brass_hi": "#f5d482",
        "brass": "#c2892b",
        "brass_lo": "#784e14",
        "text": "#1b1611",
        "sub": "#473c30",
        "mut": "#615344",
        "gold": "#8c5611",
        "gold_hi": "#c78524",
        "ember": "#ad3f18",
        "emerald": "#1c6940",
        "emerald_bg": "#dfede3",
        "tag_bg": "#ede3cf",
        "tag_bd": "#bfa986",
        "divider": "#d6c7ad",
        "sky_a": "#e8dec8",
        "sky_b": "#f5eedc",
        "hill_1": "#cbb998",
        "hill_2": "#dbcca9",
        "wood_0": "#382216",
        "wood_1": "#593824",
        "wood_2": "#805334",
        "wood_3": "#b37c4d",
        "steel_0": "#3d4659",
        "steel_1": "#5e6a82",
        "steel_2": "#8694b0",
        "steel_3": "#c4cedf",
        "page": "#fffaf0",
        "crimson": "#b53f2a",
        "teal": "#227a6e",
        "cat_0": "#542818",
        "cat_2": "#de813b",
        "cat_cr": "#fff3db",
    }


def svg_wrap(w: int, h: int, title: str, style: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  <style>\n"
        f"{style}\n"
        f"    @media (prefers-reduced-motion: reduce) {{\n"
        f"      *, *::before, *::after {{ animation: none !important; transition: none !important; }}\n"
        f"    }}\n"
        f"  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def jrpg_frame(w: int, h: int, p: dict[str, str], u: int = 4, accent_border: bool = False) -> str:
    """Stepped-pixel Octopath/Chrono double-bezel RPG card frame matching the 4x pixel APNGs."""
    hi = p["brass"] if accent_border else p["frame_hi"]
    lo = p["brass_lo"] if accent_border else p["frame_lo"]
    parts = [
        f'  <g shape-rendering="crispEdges">',
        # Main stepped fill
        f'    <rect x="{2*u}" y="{u}" width="{w - 4*u}" height="{h - 2*u}" fill="{p["bg"]}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{w - 2*u}" height="{h - 4*u}" fill="{p["bg"]}"/>',
        # Outer dark outline
        f'    <rect x="{3*u}" y="0" width="{w - 6*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{3*u}" y="{h - u}" width="{w - 6*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="0" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{p["frame_out"]}"/>',
        # Corner steps
        f'    <rect x="{2*u}" y="{u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 3*u}" y="{u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{2*u}" y="{h - 2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{h - 3*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 3*u}" y="{h - 2*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{h - 3*u}" width="{u}" height="{u}" fill="{p["frame_out"]}"/>',
        # Mid bevel
        f'    <rect x="{3*u}" y="{u}" width="{w - 6*u}" height="{u}" fill="{hi}"/>',
        f'    <rect x="{u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{hi}"/>',
        f'    <rect x="{3*u}" y="{h - 2*u}" width="{w - 6*u}" height="{u}" fill="{lo}"/>',
        f'    <rect x="{w - 2*u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{lo}"/>',
        # Inner shadow groove & parchment/stone highlight
        f'    <rect x="{4*u}" y="{2*u}" width="{w - 8*u}" height="{u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{4*u}" y="{h - 3*u}" width="{w - 8*u}" height="{u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{2*u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{w - 3*u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{4*u}" y="{3*u}" width="{w - 8*u}" height="{u}" fill="{p["inner_hi"]}"/>',
        f'    <rect x="{4*u}" y="{h - 4*u}" width="{w - 8*u}" height="{u}" fill="{p["inner_lo"]}"/>',
    ]
    # 4 ornate brass corner brackets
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
            f'    <rect x="{cx + 2*dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
            f'    <rect x="{cx}" y="{cy + 2*dy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
            f'    <rect x="{cx + dx}" y="{cy + dy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
        ])
    parts.append("  </g>")
    return "\n".join(parts)


def pixel_sprite(rows: list[str], pal: dict[str, str], x0: int, y0: int, cell: int, cls: str = "") -> str:
    """Render an integer-aligned crisp pixel-art sprite as SVG <rect> runs (horizontal RLE)."""
    attr = f' class="{cls}"' if cls else ""
    out = [f'  <g{attr} shape-rendering="crispEdges">']
    for ry, row in enumerate(rows):
        rx = 0
        n = len(row)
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


def pixel_tag(x: int, y: int, label: str, p: dict[str, str]) -> tuple[str, int]:
    tw = max(58, len(label) * 7 + 20)
    svg = (
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="{x}" y="{y}" width="{tw}" height="24" fill="{p["tag_bd"]}"/>'
        f'<rect x="{x + 2}" y="{y + 2}" width="{tw - 4}" height="20" fill="{p["tag_bg"]}"/>'
        f'<rect x="{x + 2}" y="{y + 2}" width="{tw - 4}" height="2" fill="{p["inner_hi"]}"/>'
        f'</g>\n'
        f'  <text x="{x + tw // 2}" y="{y + 16}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="11" font-weight="600" fill="{p["text"]}">{esc(label)}</text>'
    )
    return svg, tw


def pixel_chevron(x: int, y: int, col: str) -> str:
    """Crisp pixel-art JRPG '>' cursor arrow."""
    tri = [
        "#..",
        "##.",
        "###",
        "##.",
        "#..",
    ]
    return pixel_sprite(tri, {"#": col}, x, y, 2)


# ---------------------------------------------------------------------------
# PIXEL SPRITE LIBRARY (Custom 12x12 -> 18x18 handcrafted JRPG icons)
# ---------------------------------------------------------------------------
SPRITE_COMPASS = [
    "....0000....",
    "..00bggb00..",
    ".0bggggggb0.",
    ".0g22rr22g0.",
    "0g22rrrr22g0",
    "0g22rHhr22g0",
    "0g22wHHw22g0",
    "0g22wwww22g0",
    ".0g22ww22g0.",
    ".0bggggggb0.",
    "..00bggb00..",
    "....0000....",
]

SPRITE_CHEST = [
    "..00000000..",
    ".0wwwwwwww0.",
    "0wWggggggWw0",
    "0wWgWWWWgWw0",
    "0000gggg0000",
    "0wW0gHHg0Ww0",
    "0wW0gggg0Ww0",
    "0wWggggggWw0",
    "0wWWWWWWWWw0",
    "0wwwwwwwwww0",
    ".0000000000.",
]

SPRITE_SHIELD = [
    ".0000000000.",
    "0gggggggggg0",
    "0g222HH222g0",
    "0g222HH222g0",
    "0g2HHHHHH2g0",
    "0g222HH222g0",
    ".0g22HH22g0.",
    ".0g22HH22g0.",
    "..0g2222g0..",
    "...0g22g0...",
    "....0gg0....",
    ".....00.....",
]

SPRITE_LETTER = [
    "............",
    "000000000000",
    "0pppppppppp0",
    "0p0pppppp0p0",
    "0pp0pppp0pp0",
    "0ppp0rr0ppp0",
    "0ppppRRpppp0",
    "0ppp0rr0ppp0",
    "0pp0pppp0pp0",
    "0pppppppppp0",
    "000000000000",
]

SPRITE_GRIMOIRE = [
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

SPRITE_ASTROLABE = [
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

SPRITE_LANTERN = [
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

SPRITE_SKILL_TOWER = [
    ".............0H0....",
    "............0HHH0...",
    ".............0g0....",
    "............0rrr0...",
    "............0rRr0...",
    "............0rRr0...",
    ".........0g00rRr0...",
    "........0ggg0rRr0...",
    "........0gHg0rRr0...",
    ".....0200gHg0rRr0...",
    "....02220gHg0rRr0...",
    "....02320gHg0rRr0...",
    ".00002320gHg0rRr0...",
    "011102320gHg0rRr0...",
    "012102320gHg0rRr0...",
    "00000000000000000...",
]

SPRITE_ORRERY = [
    "..............0H0...",
    ".......00000........",
    ".....00rrrrr00......",
    "....0rrRRRRRrr0..0g.",
    "..00rRRHHHHHRrr00g0.",
    ".0g0rRRHrrrrRrr0g0..",
    "0gg0rRRRRrrrrrr00...",
    "0g000rrrrrrrrr0g0...",
    ".00..00rrrrr00g0....",
    "..020..00000gg0.....",
    "..000......00.......",
    ".....0H0............",
]

SPRITE_QUILL = [
    "..........000...",
    ".........0HHH0..",
    "........0Hggg0..",
    ".......0Hggg0...",
    "......0Hggg0....",
    "..00000Hgg0.....",
    ".0pppp0Hg0......",
    ".0p22p0g0.......",
    ".0pppp00........",
    ".0p22p0.........",
    ".0pppp0.........",
    "..0000..........",
]

SPRITE_FISH_CRATE = [
    "....000000......",
    "..00TTTTTT00....",
    ".0T2TTTTT0TT00..",
    "0TTTTTTTTTTTTT0.",
    ".0TTTTTTTTTT00..",
    "..00TTTTTT00....",
    ".0000000000000..",
    "0wWWwwwwwwwWWw0.",
    "0wWWwgggggwWWw0.",
    "0wWWwgHHHgwWWw0.",
    "0wwwwwwwwwwwww0.",
    ".0000000000000..",
]

SPRITE_BANNER = [
    ".000000000000...",
    ".0gHHHHHHHHg0...",
    "..00rrrrrr00....",
    "...0rRRRRr0.....",
    "...0rRggRr0.....",
    "...0rRgHRr0.....",
    "...0rRggRr0.....",
    "...0rRRRRr0.....",
    "...0rr00rr0.....",
    "...0r0..0r0.....",
    "...00....00.....",
]

SPRITE_TROPHY = [
    "..0000000000..",
    ".0gHHHHHHHHg0.",
    "0g0gHHHHHHg0g0",
    "0g0gHggggHg0g0",
    ".00gHggggHg00.",
    "..0gHggggHg0..",
    "...0gggggg0...",
    "....00gg00....",
    ".....0gg0.....",
    "...00gggg00...",
    "..0wwwwwwww0..",
    "..0000000000..",
]

SPRITE_HKI_SCROLL = [
    "..0000000000..",
    ".0gppppppppg0.",
    "..0pppppppp0..",
    "..0p222222p0..",
    "..0pppppppp0..",
    "..0p222rr2p0..",
    "..0ppprRRrp0..",
    "..0pppprrp0...",
    ".0gppppppppg0.",
    "..0000000000..",
]

SPRITE_BEACON = [
    "....0H00H0....",
    "..00..00..00..",
    ".....0TT0.....",
    "....0THHT0....",
    ".....0TT0.....",
    "....022220....",
    "...02322320...",
    "...02222220...",
    "..0232222320..",
    "..0222222220..",
    ".000000000000.",
]


def sprite_palette(p: dict[str, str]) -> dict[str, str]:
    return {
        "0": p["frame_out"],
        "1": p["steel_0"],
        "2": p["steel_1"],
        "3": p["steel_2"],
        "b": p["brass_lo"],
        "g": p["brass"],
        "H": p["brass_hi"],
        "r": p["ember"],
        "R": p["crimson"],
        "w": p["wood_1"],
        "W": p["wood_3"],
        "p": p["page"],
        "T": p["teal"],
    }


# ---------------------------------------------------------------------------
# 1. COMMAND BAR BUTTONS (4 x 260x76)
# ---------------------------------------------------------------------------
def build_command_buttons(mode: str) -> None:
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 260, 76
    items = [
        ("btn-portfolio", "Portfolio", "sutan.dev", SPRITE_COMPASS),
        ("btn-repos", "Repositories", "22 public", SPRITE_CHEST),
        ("btn-linkedin", "LinkedIn", "Guild profile", SPRITE_SHIELD),
        ("btn-email", "Email", "Send raven", SPRITE_LETTER),
    ]
    style = ".bob { animation: bob 4.2s steps(2) infinite; } @keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-2px); } }"
    for slug, title, sub, spr in items:
        body = "\n".join([
            jrpg_frame(w, h, p, u=3),
            # Pixel icon pedestal socket
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="16" y="16" width="44" height="44" fill="{p["frame_in"]}"/>'
            f'<rect x="18" y="18" width="40" height="40" fill="{p["bg_deep"]}"/>'
            f'<rect x="18" y="18" width="40" height="2" fill="{p["frame_lo"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, 20, 20, 3, cls="bob"),
            f'  <text x="72" y="34" font-family="{SERIF}" font-size="16" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="72" y="53" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">{esc(sub)}</text>',
            pixel_chevron(232, 33, p["gold"]),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{title}: {sub}", style, body), encoding="utf-8")


# ---------------------------------------------------------------------------
# 2. CRAFT ARCHITECTURE (1200x416)
# ---------------------------------------------------------------------------
def build_architecture(mode: str) -> None:
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 416
    style = (
        ".float1 { animation: flt 4.4s steps(3) infinite; }\n"
        ".float2 { animation: flt 4.4s steps(3) 1.4s infinite; }\n"
        ".float3 { animation: flt 4.4s steps(3) 2.8s infinite; }\n"
        ".pulse { animation: pls 2.6s linear infinite; }\n"
        "@keyframes flt { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-4px); } }\n"
        "@keyframes pls { 0% { opacity: 0.25; } 50% { opacity: 1; } 100% { opacity: 0.25; } }"
    )
    nodes = [
        (210, "Data & Domain", "PostgreSQL · MySQL · Supabase", SPRITE_GRIMOIRE, "float1"),
        (600, "API & Automation", "Laravel · PHP · REST API · Workflows", SPRITE_ASTROLABE, "float2"),
        (990, "Product Interface", "TypeScript · Next.js · Tailwind CSS", SPRITE_LANTERN, "float3"),
    ]
    parts = [
        jrpg_frame(w, h, p, u=4),
        # Eyebrow + section tag
        f'  <text x="44" y="48" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.6" fill="{p["gold"]}">01 · CRAFT ARCHITECTURE</text>',
        f'  <text x="1156" y="48" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{p["mut"]}">DATA MODEL · API ENGINE · PRODUCT UI</text>',
        f'  <g shape-rendering="crispEdges"><rect x="44" y="60" width="1112" height="2" fill="{p["divider"]}"/><rect x="44" y="60" width="96" height="2" fill="{p["brass"]}"/></g>',
        f'  <text x="44" y="102" font-family="{SERIF}" font-size="28" font-weight="700" fill="{p["text"]}">From database schema to deployed product.</text>',
        f'  <text x="44" y="132" font-family="{SANS}" font-size="15.5" fill="{p["sub"]}">Web Developer Intern at PT Kamiko Cipta Solusi and final-year IT student in Depok, Indonesia.</text>',
        f'  <text x="44" y="155" font-family="{SANS}" font-size="15.5" fill="{p["sub"]}">Turning manual processes and scattered operational data into dependable APIs, workflows, and clear web interfaces.</text>',
    ]
    # Conduit arrows between pedestals
    for cx0 in (336, 726):
        parts.append(f'  <g shape-rendering="crispEdges">')
        for step in range(0, 136, 12):
            parts.append(f'    <rect x="{cx0 + step}" y="256" width="6" height="4" fill="{p["brass_lo"]}"/>')
        parts.append(f'    <rect class="pulse" x="{cx0 + 54}" y="254" width="10" height="8" fill="{p["gold"]}"/>')
        parts.append(f'    <rect class="pulse" x="{cx0 + 56}" y="256" width="6" height="4" fill="{p["brass_hi"]}"/>')
        parts.append("  </g>")

    for cx, title, sub, spr, cls in nodes:
        # Stone & brass pedestal
        parts.append(
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{cx - 72}" y="196" width="144" height="122" fill="{p["frame_in"]}"/>'
            f'<rect x="{cx - 68}" y="200" width="136" height="114" fill="{p["bg_deep"]}"/>'
            f'<rect x="{cx - 68}" y="200" width="136" height="4" fill="{p["frame_lo"]}"/>'
            f'<rect x="{cx - 52}" y="294" width="104" height="8" fill="{p["wood_2"]}"/>'
            f'<rect x="{cx - 44}" y="290" width="88" height="4" fill="{p["brass"]}"/>'
            f'</g>'
        )
        parts.append(pixel_sprite(spr, sp, cx - 40, 212, 5, cls=cls))
        parts.append(f'  <text x="{cx}" y="352" text-anchor="middle" font-family="{SERIF}" font-size="20" font-weight="700" fill="{p["text"]}">{esc(title)}</text>')
        parts.append(f'  <text x="{cx}" y="378" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{p["mut"]}">{esc(sub)}</text>')

    (ASSETS / f"architecture-{mode}.svg").write_text(
        svg_wrap(w, h, "Craft Architecture: Data and Domain, API and Automation, Product Interface", style, "\n".join(parts)),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 3. SECTION HEADERS (3 x 1200x58)
# ---------------------------------------------------------------------------
def build_sections(mode: str) -> None:
    p = theme(mode)
    w, h = 1200, 58
    sections = [
        ("section-work", "02", "Quest Board", "6 verified builds · 1 live realm"),
        ("section-activity", "03", "Activity & Grimoire", "Daily chronicle · 20 original repos"),
        ("section-record", "04", "Guild Record", "Bootcamp · HKI · SINTA 2 · Certs"),
    ]
    for slug, num, heading, meta in sections:
        body = "\n".join([
            f'  <g shape-rendering="crispEdges">',
            # Crisp pixel number badge
            f'    <rect x="0" y="12" width="44" height="28" fill="{p["brass"]}"/>',
            f'    <rect x="2" y="14" width="40" height="24" fill="{p["bg_deep"]}"/>',
            # Stepped pixel divider bar
            f'    <rect x="0" y="48" width="1200" height="2" fill="{p["divider"]}"/>',
            f'    <rect x="0" y="46" width="148" height="4" fill="{p["brass"]}"/>',
            f'    <rect x="148" y="46" width="8" height="4" fill="{p["brass_hi"]}"/>',
            f'  </g>',
            f'  <text x="22" y="31" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{p["gold"]}">{num}</text>',
            f'  <text x="58" y="34" font-family="{SERIF}" font-size="25" font-weight="700" fill="{p["text"]}">{esc(heading)}</text>',
            f'  <text x="1196" y="32" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{p["mut"]}">{esc(meta)}</text>',
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(
            svg_wrap(w, h, f"Section {num}: {heading} ({meta})", "", body),
            encoding="utf-8",
        )


# ---------------------------------------------------------------------------
# 4. WIDE ACTION BUTTONS (Mau's Kitchen 2x + Contact 2x, 580x62)
# ---------------------------------------------------------------------------
def build_wide_buttons(mode: str) -> None:
    p = theme(mode)
    w, h = 580, 62
    buttons = [
        ("btn-maus-live", "Open maukitchen.my.id", "LIVE REALM", True),
        ("btn-maus-source", "Inspect Mau's Kitchen source", "GITHUB REPO", False),
        ("btn-contact-email", "Send a message", "EMAIL DIRECT", True),
        ("btn-contact-linkedin", "Connect on LinkedIn", "LINKEDIN", False),
    ]
    for slug, label, badge, primary in buttons:
        b_col = p["emerald"] if slug == "btn-maus-live" else (p["gold"] if primary else p["mut"])
        b_bg = p["emerald_bg"] if slug == "btn-maus-live" else p["bg_deep"]
        bw = len(badge) * 8 + 22
        bx = w - bw - 48
        body = "\n".join([
            jrpg_frame(w, h, p, u=3, accent_border=primary),
            # Left pixel diamond bullet
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="24" y="27" width="8" height="8" fill="{p["gold"] if primary else p["frame_hi"]}"/>'
            f'<rect x="26" y="29" width="4" height="4" fill="{p["brass_hi"] if primary else p["bg"]}"/>'
            f'</g>',
            f'  <text x="44" y="36" font-family="{SERIF}" font-size="17" font-weight="700" fill="{p["text"]}">{esc(label)}</text>',
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{bx}" y="19" width="{bw}" height="24" fill="{b_col}"/>'
            f'<rect x="{bx + 2}" y="21" width="{bw - 4}" height="20" fill="{b_bg}"/>'
            f'</g>',
            f'  <text x="{bx + bw // 2}" y="35" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{b_col}">{esc(badge)}</text>',
            pixel_chevron(w - 30, 26, p["gold"] if primary else p["mut"]),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(
            svg_wrap(w, h, f"{label} ({badge})", "", body),
            encoding="utf-8",
        )


# ---------------------------------------------------------------------------
# 5. QUEST BOARD CARDS (Row 2: 684x296 + 498x296; Row 3: 3 x 380x236)
# ---------------------------------------------------------------------------
def build_project_cards(mode: str) -> None:
    p = theme(mode)
    sp = sprite_palette(p)
    style = ".bob { animation: bob 4.6s steps(3) infinite; } @keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-4px); } }"

    # Skill Path AI (684x296, 57%)
    w, h = 684, 296
    t1, w1 = pixel_tag(34, 198, "TypeScript", p)
    t2, _ = pixel_tag(34 + w1 + 10, 198, "Career Engine", p)
    body = "\n".join([
        jrpg_frame(w, h, p, u=4),
        f'  <text x="34" y="48" font-family="{MONO}" font-size="12" font-weight="700" fill="{p["gold"]}">QUEST · 3 STARS ON GITHUB · TYPESCRIPT</text>',
        f'  <text x="34" y="88" font-family="{SERIF}" font-size="30" font-weight="700" fill="{p["text"]}">Skill Path AI</text>',
        f'  <text x="34" y="122" font-family="{SANS}" font-size="15" fill="{p["sub"]}">Turns an existing developer profile into</text>',
        f'  <text x="34" y="145" font-family="{SANS}" font-size="15" fill="{p["sub"]}">a structured skill roadmap, portfolio guide,</text>',
        f'  <text x="34" y="168" font-family="{SANS}" font-size="15" fill="{p["sub"]}">and clear career direction.</text>',
        t1, t2,
        f'  <text x="34" y="256" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{p["ember"]}">Inspect repository</text>',
        pixel_chevron(186, 246, p["ember"]),
        # Right pixel diorama socket
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="444" y="34" width="204" height="228" fill="{p["frame_in"]}"/>'
        f'<rect x="448" y="38" width="196" height="220" fill="{p["bg_deep"]}"/>'
        f'<rect x="466" y="228" width="160" height="8" fill="{p["wood_2"]}"/>'
        f'</g>',
        pixel_sprite(SPRITE_SKILL_TOWER, sp, 466, 72, 9, cls="bob"),
    ])
    (ASSETS / f"project-skill-path-{mode}.svg").write_text(
        svg_wrap(w, h, "Skill Path AI: 3-star TypeScript career roadmap engine", style, body),
        encoding="utf-8",
    )

    # Solar System AR (498x296, 41.5%)
    w, h = 498, 296
    t1, _ = pixel_tag(32, 198, "TypeScript", p)
    body = "\n".join([
        jrpg_frame(w, h, p, u=4),
        f'  <text x="32" y="48" font-family="{MONO}" font-size="12" font-weight="700" fill="{p["gold"]}">WEBAR · A-FRAME · AR.JS</text>',
        f'  <text x="32" y="88" font-family="{SERIF}" font-size="28" font-weight="700" fill="{p["text"]}">Solar System AR</text>',
        f'  <text x="32" y="122" font-family="{SANS}" font-size="15" fill="{p["sub"]}">Browser learning tool</text>',
        f'  <text x="32" y="145" font-family="{SANS}" font-size="15" fill="{p["sub"]}">uniting product UI with</text>',
        f'  <text x="32" y="168" font-family="{SANS}" font-size="15" fill="{p["sub"]}">3D augmented reality.</text>',
        t1,
        f'  <text x="32" y="256" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{p["ember"]}">Inspect repository</text>',
        pixel_chevron(184, 246, p["ember"]),
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="282" y="64" width="184" height="176" fill="{p["frame_in"]}"/>'
        f'<rect x="286" y="68" width="176" height="168" fill="{p["bg_deep"]}"/>'
        f'</g>',
        pixel_sprite(SPRITE_ORRERY, sp, 298, 102, 8, cls="bob"),
    ])
    (ASSETS / f"project-solar-ar-{mode}.svg").write_text(
        svg_wrap(w, h, "Solar System AR: WebAR browser learning tool", style, body),
        encoding="utf-8",
    )

    # Row 3 (3 x 380x236, 32.2%)
    small_cards = [
        (
            "project-press-release",
            "Press Release",
            "Generator",
            ("Turns structured 5W+1H field notes", "into consistent press release drafts."),
            ["TypeScript"],
            SPRITE_QUILL,
        ),
        (
            "project-fresh-fish",
            "Fresh Fish",
            "E-Commerce",
            ("Online storefront and order workflow", "built with Laravel, Blade, and MySQL."),
            ["Laravel", "MySQL", "Blade"],
            SPRITE_FISH_CRATE,
        ),
        (
            "project-hmti",
            "HMTI",
            "Margonda",
            ("Public website for the Informatics", "Student Association, UBSI Margonda."),
            ["TypeScript"],
            SPRITE_BANNER,
        ),
    ]
    w, h = 380, 236
    for slug, title1, title2, lines, tags, spr in small_cards:
        tag_svg = []
        tx = 26
        for tg in tags:
            s, tw = pixel_tag(tx, 152, tg, p)
            tag_svg.append(s)
            tx += tw + 8
        body = "\n".join([
            jrpg_frame(w, h, p, u=3),
            f'  <text x="26" y="46" font-family="{SERIF}" font-size="21" font-weight="700" fill="{p["text"]}">{esc(title1)}</text>',
            f'  <text x="26" y="70" font-family="{SERIF}" font-size="21" font-weight="700" fill="{p["text"]}">{esc(title2)}</text>',
            f'  <text x="26" y="106" font-family="{SANS}" font-size="13.5" fill="{p["sub"]}">{esc(lines[0])}</text>',
            f'  <text x="26" y="126" font-family="{SANS}" font-size="13.5" fill="{p["sub"]}">{esc(lines[1])}</text>',
            *tag_svg,
            f'  <text x="26" y="206" font-family="{MONO}" font-size="12" font-weight="700" fill="{p["ember"]}">Inspect repository</text>',
            pixel_chevron(168, 196, p["ember"]),
            # Pixel sprite socket top-right
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="276" y="22" width="78" height="72" fill="{p["frame_in"]}"/>'
            f'<rect x="279" y="25" width="72" height="66" fill="{p["bg_deep"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, 286, 30, 4, cls="bob"),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(
            svg_wrap(w, h, f"{title1} {title2}: {' '.join(lines)}", style, body),
            encoding="utf-8",
        )


# ---------------------------------------------------------------------------
# 6. STACK & LANGUAGE GRIMOIRE (1200x360)
# ---------------------------------------------------------------------------
def build_stack_monument(mode: str) -> None:
    p = theme(mode)
    w, h = 1200, 360
    langs = [
        ("TS", 9, p["ember"], p["gold_hi"]),
        ("JS", 4, p["gold"], p["brass_hi"]),
        ("PY", 2, p["teal"], p["page"]),
        ("CSS", 2, p["steel_2"], p["steel_3"]),
        ("PHP", 1, p["crimson"], p["ember"]),
        ("BLD", 1, p["brass"], p["brass_hi"]),
        ("HTML", 1, p["wood_3"], p["brass"]),
    ]
    stacks = [
        ("01", "Backend systems", "Laravel 12 · PHP · REST API · PostgreSQL · MySQL"),
        ("02", "Product interface", "TypeScript · React · Next.js · Tailwind CSS"),
        ("03", "Workflow & ops", "Git · GitHub Actions · Laravel Reverb · Postman"),
        ("04", "Extending next", "Supabase · Realtime systems · Automated testing"),
    ]
    parts = [
        jrpg_frame(w, h, p, u=4),
        # Center vertical brass/stone divider
        f'  <g shape-rendering="crispEdges"><rect x="612" y="28" width="2" height="304" fill="{p["divider"]}"/><rect x="612" y="28" width="2" height="34" fill="{p["brass"]}"/></g>',
        # Left Header: Language distribution
        f'  <text x="42" y="54" font-family="{SERIF}" font-size="20" font-weight="700" fill="{p["text"]}">Language distribution</text>',
        f'  <text x="580" y="54" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">20 original repos (22 public)</text>',
        # Right Header: Working grimoire
        f'  <text x="646" y="54" font-family="{SERIF}" font-size="20" font-weight="700" fill="{p["text"]}">Working grimoire</text>',
        f'  <text x="1156" y="54" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{p["ember"]}">Daily tools</text>',
        # Pixel stepped stone baseline for pillars
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="42" y="274" width="538" height="6" fill="{p["wood_2"]}"/>'
        f'<rect x="42" y="274" width="538" height="2" fill="{p["brass"]}"/>'
        f'</g>',
    ]

    # Stepped pixel pillars
    for idx, (code, count, col, hi) in enumerate(langs):
        px = 68 + idx * 72
        bh = 24 + int((count / 9.0) * 144)
        by = 274 - bh
        parts.extend([
            f'  <g shape-rendering="crispEdges">',
            f'    <rect x="{px - 2}" y="{by - 2}" width="44" height="{bh + 2}" fill="{p["frame_out"]}"/>',
            f'    <rect x="{px}" y="{by}" width="40" height="{bh}" fill="{col}"/>',
            f'    <rect x="{px}" y="{by}" width="10" height="{bh}" fill="{hi}" opacity="0.35"/>',
            f'    <rect x="{px - 4}" y="{by - 6}" width="48" height="8" fill="{p["brass"]}"/>',
            f'    <rect x="{px - 2}" y="{by - 4}" width="44" height="4" fill="{p["brass_hi"]}"/>',
            f'  </g>',
            f'  <text x="{px + 20}" y="{by - 14}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{p["text"]}">{count}</text>',
            f'  <text x="{px + 20}" y="298" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{p["sub"]}">{code}</text>',
        ])
    parts.append(
        f'  <text x="42" y="328" font-family="{MONO}" font-size="11" fill="{p["mut"]}">Source: github.com/Sutannn13 public original repositories · Verified Dec 2026</text>'
    )

    # Right stack rows
    for idx, (num, title, items) in enumerate(stacks):
        ry = 104 + idx * 62
        parts.extend([
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="646" y="{ry - 18}" width="32" height="24" fill="{p["brass"]}"/>'
            f'<rect x="648" y="{ry - 16}" width="28" height="20" fill="{p["bg_deep"]}"/>'
            f'</g>',
            f'  <text x="662" y="{ry - 2}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{p["gold"]}">{num}</text>',
            f'  <text x="692" y="{ry - 2}" font-family="{SERIF}" font-size="17" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="692" y="{ry + 20}" font-family="{MONO}" font-size="12.5" fill="{p["sub"]}">{esc(items)}</text>',
        ])
        if idx < len(stacks) - 1:
            parts.append(f'  <g shape-rendering="crispEdges"><rect x="646" y="{ry + 33}" width="510" height="1" fill="{p["divider"]}"/></g>')

    (ASSETS / f"stack-monument-{mode}.svg").write_text(
        svg_wrap(w, h, "Language distribution and Working Grimoire stack", "", "\n".join(parts)),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 7. GUILD RECORD / CREDENTIALS (1200x308)
# ---------------------------------------------------------------------------
def build_track_record(mode: str) -> None:
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 308
    records = [
        (44, 42, "2nd Place, UBSI West Java IT Bootcamp", "Built the Trash Point web application from data model", "to deployed competition demo.", SPRITE_TROPHY),
        (620, 42, "Registered HKI Copyright Inventor", "Officially recorded intellectual property registration", "for the Trash Point software application.", SPRITE_HKI_SCROLL),
        (44, 174, "SINTA 2 Research Contributor", "Co-authored the SALI App research publication in the", "nationally accredited JITK journal.", SPRITE_GRIMOIRE),
        (620, 174, "MikroTik MTCNA & Cisco Networking", "Certified in MikroTik network administration and", "Cisco Networking fundamentals.", SPRITE_BEACON),
    ]
    parts = [
        jrpg_frame(w, h, p, u=4),
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="600" y="28" width="2" height="252" fill="{p["divider"]}"/>'
        f'<rect x="34" y="153" width="1132" height="2" fill="{p["divider"]}"/>'
        f'</g>',
    ]
    for rx, ry, title, l1, l2, spr in records:
        parts.extend([
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{rx}" y="{ry + 8}" width="76" height="76" fill="{p["frame_in"]}"/>'
            f'<rect x="{rx + 3}" y="{ry + 11}" width="70" height="70" fill="{p["bg_deep"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, rx + 10, ry + 18, 4),
            f'  <text x="{rx + 96}" y="{ry + 30}" font-family="{SERIF}" font-size="18.5" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="{rx + 96}" y="{ry + 55}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l1)}</text>',
            f'  <text x="{rx + 96}" y="{ry + 76}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l2)}</text>',
        ])
    (ASSETS / f"track-record-{mode}.svg").write_text(
        svg_wrap(w, h, "Guild Record: Bootcamp, HKI Copyright, SINTA 2 publication, MikroTik and Cisco", "", "\n".join(parts)),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 8. FOOTER WITH PIXEL OBSERVATORY PARAPET & STARGAZING PIXEL CAT (1200x240)
# ---------------------------------------------------------------------------
def build_footer(mode: str) -> None:
    p = theme(mode)
    w, h = 1200, 240
    style = ".tw { animation: tw 3.4s steps(2) infinite; } .tw2 { animation: tw 4.2s steps(2) 1.5s infinite; } @keyframes tw { 0%,100% { opacity: 0.35; } 50% { opacity: 1; } }"

    cat_sil = [
        ".#..#.",
        "######",
        "######",
        ".####.",
        ".####.#",
        "######.",
        "#####..",
    ]
    cat_pal = {"#": p["cat_2"] if mode == "dark" else p["wood_0"]}

    parts = [
        jrpg_frame(w, h, p, u=4),
        # Horizon twilight / parchment ridge band inside lower part of footer
        f'  <g shape-rendering="crispEdges">',
        f'    <rect x="16" y="164" width="1168" height="60" fill="{p["bg_deep"]}"/>',
        # Stepped observatory battlement / parapet silhouette
        f'    <rect x="16" y="204" width="1168" height="20" fill="{p["hill_1"]}"/>',
        f'    <rect x="16" y="196" width="160" height="12" fill="{p["hill_2"]}"/>',
        f'    <rect x="240" y="192" width="220" height="16" fill="{p["hill_2"]}"/>',
        f'    <rect x="760" y="192" width="240" height="16" fill="{p["hill_2"]}"/>',
        f'    <rect x="1040" y="196" width="144" height="12" fill="{p["hill_2"]}"/>',
        # Tiny castle crenellations
        f'    <rect x="52" y="188" width="16" height="8" fill="{p["hill_2"]}"/>',
        f'    <rect x="84" y="188" width="16" height="8" fill="{p["hill_2"]}"/>',
        f'    <rect x="1084" y="188" width="16" height="8" fill="{p["hill_2"]}"/>',
        f'    <rect x="1116" y="188" width="16" height="8" fill="{p["hill_2"]}"/>',
    ]
    # Twinkling stars (dark) or warm pixel sun-motes (light)
    for sx, sy, cls in ((120, 46, "tw"), (210, 68, "tw2"), (980, 48, "tw2"), (1076, 66, "tw"), (1026, 178, "tw")):
        parts.append(f'    <rect class="{cls}" x="{sx}" y="{sy}" width="4" height="4" fill="{p["gold"]}"/>')
    parts.append("  </g>")
    # Cute little stargazing pixel cat silhouette perched on the right parapet!
    parts.append(pixel_sprite(cat_sil, cat_pal, 926, 171, 3))

    parts.extend([
        f'  <text x="600" y="70" text-anchor="middle" font-family="{SERIF}" font-size="29" font-weight="700" fill="{p["text"]}">Observe the problem · Design the flow · Ship the system</text>',
        f'  <text x="600" y="108" text-anchor="middle" font-family="{SANS}" font-size="15.5" fill="{p["sub"]}">Web Developer Intern at PT Kamiko Cipta Solusi. Open to focused product collaborations and technical discussions.</text>',
        f'  <text x="600" y="140" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{p["mut"]}">Sutan Arlie Johan · Depok, Indonesia · sutanarliejohan@gmail.com</text>',
    ])
    (ASSETS / f"footer-{mode}.svg").write_text(
        svg_wrap(w, h, "Footer: Observe the problem, Design the flow, Ship the system", style, "\n".join(parts)),
        encoding="utf-8",
    )


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        build_command_buttons(mode)
        build_architecture(mode)
        build_sections(mode)
        build_wide_buttons(mode)
        build_project_cards(mode)
        build_stack_monument(mode)
        build_track_record(mode)
        build_footer(mode)
    count = len([f for f in ASSETS.glob("*.svg") if not f.name.startswith("snake-")])
    print(f"Generated {count} dual-theme High-Bit JRPG pixel SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
