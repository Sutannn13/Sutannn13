#!/usr/bin/env python3
"""Generate 24 machined Double-Bezel HD-2D pixel-craft SVGs into assets/rpg-v4/.

Design upgrades (gpt-taste + high-end-visual-design + superior-ui):
  - Double-Bezel nested architectural shells (outer obsidian/parchment rim + inner specular core)
  - Button-in-Button trailing circular/octagonal arrow islands on Navigation & Wide CTAs
  - Clean editorial fantasy chapter headers with isometric pixel crests (zero cheap 01/02/03/04 meta-labels)
  - Guild Record 2x2 gallery with recessed isometric relic pedestals and woven tapestry depth
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "rpg-v4"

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
            "bg_hi": "#1c2234",
            "bg_deep": "#0d111b",
            "bg_shell": "#101420",
            "frame_out": "#06080e",
            "frame_hi": "#566485",
            "frame_mid": "#343e57",
            "frame_lo": "#202739",
            "frame_in": "#090c14",
            "inner_hi": "#2d3750",
            "inner_lo": "#0d111b",
            "brass_hi": "#fff0b5",
            "brass": "#dba446",
            "brass_lo": "#875c1d",
            "text": "#f5eedc",
            "sub": "#c4bba7",
            "mut": "#9a9384",
            "gold": "#f0b954",
            "gold_hi": "#fff2c2",
            "ember": "#e57a52",
            "emerald": "#68c992",
            "emerald_bg": "#162c24",
            "divider": "#28324a",
            "wood_0": "#211310",
            "wood_1": "#3a2218",
            "wood_2": "#5c3622",
            "wood_3": "#9c643c",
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
        "frame_out": "#4a331d",
        "frame_hi": "#b08a5d",
        "frame_mid": "#8c6840",
        "frame_lo": "#694a2b",
        "frame_in": "#3d2916",
        "inner_hi": "#fffdf7",
        "inner_lo": "#d9cab0",
        "brass_hi": "#fae093",
        "brass": "#c48a2b",
        "brass_lo": "#784e14",
        "text": "#1b1611",
        "sub": "#473c30",
        "mut": "#615344",
        "gold": "#8c5611",
        "gold_hi": "#c78524",
        "ember": "#ad3f18",
        "emerald": "#1c6940",
        "emerald_bg": "#dfede3",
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


def double_bezel_frame(
    w: int,
    h: int,
    p: dict[str, str],
    u: int = 2,
    accent_border: bool = False,
    mid_clasp: bool = False,
    fill_ref: str | None = None,
) -> str:
    """Machined Double-Bezel architectural shell with nested inner specular rim and gilded corner filigree."""
    hi = p["brass"] if accent_border else p["frame_hi"]
    lo = p["brass_lo"] if accent_border else p["frame_lo"]
    bg_fill = fill_ref if fill_ref else p["bg"]
    pad = u * 3
    parts = [
        f'  <g shape-rendering="crispEdges">',
        # Outer machined shell backdrop
        f'    <rect x="{2*u}" y="{u}" width="{w - 4*u}" height="{h - 2*u}" fill="{p["bg_shell"]}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{w - 2*u}" height="{h - 4*u}" fill="{p["bg_shell"]}"/>',
        # Outer pixel chamfer outline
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
        # Outer metallic bezel bevel
        f'    <rect x="{3*u}" y="{u}" width="{w - 6*u}" height="{u}" fill="{hi}"/>',
        f'    <rect x="{u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{hi}"/>',
        f'    <rect x="{3*u}" y="{h - 2*u}" width="{w - 6*u}" height="{u}" fill="{lo}"/>',
        f'    <rect x="{w - 2*u}" y="{3*u}" width="{u}" height="{h - 6*u}" fill="{lo}"/>',
        # Inner recessed Double-Bezel core container
        f'    <rect x="{pad}" y="{pad}" width="{w - 2*pad}" height="{h - 2*pad}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{pad + u}" y="{pad + u}" width="{w - 2*pad - 2*u}" height="{h - 2*pad - 2*u}" fill="{bg_fill}"/>',
        # Top inner specular 1px rim highlight + bottom floor shadow
        f'    <rect x="{pad + u}" y="{pad + u}" width="{w - 2*pad - 2*u}" height="{u}" fill="{p["inner_hi"]}"/>',
        f'    <rect x="{pad + u}" y="{h - pad - 2*u}" width="{w - 2*pad - 2*u}" height="{u}" fill="{p["inner_lo"]}"/>',
    ]
    # 4 corner machined brass brackets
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
        ])
    if mid_clasp:
        mx = w // 2
        for yy in (u, h - 2 * u):
            parts.extend([
                f'    <rect x="{mx - 2*u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
                f'    <rect x="{mx - u}" y="{yy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
                f'    <rect x="{mx}" y="{yy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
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


def trailing_arrow_island(cx: int, cy: int, p: dict[str, str], primary: bool = False, cls: str = "") -> str:
    """Button-in-Button machined octagonal trailing icon island."""
    rim = p["brass"] if primary else p["frame_hi"]
    core = p["bg_deep"] if primary else p["pill_bg"]
    arrow_c = p["gold_hi"] if (primary and p["mode"] == "dark") else (p["gold"] if primary else p["sub"])
    parts = [
        f'  <g shape-rendering="crispEdges">',
        f'    <rect x="{cx - 12}" y="{cy - 14}" width="24" height="28" fill="{p["frame_out"]}"/>',
        f'    <rect x="{cx - 14}" y="{cy - 12}" width="28" height="24" fill="{p["frame_out"]}"/>',
        f'    <rect x="{cx - 10}" y="{cy - 12}" width="20" height="24" fill="{rim}"/>',
        f'    <rect x="{cx - 12}" y="{cy - 10}" width="24" height="20" fill="{rim}"/>',
        f'    <rect x="{cx - 8}" y="{cy - 10}" width="16" height="20" fill="{core}"/>',
        f'    <rect x="{cx - 10}" y="{cy - 8}" width="20" height="16" fill="{core}"/>',
        f'    <rect x="{cx - 8}" y="{cy - 10}" width="16" height="2" fill="{p["brass_hi"] if primary else p["inner_hi"]}"/>',
        f'  </g>',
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
SPRITE_ISO_DIAMOND = [
    "....00....", "...0HH0...", "..0HggH0..", ".0Hggggg0.",
    "0HggTTggb0", "0gggTTggb0", ".0gggggb0.", "..0ggbb0..",
    "...0bb0...", "....00....",
]


def sprite_palette(p: dict[str, str]) -> dict[str, str]:
    return {
        "0": p["frame_out"], "1": p["steel_0"], "2": p["steel_1"], "3": p["steel_2"],
        "b": p["brass_lo"], "g": p["brass"], "H": p["brass_hi"],
        "r": p["ember"], "R": p["crimson"], "w": p["wood_1"], "W": p["wood_3"],
        "p": p["page"], "T": p["teal"],
    }


def build_command_buttons(mode: str) -> None:
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 264, 78
    items = [
        ("btn-portfolio", "Portfolio", "sutan.dev", SPRITE_COMPASS, True),
        ("btn-repos", "Repositories", "22 public", SPRITE_CHEST, False),
        ("btn-linkedin", "LinkedIn", "Guild profile", SPRITE_SHIELD, False),
        ("btn-email", "Email", "Send raven", SPRITE_LETTER, False),
    ]
    defs = (
        f'    <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</linearGradient>'
    )
    style = (
        ".bob { animation: bob 4.0s steps(2) infinite; }\n"
        ".glint { animation: gl 3.2s steps(2) infinite; }\n"
        "@keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-2px); } }\n"
        "@keyframes gl { 0%,100% { opacity: 0.45; } 50% { opacity: 1; } }"
    )
    for slug, title, sub, spr, primary in items:
        body = "\n".join([
            double_bezel_frame(w, h, p, u=2, accent_border=primary, fill_ref="url(#bgGrad)"),
            # Recessed 3D isometric icon alcove
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="16" y="17" width="44" height="44" fill="{p["frame_in"]}"/>'
            f'<rect x="18" y="19" width="40" height="40" fill="{p["bg_deep"]}"/>'
            f'<rect x="18" y="19" width="40" height="2" fill="{p["brass_lo"]}"/>'
            f'<rect x="18" y="19" width="4" height="4" fill="{p["brass_hi"]}"/>'
            f'<rect x="54" y="55" width="4" height="4" fill="{p["brass"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, 20, 21, 3, cls="bob"),
            f'  <text x="70" y="36" font-family="{SERIF}" font-size="16" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="70" y="54" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">{esc(sub)}</text>',
            trailing_arrow_island(w - 28, h // 2, p, primary=primary, cls="glint"),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{title}: {sub}", style, defs, body), encoding="utf-8")


def build_sections(mode: str) -> None:
    """Clean editorial fantasy chapter dividers with 3D isometric pixel diamond crests (zero cheap numbered meta-labels)."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 56
    style = ".shimmer { animation: sh 3.6s steps(2) infinite; } @keyframes sh { 0%,100% { opacity: 0.55; } 50% { opacity: 1; } }"
    sections = [
        ("section-work", "Selected Quests", "6 VERIFIED BUILDS · 1 LIVE REALM"),
        ("section-activity", "Activity & Grimoire", "DAILY CHRONICLE · 20 ORIGINAL REPOS"),
        ("section-record", "Guild Record", "BOOTCAMP · HKI · SINTA 2 · CERTS"),
    ]
    for slug, heading, meta in sections:
        body = "\n".join([
            # Machined isometric diamond crest housing
            f'  <g shape-rendering="crispEdges">',
            f'    <rect x="0" y="10" width="34" height="34" fill="{p["frame_out"]}"/>',
            f'    <rect x="2" y="12" width="30" height="30" fill="{p["bg_deep"]}"/>',
            f'    <rect x="2" y="12" width="30" height="2" fill="{p["brass"]}"/>',
            f'    <rect x="2" y="12" width="4" height="4" fill="{p["brass_hi"]}"/>',
            f'    <rect x="28" y="38" width="4" height="4" fill="{p["brass_lo"]}"/>',
            # Precision machined brass horizon rule
            f'    <rect x="0" y="50" width="1200" height="2" fill="{p["divider"]}"/>',
            f'    <rect x="0" y="48" width="210" height="4" fill="{p["brass"]}"/>',
            f'    <rect x="210" y="48" width="16" height="4" fill="{p["brass_hi"]}"/>',
            f'    <rect x="1184" y="48" width="16" height="4" fill="{p["brass_lo"]}"/>',
            f'  </g>',
            pixel_sprite(SPRITE_ISO_DIAMOND, sp, 7, 17, 2, cls="shimmer"),
            f'  <text x="48" y="35" font-family="{SERIF}" font-size="26" font-weight="700" fill="{p["text"]}">{esc(heading)}</text>',
            f'  <text x="1196" y="33" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="0.8" fill="{p["mut"]}">{esc(meta)}</text>',
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{heading} ({meta})", style, "", body), encoding="utf-8")


def build_wide_buttons(mode: str) -> None:
    """Machined Double-Bezel Button-in-Button CTA bars with trailing arrow islands."""
    p = theme(mode)
    w, h = 580, 66
    defs = (
        f'    <linearGradient id="btnGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</linearGradient>'
    )
    style = ".pulse { animation: pl 2.8s steps(2) infinite; } @keyframes pl { 0%,100% { opacity: 0.45; } 50% { opacity: 1; } }"
    buttons = [
        ("btn-maus-live", "Open maukitchen.my.id", "LIVE REALM", True),
        ("btn-maus-source", "Inspect Mau's Kitchen source", "GITHUB REPO", False),
        ("btn-contact-email", "Send a message", "EMAIL DIRECT", True),
        ("btn-contact-linkedin", "Connect on LinkedIn", "LINKEDIN", False),
    ]
    for slug, label, badge, primary in buttons:
        b_col = p["emerald"] if slug == "btn-maus-live" else (p["gold"] if primary else p["mut"])
        b_bg = p["emerald_bg"] if slug == "btn-maus-live" else p["bg_deep"]
        bw = len(badge) * 8 + 24
        bx = w - bw - 62
        body = "\n".join([
            double_bezel_frame(w, h, p, u=2, accent_border=primary, fill_ref="url(#btnGrad)"),
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="24" y="29" width="8" height="8" fill="{p["gold"] if primary else p["frame_hi"]}"/>'
            f'<rect class="pulse" x="26" y="31" width="4" height="4" fill="{p["brass_hi"] if primary else p["bg"]}"/>'
            f'</g>',
            f'  <text x="44" y="38" font-family="{SERIF}" font-size="17" font-weight="700" fill="{p["text"]}">{esc(label)}</text>',
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{bx}" y="21" width="{bw}" height="24" fill="{b_col}"/>'
            f'<rect x="{bx + 2}" y="23" width="{bw - 4}" height="20" fill="{b_bg}"/>'
            f'</g>',
            f'  <text x="{bx + bw // 2}" y="37" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{b_col}">{esc(badge)}</text>',
            trailing_arrow_island(w - 32, h // 2, p, primary=primary, cls="pulse" if primary else ""),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{label} ({badge})", style, defs, body), encoding="utf-8")


def build_track_record(mode: str) -> None:
    """Guild Record machined Double-Bezel 2x2 relic gallery with 3D-shaded isometric pedestals."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 316
    defs = (
        f'    <radialGradient id="hallGlow" cx="50%" cy="50%" r="65%">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</radialGradient>\n'
        f'    <pattern id="lattice" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M12 0 L24 12 L12 24 L0 12 Z" fill="none" stroke="{p["grid_dot"]}" stroke-width="1" opacity="0.22"/>'
        f'</pattern>'
    )
    style = (
        ".bob { animation: bob 4.2s steps(2) infinite; }\n"
        ".tw { animation: tw 3.0s steps(2) infinite; }\n"
        "@keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-3px); } }\n"
        "@keyframes tw { 0%,100% { opacity: 0.3; } 50% { opacity: 1; } }"
    )
    records = [
        (44, 42, "2nd Place, UBSI West Java IT Bootcamp", "Built the Trash Point web application from data model", "to deployed competition demo.", SPRITE_TROPHY),
        (624, 42, "Registered HKI Copyright Inventor", "Officially recorded intellectual property registration", "for the Trash Point software application.", SPRITE_HKI_SCROLL),
        (44, 178, "SINTA 2 Research Contributor", "Co-authored the SALI App research publication in the", "nationally accredited JITK journal.", SPRITE_GRIMOIRE),
        (624, 178, "MikroTik MTCNA & Cisco Networking", "Certified in MikroTik network administration and", "Cisco Networking fundamentals.", SPRITE_BEACON),
    ]
    parts = [
        double_bezel_frame(w, h, p, u=3, mid_clasp=True, fill_ref="url(#hallGlow)"),
        f'  <rect x="18" y="18" width="1164" height="280" fill="url(#lattice)"/>',
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="600" y="28" width="2" height="260" fill="{p["divider"]}"/>'
        f'<rect x="34" y="157" width="1132" height="2" fill="{p["divider"]}"/>'
        f'<rect x="593" y="150" width="16" height="16" fill="{p["frame_out"]}"/>'
        f'<rect x="595" y="152" width="12" height="12" fill="{p["brass"]}"/>'
        f'<rect x="598" y="155" width="6" height="6" fill="{p["brass_hi"]}"/>'
        f'</g>',
    ]
    for rx, ry, title, l1, l2, spr in records:
        parts.extend([
            # Double-bezel recessed 3D relic pedestal alcove
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{rx}" y="{ry + 6}" width="82" height="82" fill="{p["frame_out"]}"/>'
            f'<rect x="{rx + 2}" y="{ry + 8}" width="78" height="78" fill="{p["frame_mid"]}"/>'
            f'<rect x="{rx + 4}" y="{ry + 10}" width="74" height="74" fill="{p["bg_deep"]}"/>'
            f'<rect x="{rx + 4}" y="{ry + 10}" width="74" height="2" fill="{p["brass"]}"/>'
            # 3D isometric stone plinth shadow inside pedestal
            f'<rect x="{rx + 18}" y="{ry + 71}" width="46" height="6" fill="{p["wood_2"]}"/>'
            f'<rect x="{rx + 22}" y="{ry + 69}" width="38" height="2" fill="{p["brass_lo"]}"/>'
            f'<rect x="{rx + 4}" y="{ry + 10}" width="6" height="6" fill="{p["brass_hi"]}"/>'
            f'<rect x="{rx + 72}" y="{ry + 78}" width="6" height="6" fill="{p["brass_lo"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, rx + 13, ry + 16, 4, cls="bob"),
            f'  <g class="tw" shape-rendering="crispEdges"><rect x="{rx + 68}" y="{ry + 16}" width="4" height="4" fill="{p["gold_hi"]}"/></g>',
            f'  <text x="{rx + 100}" y="{ry + 30}" font-family="{SERIF}" font-size="18.5" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="{rx + 100}" y="{ry + 55}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l1)}</text>',
            f'  <text x="{rx + 100}" y="{ry + 76}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l2)}</text>',
        ])
    (ASSETS / f"track-record-{mode}.svg").write_text(
        svg_wrap(w, h, "Guild Record: Bootcamp, HKI Copyright, SINTA 2 publication, MikroTik and Cisco", style, defs, "\n".join(parts)),
        encoding="utf-8",
    )


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        build_command_buttons(mode)
        build_sections(mode)
        build_wide_buttons(mode)
        build_track_record(mode)
    count = len([f for f in ASSETS.glob("*.svg") if not f.name.startswith("snake-")])
    print(f"Generated {count} Double-Bezel HD-2D SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
