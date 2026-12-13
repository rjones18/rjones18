#!/usr/bin/env python3
"""Refresh the self-updating parts of the profile from live GitHub data.

Writes:
  assets/scouter-dark.svg, assets/scouter-light.svg         power-level card (replaces third-party stats services)
  README.md between <!-- MISSION-LOG:START/END -->         most recently updated projects
  README.md between <!-- UPDATED:START/END -->             last refresh date

Runs daily in .github/workflows/profile.yml. Locally:  GITHUB_TOKEN=$(gh auth token) python3 scripts/update_profile.py
Standard library only.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
LOGIN = "rjones18"
RANK = "Super Saiyan · Cloud Security Division"  # personality, not a metric: edit freely
CERTIFICATIONS = 12  # tournament titles; update when you earn a new one
SKIP_REPOS = {LOGIN, "Images"}  # not projects
SKIP_LANGUAGES = {"HTML", "CSS", "Jupyter Notebook", "PHP", "Smarty", "Dockerfile", "Makefile", "Procfile"}

QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    createdAt
    contributionsCollection { contributionCalendar { totalContributions } }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100, after: $after,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name description url pushedAt isArchived stargazerCount
        primaryLanguage { name color }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
  }
}"""


# ----------------------------------------------------------------- fetching --

def graphql(query: str, variables: dict, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-updater"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = json.load(resp)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]


def fetch(token: str) -> dict:
    repos, after, user = [], None, None
    while True:
        user = graphql(QUERY, {"login": LOGIN, "after": after}, token)["user"]
        page = user["repositories"]
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    return {
        "created": user["createdAt"],
        "contributions": user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "repos": repos,
    }


# ------------------------------------------------------------------ shaping --

def active(repos: list[dict]) -> list[dict]:
    return [r for r in repos if not r["isArchived"] and r["name"] not in SKIP_REPOS]


def top_languages(repos: list[dict], limit: int = 5) -> list[dict]:
    """Share of code by bytes across active repos: [{name, color, pct}], largest first."""
    totals: dict[str, int] = {}
    colors: dict[str, str] = {}
    for r in active(repos):
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in SKIP_LANGUAGES:
                continue
            totals[name] = totals.get(name, 0) + edge["size"]
            colors[name] = edge["node"]["color"] or "#94a3b8"
    grand = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])[:limit]
    return [{"name": n, "color": colors[n], "pct": round(100 * size / grand, 1)} for n, size in ranked]


def stats(data: dict, today: dt.date) -> dict:
    live = active(data["repos"])
    since = int(data["created"][:4])
    s = {
        "contributions": data["contributions"],
        "repos": len(live),
        "modules": sum("TERRAFORM-MODULE" in r["name"].upper() for r in live),
        "since": since,
        "years": today.year - since,
    }
    s["power"] = power_level(s)
    return s


def power_level(s: dict) -> int:
    """The scouter reading: published on the card so it's a formula, not a made-up number."""
    return s["contributions"] + 50 * s["repos"] + 100 * s["modules"] + 500 * CERTIFICATIONS


def recent_missions(repos: list[dict], limit: int = 5) -> list[dict]:
    return sorted(active(repos), key=lambda r: r["pushedAt"], reverse=True)[:limit]


# ---------------------------------------------------------------- rendering --

CARD_THEMES = {
    "dark": {"bg": "#04140b", "panel": "#062a16", "border": "#22c55e", "text": "#dcfce7", "muted": "#86efac",
             "accent": "#facc15", "track": "#0b3b22", "grid": "#22c55e", "badge_bg": "#7c2d12", "badge": "#fde68a"},
    "light": {"bg": "#fffbeb", "panel": "#fef3c7", "border": "#f97316", "text": "#1c1917", "muted": "#78716c",
              "accent": "#c2410c", "track": "#fde6c8", "grid": "#f97316", "badge_bg": "#f97316", "badge": "#ffffff"},
}


