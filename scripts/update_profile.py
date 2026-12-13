#!/usr/bin/env python3
"""Refresh the self-updating parts of the profile from live GitHub data.

Writes:
  assets/ninja-card-dark.svg, assets/ninja-card-light.svg   stats card (replaces third-party stats services)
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
RANK = "Jōnin · Cloud Security Division"  # personality, not a metric: edit freely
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
    return {
        "contributions": data["contributions"],
        "repos": len(live),
        "modules": sum("TERRAFORM-MODULE" in r["name"].upper() for r in live),
        "since": since,
        "years": today.year - since,
    }


def recent_missions(repos: list[dict], limit: int = 5) -> list[dict]:
    return sorted(active(repos), key=lambda r: r["pushedAt"], reverse=True)[:limit]


# ---------------------------------------------------------------- rendering --

CARD_THEMES = {
    "dark": {"bg": "#0b1020", "panel": "#121a33", "border": "#dc2626", "text": "#f1f5f9", "muted": "#94a3b8",
             "accent": "#f87171", "track": "#1e293b", "kanji": "#ffffff"},
    "light": {"bg": "#fffaf3", "panel": "#fdf0e6", "border": "#dc2626", "text": "#1e1b2e", "muted": "#6b5f63",
              "accent": "#b91c1c", "track": "#f1e4dc", "kanji": "#7f1d1d"},
}


def render_card(s: dict, langs: list[dict], theme: str, today: dt.date) -> str:
    t = CARD_THEMES[theme]
    font = "font-family=\"'Segoe UI', 'Helvetica Neue', Arial, sans-serif\""
    rows = [
        ("🔥", "Contributions (past year)", f"{s['contributions']:,}"),
        ("📦", "Active public repos", str(s["repos"])),
        ("🧱", "Terraform modules", str(s["modules"])),
        ("🗓️", "Shinobi since", f"{s['since']} ({s['years']} yrs)"),
    ]
    stat_svg = "\n".join(
        f'<text x="34" y="{112 + i * 34}" font-size="15" fill="{t["muted"]}" {font}>{icon}  {escape(label)}</text>'
        f'<text x="330" y="{112 + i * 34}" font-size="16" font-weight="700" text-anchor="end" fill="{t["text"]}" {font}>{escape(value)}</text>'
        for i, (icon, label, value) in enumerate(rows)
    )
    bar_x, bar_w = 378, 220
    lang_svg = []
    for i, lang in enumerate(langs):
        y = 104 + i * 30
        fill = max(4.0, bar_w * lang["pct"] / max(langs[0]["pct"], 1))
        lang_svg.append(
            f'<text x="{bar_x}" y="{y}" font-size="13" fill="{t["text"]}" {font}>{escape(lang["name"])}</text>'
            f'<text x="{bar_x + bar_w}" y="{y}" font-size="12" text-anchor="end" fill="{t["muted"]}" {font}>{lang["pct"]}%</text>'
            f'<rect x="{bar_x}" y="{y + 6}" width="{bar_w}" height="7" rx="3.5" fill="{t["track"]}"/>'
            # The real width is the base value, so viewers without SVG animation still show the bar;
            # where animation plays, it grows in from zero.
            f'<rect x="{bar_x}" y="{y + 6}" width="{fill:.1f}" height="7" rx="3.5" fill="{lang["color"]}">'
            f'<animate attributeName="width" from="0" to="{fill:.1f}" dur="1.2s" begin="0s" fill="freeze"/></rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="270" viewBox="0 0 640 270" role="img" aria-labelledby="t d">
<title id="t">Reggie Jones · ninja card</title>
<desc id="d">{s["contributions"]} contributions in the past year, {s["repos"]} active public repositories, {s["modules"]} Terraform modules, on GitHub since {s["since"]}. Top languages: {escape(", ".join(f"{l['name']} {l['pct']}%" for l in langs))}.</desc>
<rect x="1" y="1" width="638" height="268" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2"/>
<text x="560" y="210" font-size="150" fill="{t["kanji"]}" opacity="0.06" font-family="'Hiragino Mincho ProN', 'Yu Mincho', serif">忍</text>
<text x="34" y="46" font-size="22" font-weight="800" letter-spacing="2" fill="{t["text"]}" {font}>REGGIE JONES</text>
<text x="34" y="70" font-size="14" font-weight="600" fill="{t["accent"]}" {font}>Rank: {escape(RANK)}</text>
<line x1="34" y1="84" x2="606" y2="84" stroke="{t["border"]}" stroke-opacity="0.35"/>
{stat_svg}
<text x="{bar_x}" y="80" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t["muted"]}" {font}>CHAKRA · TOP LANGUAGES</text>
{"".join(lang_svg)}
<text x="606" y="254" font-size="11" text-anchor="end" fill="{t["muted"]}" {font}>Live GitHub data · refreshed daily</text>
</svg>
'''


def render_missions(missions: list[dict]) -> str:
    rows = ["| Mission | Chakra | Last training | Briefing |", "|---|---|---|---|"]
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
        (ROOT / "assets" / f"ninja-card-{theme}.svg").write_text(render_card(s, langs, theme, today))

    readme = ROOT / "README.md"
    text = replace_block(readme.read_text(), "MISSION-LOG", render_missions(recent_missions(data["repos"])))
    text = replace_block(text, "UPDATED", f"<sub>Self-updating sections refresh daily via GitHub Actions · last change {today.strftime('%B %-d, %Y')}</sub>")
    readme.write_text(text)
    print(f"stats={s} languages={[l['name'] for l in langs]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
