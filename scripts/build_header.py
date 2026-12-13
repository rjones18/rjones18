#!/usr/bin/env python3
"""Generate the animated profile header: assets/header-dark.svg (night) and header-light.svg (dawn).

Same world as the profile art: a moonlit sky, drifting red-outlined clouds, rising embers
(cherry-blossom petals at dawn), the name over a katana-style underline with a light sweep,
and a typed, cycling subtitle. Animation is SMIL, which keeps playing when GitHub serves the
SVG through its image proxy. Re-run after editing ROLES:  python3 scripts/build_header.py
"""
from __future__ import annotations

import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
W, H = 1000, 260
NAME = "REGGIE JONES"
ROLES = [
    "Infrastructure Security Engineer II",
    "Cloud shinobi of AWS & GCP",
    "Terraform module forger",
    "Secure-by-default is my ninja way",
]
SLOT = 4.0  # seconds each role stays on screen

THEMES = {
    "dark": {
        "sky": ("#070b1a", "#121a3a", "#2a1430"), "text": "#f1f5f9", "sub": "#fca5a5", "kanji": "#ffffff",
        "cloud_fill": "#0d1226", "cloud_stroke": "#dc2626", "moon": "#f8fafc", "glow": "#cbd5e1",
        "blade": "#dc2626", "particle": "#fb923c", "stars": True, "petals": False,
    },
    "light": {
        "sky": ("#fff7ed", "#fde2e4", "#fbcfe8"), "text": "#1e1b2e", "sub": "#b91c1c", "kanji": "#7f1d1d",
        "cloud_fill": "#ffffff", "cloud_stroke": "#dc2626", "moon": "#fff1f2", "glow": "#fecdd3",
        "blade": "#b91c1c", "particle": "#f9a8d4", "stars": False, "petals": True,
    },
}

# A stylized cloud: four rounded lobes on a flat base (original shape, drawn at 0,0).
CLOUD = ("M0 40 Q0 22 18 22 Q22 4 44 6 Q56 -8 76 4 Q96 0 100 20 Q120 22 120 40 Z "
         "M30 30 Q40 24 50 30 M66 22 Q76 16 86 24")


def clouds(t: dict, rng: random.Random) -> str:
    out = []
    for y, scale, dur, begin in ((46, 1.0, 70, 0), (150, 0.75, 55, -30), (205, 1.2, 90, -55)):
        out.append(
            f'<g opacity="0.85"><g transform="scale({scale})">'
            f'<path d="{CLOUD}" fill="{t["cloud_fill"]}" stroke="{t["cloud_stroke"]}" stroke-width="3" '
            f'stroke-linejoin="round" stroke-linecap="round"/></g>'
            f'<animateTransform attributeName="transform" type="translate" from="-160 {y}" to="{W + 40} {y}" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>'
        )
    return "\n".join(out)


def particles(t: dict, rng: random.Random) -> str:
    out = []
    for i in range(18):
        x = rng.randint(20, W - 20)
        dur = rng.uniform(4.5, 8.0)
        begin = -rng.uniform(0, dur)
        if t["petals"]:  # petals drift down and sway
            out.append(
                f'<ellipse cx="0" cy="0" rx="4" ry="2.4" fill="{t["particle"]}" opacity="0.85">'
                f'<animateTransform attributeName="transform" type="translate" values="{x} -10; {x + 30} {H // 2}; {x - 10} {H + 10}" '
                f'dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></ellipse>'
            )
        else:  # embers rise and fade
            r = rng.choice((1.6, 2, 2.4))
            out.append(
                f'<circle cx="{x}" cy="{H}" r="{r}" fill="{t["particle"]}">'
                f'<animate attributeName="cy" values="{H + 5};{rng.randint(60, 140)}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;1;0" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></circle>'
            )
    return "\n".join(out)