def render_card(s: dict, langs: list[dict], theme: str, today: dt.date) -> str:
    t = CARD_THEMES[theme]
    font = "font-family=\"'Segoe UI', 'Helvetica Neue', Arial, sans-serif\""
    mono = "font-family=\"ui-monospace, Menlo, Consolas, monospace\""
    rows = [
        ("🔥", "Contributions (past year)", f"{s['contributions']:,}"),
        ("📦", "Active public repos", str(s["repos"])),
        ("💊", "Terraform capsules", str(s["modules"])),
        ("🏆", "Tournament titles", str(CERTIFICATIONS)),
        ("🗓️", "Training since", f"{s['since']} ({s['years']} yrs)"),
    ]
    stat_svg = "\n".join(
        f'<text x="30" y="{140 + i * 24}" font-size="13.5" fill="{t["muted"]}" {font}>{icon}  {escape(label)}</text>'
        f'<text x="318" y="{140 + i * 24}" font-size="14" font-weight="700" text-anchor="end" fill="{t["text"]}" {font}>{escape(value)}</text>'
        for i, (icon, label, value) in enumerate(rows)
    )
    over = s["power"] > 9000
    badge = (f'<g transform="rotate(-6 250 70)"><rect x="196" y="56" width="124" height="26" rx="6" fill="{t["badge_bg"]}"/>'
             f'<text x="258" y="74" font-size="12.5" font-weight="900" text-anchor="middle" fill="{t["badge"]}" {font}>IT\'S OVER 9000!</text>'
             f'<animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.06;1" dur="1.2s" repeatCount="indefinite"/></g>'
             if over else "")
    bar_x, bar_w = 370, 236
    lang_svg = []
    for i, lang in enumerate(langs):
        y = 112 + i * 29
        fill = max(4.0, bar_w * lang["pct"] / max(langs[0]["pct"], 1))
        lang_svg.append(
            f'<text x="{bar_x}" y="{y}" font-size="13" fill="{t["text"]}" {font}>{escape(lang["name"])}</text>'
            f'<text x="{bar_x + bar_w}" y="{y}" font-size="12" text-anchor="end" fill="{t["muted"]}" {font}>{lang["pct"]}%</text>'
            f'<rect x="{bar_x}" y="{y + 6}" width="{bar_w}" height="7" rx="3.5" fill="{t["track"]}"/>'
            # The real width is the base value, so viewers without SVG animation still show the bar;
            # where animation plays, it charges up from zero.
            f'<rect x="{bar_x}" y="{y + 6}" width="{fill:.1f}" height="7" rx="3.5" fill="{lang["color"]}">'
            f'<animate attributeName="width" from="0" to="{fill:.1f}" dur="1.2s" begin="0s" fill="freeze"/></rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="280" viewBox="0 0 640 280" role="img" aria-labelledby="t d">
<title id="t">Reggie Jones · scouter reading</title>
<desc id="d">Power level {s["power"]:,}: {s["contributions"]} contributions in the past year, {s["repos"]} active public repositories, {s["modules"]} Terraform modules, {CERTIFICATIONS} certifications, on GitHub since {s["since"]}. Top languages: {escape(", ".join(f"{l['name']} {l['pct']}%" for l in langs))}.</desc>
<defs><pattern id="scan" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 5.5 H6" stroke="{t["grid"]}" stroke-opacity="0.07"/></pattern></defs>
<rect x="1" y="1" width="638" height="278" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2"/>
<rect x="1" y="1" width="638" height="278" rx="16" fill="url(#scan)"/>
<text x="30" y="36" font-size="11" font-weight="700" letter-spacing="2.5" fill="{t["muted"]}" {mono}>SCOUTER · REGGIE JONES</text>
<circle cx="606" cy="32" r="5" fill="{t["border"]}"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>
<text x="30" y="58" font-size="12" font-weight="700" letter-spacing="1.5" fill="{t["accent"]}" {mono}>POWER LEVEL</text>
<text x="30" y="98" font-size="40" font-weight="900" fill="{t["text"]}" {mono}>{s["power"]:,}</text>
{badge}
<text x="30" y="116" font-size="12" font-weight="600" fill="{t["accent"]}" {font}>Rank: {escape(RANK)}</text>
{stat_svg}
<line x1="346" y1="54" x2="346" y2="244" stroke="{t["border"]}" stroke-opacity="0.3"/>
<text x="{bar_x}" y="80" font-size="11" font-weight="700" letter-spacing="1.5" fill="{t["muted"]}" {mono}>KI TYPES · TOP LANGUAGES</text>
{"".join(lang_svg)}
<text x="606" y="266" font-size="10" text-anchor="end" fill="{t["muted"]}" {mono}>power = contributions + 50×repos + 100×capsules + 500×titles · refreshed daily</text>
</svg>
'''


def render_missions(missions: list[dict]) -> str:
    rows = ["| Battle | Ki type | Last training | Briefing |", "|---|---|---|---|"]
    for r in missions:
        lang = (r.get("primaryLanguage") or {}).get("name") or "—"
        date = dt.date.fromisoformat(r["pushedAt"][:10]).strftime("%b %-d, %Y")
        desc = (r.get("description") or "").replace("|", "\\|").strip()
        if len(desc) > 90:
            desc = desc[:87].rstrip() + "…"
        rows.append(f"| [**{r['name']}**]({r['url']}) | {lang} | {date} | {desc or '—'} |")
    return "\n".join(rows)


def replace_block(text: str, name: str, content: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:START -->)(.*?)(<!-- {name}:END -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README is missing the {name} markers")
    return pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(3)}", text)


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN (locally: GITHUB_TOKEN=$(gh auth token))")
    today = dt.datetime.now(dt.timezone.utc).date()
    data = fetch(token)
    s, langs = stats(data, today), top_languages(data["repos"])
    for theme in CARD_THEMES:
        (ROOT / "assets" / f"scouter-{theme}.svg").write_text(render_card(s, langs, theme, today))

    readme = ROOT / "README.md"
    text = replace_block(readme.read_text(), "MISSION-LOG", render_missions(recent_missions(data["repos"])))
    text = replace_block(text, "UPDATED", f"<sub>Self-updating sections refresh daily via GitHub Actions · last change {today.strftime('%B %-d, %Y')}</sub>")
    readme.write_text(text)
    print(f"stats={s} languages={[l['name'] for l in langs]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
