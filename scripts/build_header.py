#!/usr/bin/env python3
"""Generate the animated profile header: assets/header-dark.svg (dusk) and header-light.svg (day).

A Dragon Ball Z-inspired scene drawn from scratch (no official artwork): a rocky wasteland,
a flickering golden power-up aura behind the name, an energy beam that charges under it,
rising ki particles, seven orange star orbs, a scouter readout, and a typed, cycling subtitle.
Animation is SMIL, which keeps playing when GitHub serves the SVG through its image proxy.
Re-run after editing ROLES:  python3 scripts/build_header.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
W, H = 1000, 260
NAME = "REGGIE JONES"
ROLES = [
    "Infrastructure Security Engineer II",
    "Training in the cloud: AWS · GCP · Azure",
    "Power level: over 9000 (in Terraform)",
    "Secure-by-default is my fighting style",
]
SLOT = 4.0  # seconds each role stays on screen

THEMES = {
    "dark": {
        "sky": ("#140a2e", "#3b0764", "#7c2d12"), "rock": ("#2a1208", "#3d1b0b"), "text_stroke": "#1c0a00",
        "sub": "#fde68a", "aura": "#facc15", "aura2": "#f97316", "beam": "#60a5fa", "ki": "#fef08a",
        "scouter_bg": "#052e16", "scouter": "#4ade80", "orb": "#f97316", "orb_hi": "#fed7aa", "star": "#dc2626",
    },
    "light": {
        "sky": ("#fef3c7", "#fdba74", "#fb923c"), "rock": ("#b45309", "#92400e"), "text_stroke": "#7c2d12",
        "sub": "#1e3a8a", "aura": "#fde047", "aura2": "#fb923c", "beam": "#2563eb", "ki": "#ffffff",
        "scouter_bg": "#dcfce7", "scouter": "#15803d", "orb": "#f97316", "orb_hi": "#ffedd5", "star": "#b91c1c",
    },
}


def mountains(t: dict) -> str:
    far, near = t["rock"]
    return (
        f'<path d="M0 205 L70 170 L110 182 L160 140 L210 175 L270 158 L330 190 L400 178 L470 196 '
        f'L560 172 L630 188 L700 150 L760 176 L830 160 L900 186 L1000 168 L1000 260 L0 260 Z" fill="{far}" opacity="0.85"/>'
        f'<path d="M0 230 L90 214 L140 222 L200 200 L260 226 L340 216 L420 232 L520 218 L600 236 '
        f'L690 214 L770 230 L860 212 L930 228 L1000 218 L1000 260 L0 260 Z" fill="{near}"/>'
    )


def aura(t: dict, rng: random.Random) -> str:
    """Golden flame tongues rising behind the name, each flickering on its own rhythm."""
    out = [f'<ellipse cx="{W / 2}" cy="108" rx="330" ry="48" fill="{t["aura2"]}" opacity="0.35" filter="url(#soft)">'
           f'<animate attributeName="opacity" values="0.25;0.45;0.25" dur="1.4s" repeatCount="indefinite"/></ellipse>']
    for i in range(16):
        x = 215 + i * 38 + rng.randint(-8, 8)
        h = rng.randint(58, 96)
        w = rng.randint(14, 22)
        dur = rng.uniform(0.45, 0.85)
        color = t["aura"] if i % 2 else t["aura2"]
        flame = f"M{-w} 0 Q{-w} {-h * 0.45:.0f} 0 {-h} Q{w} {-h * 0.45:.0f} {w} 0 Z"
        out.append(
            f'<g transform="translate({x} 142)"><path d="{flame}" fill="{color}" opacity="0.75" filter="url(#soft)">'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;1.1 1.3;0.95 0.85;1 1" '
            f'dur="{dur:.2f}s" begin="{-rng.uniform(0, dur):.2f}s" repeatCount="indefinite"/></path></g>'
        )
    return "\n".join(out)


def star(cx: float, cy: float, r: float, color: str) -> str:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + math.pi * i / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + math.cos(ang) * rr:.1f},{cy + math.sin(ang) * rr:.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'


def orbs(t: dict, rng: random.Random) -> str:
    """Seven orange orbs with 1-7 stars, floating along an arc on the right."""
    out = []
    for n in range(1, 8):
        ang = math.pi * (0.95 + 0.6 * (n - 1) / 6)
        x = 905 + math.cos(ang) * 100 + 60
        y = 165 + math.sin(ang) * 105
        r = 11
        stars = []
        for k in range(n):  # small stars arranged in a ring
            a = 2 * math.pi * k / n
            sr = 0 if n == 1 else 4.2
            stars.append(star(x + math.cos(a) * sr, y + 1 + math.sin(a) * sr, 2.6 if n < 5 else 2.0, t["star"]))
        dur = rng.uniform(2.6, 3.6)
        out.append(
            f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#orb)" stroke="{t["star"]}" stroke-opacity="0.25"/>'
            f'<ellipse cx="{x - 3.5:.1f}" cy="{y - 4.5:.1f}" rx="3.5" ry="2" fill="{t["orb_hi"]}" opacity="0.8"/>{"".join(stars)}'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="{dur:.1f}s" '
            f'begin="{-rng.uniform(0, dur):.1f}s" repeatCount="indefinite"/></g>'
        )
    return "\n".join(out)


def ki(t: dict, rng: random.Random) -> str:
    out = []
    for _ in range(20):
        x = rng.randint(220, 780)
        dur = rng.uniform(1.6, 3.2)
        begin = -rng.uniform(0, dur)
        out.append(
            f'<rect x="{x}" y="0" width="2" height="{rng.randint(8, 16)}" rx="1" fill="{t["ki"]}">'
            f'<animate attributeName="y" values="{H};{rng.randint(20, 90)}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></rect>'
        )
    return "\n".join(out)


def scouter(t: dict) -> str:
    """A green HUD readout whose number climbs until it's over 9000."""
    readings = ["1,200", "4,500", "8,000", "9,001+"]
    total = 4.0
    texts = []
    for i, value in enumerate(readings):
        on = ";".join("1" if j == i else "0" for j in range(len(readings)))
        texts.append(
            f'<text x="34" y="64" font-size="20" font-weight="800" fill="{t["scouter"]}" '
            f'font-family="ui-monospace, Menlo, Consolas, monospace" opacity="0">{value}'
            f'<animate attributeName="opacity" values="{on};{on.split(";")[-1]}" calcMode="discrete" '
            f'keyTimes="0;0.2;0.4;0.6;1" dur="{total}s" repeatCount="indefinite"/></text>'
        )
    return (
        f'<g><rect x="22" y="22" width="150" height="56" rx="8" fill="{t["scouter_bg"]}" fill-opacity="0.85" '
        f'stroke="{t["scouter"]}" stroke-width="2"/>'
        f'<text x="34" y="40" font-size="10" font-weight="700" letter-spacing="2" fill="{t["scouter"]}" '
        f'font-family="ui-monospace, Menlo, Consolas, monospace">POWER LEVEL</text>'
        f'{"".join(texts)}'
        f'<circle cx="156" cy="36" r="4" fill="{t["scouter"]}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle></g>'
    )