def stars(t: dict, rng: random.Random) -> str:
    if not t["stars"]:
        return ""
    out = []
    for _ in range(26):
        x, y = rng.randint(10, W - 10), rng.randint(8, 120)
        d = rng.uniform(2, 5)
        out.append(f'<circle cx="{x}" cy="{y}" r="{rng.choice((0.8, 1.1, 1.4))}" fill="#e2e8f0">'
                   f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{d:.1f}s" begin="{-rng.uniform(0, d):.1f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)


def roles(t: dict) -> str:
    total = SLOT * len(ROLES)
    size = 24
    out = []
    for i, role in enumerate(ROLES):
        width = len(role) * size * 0.62  # monospace glyphs are ~0.6em wide; slight margin so the wipe never clips
        x0 = (W - width) / 2
        s, e = i / len(ROLES), (i + 1) / len(ROLES)
        type_done = s + (e - s) * 0.45
        erase_at = s + (e - s) * 0.85
        times = f"0;{s:.4f};{type_done:.4f};{erase_at:.4f};{e:.4f};1"
        widths = f"0;0;{width:.0f};{width:.0f};0;0"
        cursor_x = f"{x0:.0f};{x0:.0f};{x0 + width:.0f};{x0 + width:.0f};{x0:.0f};{x0:.0f}"
        visible = f"0;1;1;1;0;0" if i else "1;1;1;1;0;0"
        out.append(
            f'<clipPath id="r{i}"><rect x="{x0:.0f}" y="168" height="40" width="0">'
            f'<animate attributeName="width" values="{widths}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="{x0:.0f}" y="196" font-size="{size}" fill="{t["sub"]}" clip-path="url(#r{i})" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-weight="600">{escape(role)}</text>'
            f'<rect y="174" width="3" height="28" fill="{t["sub"]}" opacity="0">'
            f'<animate attributeName="x" values="{cursor_x}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{visible}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite" calcMode="discrete"/></rect>'
        )
    return "\n".join(out)


def build(theme: str) -> str:
    t = THEMES[theme]
    rng = random.Random(42)  # deterministic: rebuilding doesn't churn the file
    a, b, c = t["sky"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Reggie Jones</title>
<desc id="desc">Animated banner: Reggie Jones, Infrastructure Security Engineer II. A moonlit sky with drifting clouds and the roles {escape(", ".join(ROLES))}.</desc>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="0.6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>
  <radialGradient id="moonGlow"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="0.55"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
  <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="blade"><rect x="290" y="136" width="420" height="4" rx="2"/></clipPath>
  <filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>
{stars(t, rng)}
<circle cx="870" cy="70" r="90" fill="url(#moonGlow)"/>
<circle cx="870" cy="70" r="38" fill="{t["moon"]}"/>
<circle cx="858" cy="62" r="6" fill="{t["glow"]}" opacity="0.5"/><circle cx="882" cy="82" r="4" fill="{t["glow"]}" opacity="0.45"/>
<text x="70" y="200" font-size="170" fill="{t["kanji"]}" opacity="0.07" font-family="'Hiragino Mincho ProN', 'Yu Mincho', serif">忍</text>
{clouds(t, rng)}
<text x="{W / 2:.0f}" y="118" text-anchor="middle" font-size="62" font-weight="800" letter-spacing="7" fill="{t["text"]}"
  font-family="'Segoe UI', 'Helvetica Neue', Arial, sans-serif" filter="url(#glow)">{NAME}</text>
<rect x="290" y="136" width="420" height="4" rx="2" fill="{t["blade"]}"/>
<rect x="250" y="134" width="30" height="8" rx="2" fill="{t["text"]}" opacity="0.8"/>
<g clip-path="url(#blade)"><rect y="134" width="80" height="8" fill="url(#shine)">
  <animate attributeName="x" values="210;720;720" keyTimes="0;0.4;1" dur="4s" repeatCount="indefinite"/></rect></g>
{roles(t)}
{particles(t, rng)}
</svg>
'''


def main() -> None:
    for theme in THEMES:
        path = ROOT / "assets" / f"header-{theme}.svg"
        path.write_text(build(theme))
        print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
