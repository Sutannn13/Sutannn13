#!/usr/bin/env python3
"""Self-check verifying README asset links, 6 pixel APNG headers, WCAG AA contrast, and SVG hygiene."""

from __future__ import annotations

import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


def _rel_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = _rel_luminance(fg), _rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def verify_wcag() -> int:
    pairs = [
        # Dark: Midnight Observatory (#141824)
        ("#f5eedc", "#141824", 4.5, "dark text"),
        ("#c4bba7", "#141824", 4.5, "dark sub"),
        ("#9a9384", "#141824", 4.5, "dark mut"),
        ("#f0b954", "#141824", 4.5, "dark gold"),
        ("#e57a52", "#141824", 4.5, "dark ember"),
        ("#68c992", "#141824", 4.5, "dark emerald"),
        ("#68c992", "#162c24", 4.5, "dark live pill"),
        ("#f5eedc", "#1b2133", 4.5, "dark tag text"),
        ("#f0b954", "#0f121b", 4.5, "dark badge gold"),
        # Light: Daylight Guild Parchment (#f6efe0)
        ("#1b1611", "#f6efe0", 4.5, "light text"),
        ("#473c30", "#f6efe0", 4.5, "light sub"),
        ("#615344", "#f6efe0", 4.5, "light mut"),
        ("#8c5611", "#f6efe0", 4.5, "light gold"),
        ("#ad3f18", "#f6efe0", 4.5, "light ember"),
        ("#1c6940", "#f6efe0", 4.5, "light emerald"),
        ("#1c6940", "#dfede3", 4.5, "light live pill"),
        ("#1b1611", "#ede3cf", 4.5, "light tag text"),
        ("#8c5611", "#ebe1cc", 4.5, "light badge gold"),
    ]
    for fg, bg, minimum, label in pairs:
        ratio = contrast_ratio(fg, bg)
        assert ratio >= minimum, f"WCAG FAIL {label}: {fg} on {bg} = {ratio:.2f}:1 (< {minimum}:1)"
    return len(pairs)


def main() -> None:
    md = README.read_text(encoding="utf-8")
    assert "\u2014" not in md, "Em dash found in README.md"

    # Every relative asset referenced in README must exist and be non-empty
    refs = sorted(set(re.findall(r"\./assets/[A-Za-z0-9._/-]+", md)))
    assert refs, "No ./assets references found in README.md"
    for ref in refs:
        p = ROOT / ref.lstrip("./")
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty asset: {ref}"

    # Verify APNG animation header (acTL) on all 6 pixel-art animated banners
    apng_files = (
        "hero-dark.png",
        "hero-light.png",
        "dialog-dark.png",
        "dialog-light.png",
        "project-maus-kitchen-dark.png",
        "project-maus-kitchen-light.png",
    )
    for name in apng_files:
        raw = (ROOT / "assets" / name).read_bytes()
        assert raw[:8] == b"\x89PNG\r\n\x1a\n", f"{name}: invalid PNG signature"
        assert b"acTL" in raw[:128], f"{name}: missing APNG acTL chunk"
        idx = raw.index(b"acTL")
        frames, plays = struct.unpack(">II", raw[idx + 4:idx + 12])
        assert frames >= 24 and plays == 0, f"{name}: unexpected APNG frames={frames} plays={plays}"
        assert len(raw) < 4_800_000, f"{name}: exceeds 4.8MB GitHub fast-load budget ({len(raw)} bytes)"

    # Verify all authored SVGs are valid XML, honor prefers-reduced-motion, and avoid em dashes
    for svg in sorted((ROOT / "assets").glob("*.svg")):
        txt = svg.read_text(encoding="utf-8")
        ET.fromstring(txt)
        assert "prefers-reduced-motion" in txt, f"{svg.name}: missing prefers-reduced-motion rule"
        if not svg.name.startswith("snake-"):
            assert "\u2014" not in txt, f"{svg.name}: em dash found"

    wcag_count = verify_wcag()
    print(
        f"PASS: verified {len(refs)} README assets, {len(apng_files)} animated pixel APNGs, "
        f"{wcag_count}/{wcag_count} WCAG AA palette pairs, and all SVG guards."
    )


if __name__ == "__main__":
    main()
