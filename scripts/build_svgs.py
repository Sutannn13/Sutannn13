#!/usr/bin/env python3
"""Generate 26 richly textured High-Bit JRPG pixel-craft SVGs into assets/rpg-v3/.

Breaks flat-box monotony with:
  - Open Illuminated Grimoire / Spellbook spine & crimson-gold bookmark ribbon (stack-monument)
  - Guild Hall tapestry-textured Trophy Plaque with gilded cross-emblem (track-record)
  - Nested-enclosure brass-riveted Command Bar & wide CTA plaques with animated pixel glints
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "rpg-v3"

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
            "bg_hi": "#1b2133",
            "bg_deep": "#0e111a",
            "bg_panel": "#181d2c",
            "frame_out": "#07090f",
            "frame_hi": "#556282",
            "frame_mid": "#353e56",
            "frame_lo": "#22293b",
            "frame_in": "#0a0d14",
            "inner_hi": "#293248",
            "inner_lo": "#0e121c",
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
        }
    return {
        "mode": "light",
        "bg": "#f6efe0",
        "bg_hi": "#fcf7ec",
        "bg_deep": "#ebe1cc",
        "bg_panel": "#faf4e8",
        "frame_out": "#4a331d",
        "frame_hi": "#b08a5d",
        "frame_mid": "#8c6840",
        "frame_lo": "#694a2b",
        "frame_in": "#3d2916",
        "inner_hi": "#fffbf2",
        "inner_lo": "#ded1b6",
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


def jrpg_frame(w: int, h: int, p: dict[str, str], u: int = 3, accent_border: bool = False, mid_clasp: bool = False, fill_ref: str | None = None) -> str:
    hi = p["brass"] if accent_border else p["frame_hi"]
    lo = p["brass_lo"] if accent_border else p["frame_lo"]
    bg_fill = fill_ref if fill_ref else p["bg"]
    parts = [
        f'  <g shape-rendering="crispEdges">',
        f'    <rect x="{3*u}" y="{u}" width="{w - 6*u}" height="{h - 2*u}" fill="{bg_fill}"/>',
        f'    <rect x="{u}" y="{3*u}" width="{w - 2*u}" height="{h - 6*u}" fill="{bg_fill}"/>',
        f'    <rect x="{2*u}" y="{2*u}" width="{w - 4*u}" height="{h - 4*u}" fill="{bg_fill}"/>',
        f'    <rect x="{4*u}" y="0" width="{w - 8*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{4*u}" y="{h - u}" width="{w - 8*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="0" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{2*u}" y="{u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{2*u}" width="{u}" height="{2*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 4*u}" y="{u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{2*u}" width="{u}" height="{2*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{2*u}" y="{h - 2*u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{u}" y="{h - 4*u}" width="{u}" height="{2*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 4*u}" y="{h - 2*u}" width="{2*u}" height="{u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{w - 2*u}" y="{h - 4*u}" width="{u}" height="{2*u}" fill="{p["frame_out"]}"/>',
        f'    <rect x="{4*u}" y="{u}" width="{w - 8*u}" height="{u}" fill="{hi}"/>',
        f'    <rect x="{u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{hi}"/>',
        f'    <rect x="{4*u}" y="{2*u}" width="{w - 8*u}" height="{u}" fill="{p["frame_mid"]}"/>',
        f'    <rect x="{2*u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{p["frame_mid"]}"/>',
        f'    <rect x="{4*u}" y="{h - 2*u}" width="{w - 8*u}" height="{u}" fill="{lo}"/>',
        f'    <rect x="{w - 2*u}" y="{4*u}" width="{u}" height="{h - 8*u}" fill="{lo}"/>',
        f'    <rect x="{5*u}" y="{3*u}" width="{w - 10*u}" height="{u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{5*u}" y="{h - 4*u}" width="{w - 10*u}" height="{u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{3*u}" y="{5*u}" width="{u}" height="{h - 10*u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{w - 4*u}" y="{5*u}" width="{u}" height="{h - 10*u}" fill="{p["frame_in"]}"/>',
        f'    <rect x="{5*u}" y="{4*u}" width="{w - 10*u}" height="{u}" fill="{p["inner_hi"]}"/>',
        f'    <rect x="{5*u}" y="{h - 5*u}" width="{w - 10*u}" height="{u}" fill="{p["inner_lo"]}"/>',
    ]
    for cx, cy, dx, dy in (
        (2 * u, 2 * u, u, u),
        (w - 3 * u, 2 * u, -u, u),
        (2 * u, h - 3 * u, u, -u),
        (w - 3 * u, h - 3 * u, -u, -u),
    ):
        parts.extend([
            f'    <rect x="{cx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
            f'    <rect x="{cx + dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
            f'    <rect x="{cx}" y="{cy + dy}" width="{u}" height="{u}" fill="{p["brass_hi"]}"/>',
            f'    <rect x="{cx + dx}" y="{cy + dy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
            f'    <rect x="{cx + 2*dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
            f'    <rect x="{cx}" y="{cy + 2*dy}" width="{u}" height="{u}" fill="{p["brass"]}"/>',
            f'    <rect x="{cx + 3*dx}" y="{cy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
            f'    <rect x="{cx}" y="{cy + 3*dy}" width="{u}" height="{u}" fill="{p["brass_lo"]}"/>',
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


def pixel_chevron(x: int, y: int, col: str, cls: str = "") -> str:
    return pixel_sprite(["#..", "##.", "###", "##.", "#.."], {"#": col}, x, y, 2, cls=cls)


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
    w, h = 260, 76
    items = [
        ("btn-portfolio", "Portfolio", "sutan.dev", SPRITE_COMPASS),
        ("btn-repos", "Repositories", "22 public", SPRITE_CHEST),
        ("btn-linkedin", "LinkedIn", "Guild profile", SPRITE_SHIELD),
        ("btn-email", "Email", "Send raven", SPRITE_LETTER),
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
        "@keyframes gl { 0%,100% { opacity: 0.35; } 50% { opacity: 1; } }"
    )
    for slug, title, sub, spr in items:
        body = "\n".join([
            jrpg_frame(w, h, p, u=2, fill_ref="url(#bgGrad)"),
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="16" y="16" width="44" height="44" fill="{p["frame_in"]}"/>'
            f'<rect x="18" y="18" width="40" height="40" fill="{p["bg_deep"]}"/>'
            f'<rect x="18" y="18" width="40" height="2" fill="{p["brass_lo"]}"/>'
            f'<rect x="18" y="18" width="4" height="4" fill="{p["brass_hi"]}"/>'
            f'<rect x="54" y="54" width="4" height="4" fill="{p["brass"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, 20, 20, 3, cls="bob"),
            f'  <text x="72" y="34" font-family="{SERIF}" font-size="16" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="72" y="53" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">{esc(sub)}</text>',
            pixel_chevron(232, 33, p["gold"], cls="glint"),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{title}: {sub}", style, defs, body), encoding="utf-8")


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
            f'    <rect x="0" y="11" width="48" height="30" fill="{p["frame_out"]}"/>',
            f'    <rect x="2" y="13" width="44" height="26" fill="{p["brass"]}"/>',
            f'    <rect x="4" y="15" width="40" height="22" fill="{p["bg_deep"]}"/>',
            f'    <rect x="2" y="13" width="4" height="4" fill="{p["brass_hi"]}"/>',
            f'    <rect x="42" y="35" width="4" height="4" fill="{p["brass_lo"]}"/>',
            f'    <rect x="0" y="49" width="1200" height="2" fill="{p["divider"]}"/>',
            f'    <rect x="0" y="47" width="180" height="4" fill="{p["brass"]}"/>',
            f'    <rect x="180" y="47" width="14" height="4" fill="{p["brass_hi"]}"/>',
            f'    <rect x="1186" y="47" width="14" height="4" fill="{p["brass_lo"]}"/>',
            f'  </g>',
            f'  <text x="24" y="31" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{p["gold"]}">{num}</text>',
            f'  <text x="62" y="35" font-family="{SERIF}" font-size="25" font-weight="700" fill="{p["text"]}">{esc(heading)}</text>',
            f'  <text x="1196" y="33" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{p["mut"]}">{esc(meta)}</text>',
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"Section {num}: {heading} ({meta})", "", "", body), encoding="utf-8")


def build_wide_buttons(mode: str) -> None:
    p = theme(mode)
    w, h = 580, 62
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
        bw = len(badge) * 8 + 22
        bx = w - bw - 48
        body = "\n".join([
            jrpg_frame(w, h, p, u=2, accent_border=primary, fill_ref="url(#btnGrad)"),
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="24" y="27" width="8" height="8" fill="{p["gold"] if primary else p["frame_hi"]}"/>'
            f'<rect class="pulse" x="26" y="29" width="4" height="4" fill="{p["brass_hi"] if primary else p["bg"]}"/>'
            f'</g>',
            f'  <text x="44" y="36" font-family="{SERIF}" font-size="17" font-weight="700" fill="{p["text"]}">{esc(label)}</text>',
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{bx}" y="19" width="{bw}" height="24" fill="{b_col}"/>'
            f'<rect x="{bx + 2}" y="21" width="{bw - 4}" height="20" fill="{b_bg}"/>'
            f'</g>',
            f'  <text x="{bx + bw // 2}" y="35" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{b_col}">{esc(badge)}</text>',
            pixel_chevron(w - 30, 26, p["gold"] if primary else p["mut"], cls="pulse" if primary else ""),
        ])
        (ASSETS / f"{slug}-{mode}.svg").write_text(svg_wrap(w, h, f"{label} ({badge})", style, defs, body), encoding="utf-8")


def build_stack_monument(mode: str) -> None:
    """Open Illuminated Grimoire / Twin-Page Spellbook layout with crimson-gold bookmark ribbon."""
    p = theme(mode)
    w, h = 1200, 368
    defs = (
        f'    <linearGradient id="leftPage" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["bg_hi"]}"/><stop offset="88%" stop-color="{p["bg"]}"/><stop offset="100%" stop-color="{p["bg_deep"]}"/>'
        f'</linearGradient>\n'
        f'    <linearGradient id="rightPage" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["bg_deep"]}"/><stop offset="12%" stop-color="{p["bg"]}"/><stop offset="100%" stop-color="{p["bg_hi"]}"/>'
        f'</linearGradient>\n'
        f'    <pattern id="starGrid" width="28" height="28" patternUnits="userSpaceOnUse">'
        f'<rect x="13" y="13" width="2" height="2" fill="{p["grid_dot"]}" opacity="0.32"/>'
        f'</pattern>'
    )
    style = ".tw { animation: tw 2.8s steps(2) infinite; } .tw2 { animation: tw 3.4s steps(2) 1.2s infinite; } @keyframes tw { 0%,100% { opacity: 0.25; } 50% { opacity: 1; } }"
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
        jrpg_frame(w, h, p, u=3, mid_clasp=True),
        # Twin open spellbook pages with subtle spine shadow & astral star-grid
        f'  <rect x="15" y="15" width="585" height="338" fill="url(#leftPage)"/>',
        f'  <rect x="600" y="15" width="585" height="338" fill="url(#rightPage)"/>',
        f'  <rect x="15" y="15" width="1170" height="338" fill="url(#starGrid)"/>',
        # Carved Book Spine + Crimson-Gold Bookmark Ribbon
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="596" y="15" width="8" height="338" fill="{p["frame_in"]}"/>'
        f'<rect x="598" y="15" width="4" height="338" fill="{p["wood_2"]}"/>'
        f'<rect x="599" y="15" width="2" height="338" fill="{p["brass_lo"]}"/>'
        # Hanging crimson bookmark ribbon with forked tail at top of spine
        f'<rect x="594" y="15" width="12" height="44" fill="{p["crimson_dk"]}"/>'
        f'<rect x="596" y="15" width="8" height="40" fill="{p["crimson"]}"/>'
        f'<rect x="599" y="15" width="2" height="36" fill="{p["brass_hi"]}"/>'
        f'<rect x="594" y="59" width="4" height="6" fill="{p["crimson"]}"/>'
        f'<rect x="602" y="59" width="4" height="6" fill="{p["crimson"]}"/>'
        f'</g>',
        f'  <text x="42" y="54" font-family="{SERIF}" font-size="20" font-weight="700" fill="{p["text"]}">Language distribution</text>',
        f'  <text x="568" y="54" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{p["mut"]}">20 original repos (22 public)</text>',
        f'  <text x="632" y="54" font-family="{SERIF}" font-size="20" font-weight="700" fill="{p["text"]}">Working grimoire</text>',
        f'  <text x="1156" y="54" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{p["ember"]}">Daily tools</text>',
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="40" y="72" width="530" height="210" fill="{p["bg_deep"]}"/>'
        f'<rect x="40" y="72" width="530" height="2" fill="{p["frame_lo"]}"/>'
        f'<rect x="40" y="276" width="530" height="6" fill="{p["wood_2"]}"/>'
        f'<rect x="40" y="276" width="530" height="2" fill="{p["brass"]}"/>'
        f'</g>',
    ]

    for idx, (code, count, col, hi) in enumerate(langs):
        px = 64 + idx * 71
        bh = 24 + int((count / 9.0) * 140)
        by = 276 - bh
        parts.extend([
            f'  <g shape-rendering="crispEdges">',
            f'    <rect x="{px - 2}" y="{by - 2}" width="44" height="{bh + 2}" fill="{p["frame_out"]}"/>',
            f'    <rect x="{px}" y="{by}" width="40" height="{bh}" fill="{col}"/>',
            f'    <rect x="{px}" y="{by}" width="10" height="{bh}" fill="{hi}" opacity="0.38"/>',
            f'    <rect x="{px + 34}" y="{by}" width="6" height="{bh}" fill="{p["frame_out"]}" opacity="0.28"/>',
            f'    <rect x="{px - 4}" y="{by - 6}" width="48" height="8" fill="{p["brass"]}"/>',
            f'    <rect x="{px - 2}" y="{by - 4}" width="44" height="4" fill="{p["brass_hi"]}"/>',
            f'  </g>',
            f'  <text x="{px + 20}" y="{by - 14}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{p["text"]}">{count}</text>',
            f'  <text x="{px + 20}" y="302" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{p["sub"]}">{code}</text>',
        ])
        if idx in (0, 1):
            cls = "tw" if idx == 0 else "tw2"
            parts.append(
                f'  <g class="{cls}" shape-rendering="crispEdges">'
                f'<rect x="{px + 36}" y="{by - 22}" width="4" height="4" fill="{p["gold_hi"]}"/>'
                f'<rect x="{px + 34}" y="{by - 20}" width="8" height="2" fill="{p["gold"]}"/>'
                f'</g>'
            )

    parts.append(
        f'  <text x="42" y="334" font-family="{MONO}" font-size="11" fill="{p["mut"]}">Source: github.com/Sutannn13 public original repositories · Verified Dec 2026</text>'
    )

    for idx, (num, title, items) in enumerate(stacks):
        ry = 108 + idx * 62
        parts.extend([
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="632" y="{ry - 18}" width="34" height="24" fill="{p["frame_out"]}"/>'
            f'<rect x="634" y="{ry - 16}" width="30" height="20" fill="{p["brass"]}"/>'
            f'<rect x="636" y="{ry - 14}" width="26" height="16" fill="{p["bg_deep"]}"/>'
            f'</g>',
            f'  <text x="649" y="{ry - 2}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{p["gold"]}">{num}</text>',
            f'  <text x="680" y="{ry - 2}" font-family="{SERIF}" font-size="17" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="680" y="{ry + 20}" font-family="{MONO}" font-size="12.5" fill="{p["sub"]}">{esc(items)}</text>',
        ])
        if idx < len(stacks) - 1:
            parts.append(f'  <g shape-rendering="crispEdges"><rect x="632" y="{ry + 33}" width="524" height="1" fill="{p["divider"]}"/></g>')

    (ASSETS / f"stack-monument-{mode}.svg").write_text(
        svg_wrap(w, h, "Illuminated Working Grimoire and Language Distribution", style, defs, "\n".join(parts)),
        encoding="utf-8",
    )


def build_track_record(mode: str) -> None:
    """Guild Hall Trophy Plaque with subtle woven lattice texture and gilded cross-medallion."""
    p = theme(mode)
    sp = sprite_palette(p)
    w, h = 1200, 308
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
        "@keyframes bob { 0%,100% { transform: translateY(0px); } 50% { transform: translateY(-2px); } }\n"
        "@keyframes tw { 0%,100% { opacity: 0.3; } 50% { opacity: 1; } }"
    )
    records = [
        (44, 42, "2nd Place, UBSI West Java IT Bootcamp", "Built the Trash Point web application from data model", "to deployed competition demo.", SPRITE_TROPHY),
        (624, 42, "Registered HKI Copyright Inventor", "Officially recorded intellectual property registration", "for the Trash Point software application.", SPRITE_HKI_SCROLL),
        (44, 174, "SINTA 2 Research Contributor", "Co-authored the SALI App research publication in the", "nationally accredited JITK journal.", SPRITE_GRIMOIRE),
        (624, 174, "MikroTik MTCNA & Cisco Networking", "Certified in MikroTik network administration and", "Cisco Networking fundamentals.", SPRITE_BEACON),
    ]
    parts = [
        jrpg_frame(w, h, p, u=3, mid_clasp=True, fill_ref="url(#hallGlow)"),
        f'  <rect x="15" y="15" width="1170" height="278" fill="url(#lattice)"/>',
        f'  <g shape-rendering="crispEdges">'
        f'<rect x="600" y="26" width="2" height="256" fill="{p["divider"]}"/>'
        f'<rect x="34" y="153" width="1132" height="2" fill="{p["divider"]}"/>'
        f'<rect x="594" y="147" width="14" height="14" fill="{p["frame_out"]}"/>'
        f'<rect x="596" y="149" width="10" height="10" fill="{p["brass"]}"/>'
        f'<rect x="598" y="151" width="6" height="6" fill="{p["brass_hi"]}"/>'
        f'</g>',
    ]
    for rx, ry, title, l1, l2, spr in records:
        parts.extend([
            f'  <g shape-rendering="crispEdges">'
            f'<rect x="{rx}" y="{ry + 8}" width="78" height="78" fill="{p["frame_in"]}"/>'
            f'<rect x="{rx + 3}" y="{ry + 11}" width="72" height="72" fill="{p["bg_deep"]}"/>'
            f'<rect x="{rx + 3}" y="{ry + 11}" width="6" height="6" fill="{p["brass"]}"/>'
            f'<rect x="{rx + 69}" y="{ry + 77}" width="6" height="6" fill="{p["brass_lo"]}"/>'
            f'</g>',
            pixel_sprite(spr, sp, rx + 11, ry + 19, 4, cls="bob"),
            f'  <g class="tw" shape-rendering="crispEdges"><rect x="{rx + 65}" y="{ry + 17}" width="4" height="4" fill="{p["gold_hi"]}"/></g>',
            f'  <text x="{rx + 96}" y="{ry + 30}" font-family="{SERIF}" font-size="18.5" font-weight="700" fill="{p["text"]}">{esc(title)}</text>',
            f'  <text x="{rx + 96}" y="{ry + 55}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l1)}</text>',
            f'  <text x="{rx + 96}" y="{ry + 76}" font-family="{SANS}" font-size="14" fill="{p["sub"]}">{esc(l2)}</text>',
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
        build_stack_monument(mode)
        build_track_record(mode)
    count = len([f for f in ASSETS.glob("*.svg") if not f.name.startswith("snake-")])
    print(f"Generated {count} textured JRPG SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