def roles(t: dict) -> str:
    total = SLOT * len(ROLES)
    size = 22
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
        visible = "0;1;1;1;0;0" if i else "1;1;1;1;0;0"
        out.append(
            f'<clipPath id="r{i}"><rect x="{x0:.0f}" y="166" height="40" width="0">'
            f'<animate attributeName="width" values="{widths}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="{x0:.0f}" y="194" font-size="{size}" fill="{t["sub"]}" clip-path="url(#r{i})" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-weight="700">{escape(role)}</text>'
            f'<rect y="172" width="3" height="27" fill="{t["sub"]}" opacity="0">'
            f'<animate attributeName="x" values="{cursor_x}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{visible}" keyTimes="{times}" dur="{total}s" repeatCount="indefinite" calcMode="discrete"/></rect>'
        )
    return "\n".join(out)


def build(theme: str) -> str:
    t = THEMES[theme]
    rng = random.Random(9001)  # deterministic: rebuilding doesn't churn the file
    a, b, c = t["sky"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Reggie Jones</title>
<desc id="desc">Animated banner: Reggie Jones powering up with a golden aura over a rocky wasteland, a scouter reading over 9000, and the roles {escape(", ".join(ROLES))}.</desc>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="0.55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>
  <linearGradient id="nameFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fef9c3"/><stop offset="0.5" stop-color="#facc15"/><stop offset="1" stop-color="#f97316"/></linearGradient>
  <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.3" stop-color="{t["beam"]}"/><stop offset="1" stop-color="{t["beam"]}" stop-opacity="0"/></linearGradient>
  <radialGradient id="orb" cx="0.4" cy="0.35"><stop offset="0" stop-color="#fdba74"/><stop offset="1" stop-color="{t["orb"]}"/></radialGradient>
  <filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
  <filter id="beamGlow" x="-10%" y="-300%" width="120%" height="700%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>
{mountains(t)}
{aura(t, rng)}
{ki(t, rng)}
<text x="{W / 2:.0f}" y="128" text-anchor="middle" font-size="64" font-weight="900" letter-spacing="5" fill="url(#nameFill)"
  stroke="{t["text_stroke"]}" stroke-width="5" paint-order="stroke" stroke-linejoin="round"
  font-family="'Arial Black', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif">{NAME}</text>
<g filter="url(#beamGlow)"><rect x="290" y="144" height="6" rx="3" width="0" fill="url(#beam)">
  <animate attributeName="width" values="0;420;420;0" keyTimes="0;0.35;0.8;1" dur="3s" repeatCount="indefinite"/></rect>
  <circle cx="290" cy="147" r="7" fill="#ffffff"><animate attributeName="r" values="4;9;4" dur="3s" repeatCount="indefinite"/></circle></g>
{scouter(t)}
{orbs(t, rng)}
{roles(t)}
</svg>
'''


def main() -> None:
    for theme in THEMES:
        path = ROOT / "assets" / f"header-{theme}.svg"
        path.write_text(build(theme))
        print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
