"""Render the animated GitHub activity card shown in README.md.

The card shows the contribution calendar of the last 12 months, four key
figures and the most used languages of the public, non-fork repositories.
A small pixel ship flies across the calendar while the cells light up.

Data comes from the GitHub GraphQL API (GITHUB_TOKEN). The workflow
.github/workflows/profile-activity.yml runs this script daily and commits the
result, so the README never depends on an external image service.

Writes 8 SVGs to assets/activity/: {de,en} x {light,dark} x {desktop,mobile}.

Usage:
  GITHUB_TOKEN=... python scripts/generate-activity.py --user Momik-jpg
  python scripts/generate-activity.py --placeholder        # neutral card without data
  python scripts/generate-activity.py --fixture data.json  # local preview from a saved API response
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "activity"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "card_a": "#0f1724", "card_b": "#0b1018", "border": "#30363d", "accent": "#58a6ff",
        "text": "#e6edf3", "muted": "#8b949e", "faint": "#21262d", "glow": "#1f6feb", "glow_opacity": "0.18",
        "levels": ["#1c2433", "#0c2d6b", "#1158c7", "#388bfd", "#79c0ff"],
        "ship": "#4493f8", "cockpit": "#dbeafe",
    },
    "light": {
        "card_a": "#f6f8fa", "card_b": "#eaf2fc", "border": "#d0d7de", "accent": "#0969da",
        "text": "#1f2328", "muted": "#59636e", "faint": "#dbe3ec", "glow": "#54aeff", "glow_opacity": "0.18",
        "levels": ["#e3e8ee", "#b6e3ff", "#54aeff", "#0969da", "#0a3069"],
        "ship": "#0969da", "cockpit": "#54aeff",
    },
}

TEXT = {
    "de": {
        "title": "GITHUB-AKTIVITÄT · LETZTE 12 MONATE",
        "as_of": "Stand",
        "contributions": "Beiträge",
        "commits": "Commits",
        "pull_requests": "Pull Requests",
        "streak": "Längste Serie",
        "days": "Tage",
        "day": "Tag",
        "languages": "SPRACHEN",
        "pending": "wird beim nächsten Lauf geladen",
        "months": ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"],
        "aria": "Animierte Übersicht der GitHub-Aktivität der letzten 12 Monate",
    },
    "en": {
        "title": "GITHUB ACTIVITY · LAST 12 MONTHS",
        "as_of": "As of",
        "contributions": "Contributions",
        "commits": "Commits",
        "pull_requests": "Pull requests",
        "streak": "Longest streak",
        "days": "days",
        "day": "day",
        "languages": "LANGUAGES",
        "pending": "loads on the next run",
        "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "aria": "Animated overview of GitHub activity in the last 12 months",
    },
}

LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def fetch(login: str, token: str) -> dict:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    return payload["data"]


def summarise(data: dict | None) -> dict:
    if data is None:
        return {"pending": True, "weeks": [], "languages": []}
    collection = data["user"]["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    weeks = [
        [(day["date"], day["contributionCount"], LEVELS.get(day["contributionLevel"], 0)) for day in week["contributionDays"]]
        for week in calendar["weeks"]
    ]
    longest = current = 0
    for week in weeks:
        for _, count, _ in week:
            current = current + 1 if count > 0 else 0
            longest = max(longest, current)

    sizes: dict[str, list] = {}
    for repo in data["user"]["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            entry = sizes.setdefault(edge["node"]["name"], [0, edge["node"]["color"]])
            entry[0] += edge["size"]
    total = sum(size for size, _ in sizes.values()) or 1
    languages = sorted(((name, size / total, color) for name, (size, color) in sizes.items()), key=lambda item: -item[1])[:5]

    return {
        "pending": False,
        "weeks": weeks,
        "contributions": calendar["totalContributions"],
        "commits": collection["totalCommitContributions"],
        "pull_requests": collection["totalPullRequestContributions"],
        "streak": longest,
        "languages": languages,
        "last_day": weeks[-1][-1][0] if weeks and weeks[-1] else None,
    }


def esc(value) -> str:
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def number(value: int, lang: str) -> str:
    text = f"{value:,}"
    return text.replace(",", "'") if lang == "de" else text


def style(travel: int, shot: int = 140) -> str:
    return f"""<style>
.cell,.hit{{transform-box:fill-box;transform-origin:center}}
.cell{{animation:pop .55s cubic-bezier(.2,.8,.2,1) both}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:scale(1)}}}}
.hit{{animation:pop .55s cubic-bezier(.2,.8,.2,1) both,hit 10s ease-out infinite}}
@keyframes hit{{0%{{transform:scale(1)}}1.5%{{transform:scale(1.5)}}4%{{transform:scale(1)}}100%{{transform:scale(1)}}}}
.shot{{transform-box:fill-box;animation:shoot .6s linear infinite}}
@keyframes shoot{{from{{transform:translateY(0);opacity:1}}to{{transform:translateY(-{shot}px);opacity:0}}}}
.ship{{animation:fly 10s linear infinite}}
@keyframes fly{{0%{{transform:translateX(0);opacity:0}}2%{{opacity:1}}36%{{transform:translateX({travel}px);opacity:1}}40%{{transform:translateX({travel}px);opacity:0}}100%{{transform:translateX({travel}px);opacity:0}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:grow 1.2s cubic-bezier(.2,.8,.2,1) both}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion: reduce){{.cell,.hit,.ship,.bar{{animation:none}}.shot{{display:none}}}}
</style>"""


def card(width: int, height: int, t: dict, aria: str, travel: int, shot: int = 140) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(aria)}">
{style(travel, shot)}
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["card_a"]}"/><stop offset="1" stop-color="{t["card_b"]}"/></linearGradient>
<radialGradient id="glow" cx="0.2" cy="0.1" r="0.7"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="{t["glow_opacity"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
<linearGradient id="trail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0.7"/></linearGradient>
</defs>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#glow)"/>
"""


def header(x: int, right: int, summary: dict, words: dict, t: dict, size: int) -> str:
    out = f'<rect x="{x}" y="44" width="40" height="6" rx="3" fill="{t["accent"]}"/>'
    out += f'<text x="{x + 52}" y="53" font-family="{MONO}" font-size="{size}" font-weight="600" fill="{t["accent"]}" letter-spacing="1.5">{esc(words["title"])}</text>'
    if summary.get("last_day"):
        day = dt.date.fromisoformat(summary["last_day"])
        stamp = day.strftime("%d.%m.%Y") if words is TEXT["de"] else day.isoformat()
        out += f'<text x="{right}" y="53" text-anchor="end" font-family="{MONO}" font-size="{size - 3}" fill="{t["muted"]}">{esc(words["as_of"])} {stamp}</text>'
    return out


def stats(positions, summary: dict, words: dict, lang: str, t: dict, size: int) -> str:
    if summary["pending"]:
        values = ["–"] * 4
    else:
        streak = summary["streak"]
        values = [
            number(summary["contributions"], lang),
            number(summary["commits"], lang),
            number(summary["pull_requests"], lang),
            f'{streak} {words["day"] if streak == 1 else words["days"]}',
        ]
    labels = [words["contributions"], words["commits"], words["pull_requests"], words["streak"]]
    out = ""
    for (x, y), value, label in zip(positions, values, labels):
        out += f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="700" fill="{t["text"]}">{esc(value)}</text>'
        out += f'<text x="{x}" y="{y + size * 0.66:.0f}" font-family="{SANS}" font-size="{size * 0.4:.0f}" fill="{t["muted"]}">{esc(label)}</text>'
    return out


def calendar(weeks, x0: int, y0: int, cell: int, gap: int, words: dict, t: dict, wave_ms: int, month_size: int, empty_cols: int = 53) -> str:
    if not weeks:
        weeks = [[("", 0, 0)] * 7 for _ in range(empty_cols)]
    out = ""
    step = cell + gap
    last_month = None
    for col, week in enumerate(weeks):
        delay = int(col * wave_ms / max(len(weeks) - 1, 1))
        first = week[0][0]
        if first:
            month = dt.date.fromisoformat(first).month
            if month != last_month and col < len(weeks) - 2:
                if last_month is not None:
                    out += f'<text x="{x0 + col * step}" y="{y0 - 8}" font-family="{MONO}" font-size="{month_size}" fill="{t["muted"]}">{words["months"][month - 1]}</text>'
                last_month = month
        offset = 7 - len(week) if col == 0 else 0
        for row, (_, _, level) in enumerate(week):
            css = "hit" if level > 0 else "cell"
            out += (
                f'<rect class="{css}" style="animation-delay:{delay}ms" x="{x0 + col * step}" y="{y0 + (row + offset) * step}" '
                f'width="{cell}" height="{cell}" rx="{max(2, cell // 5)}" fill="{t["levels"][level]}"/>'
            )
    return out


def ship(x: int, y: int, t: dict, scale: float = 1.0) -> str:
    s = scale
    return (
        f'<g class="ship"><g transform="translate({x} {y}) scale({s})">'
        f'<rect x="-80" y="6" width="58" height="4" rx="2" fill="url(#trail)"/>'
        f'<rect class="shot" x="-1.5" y="-22" width="3" height="10" rx="1.5" fill="{t["accent"]}"/>'
        f'<rect class="shot" style="animation-delay:.3s" x="-1.5" y="-22" width="3" height="10" rx="1.5" fill="{t["accent"]}"/>'
        f'<rect x="-18" y="0" width="12" height="14" fill="{t["ship"]}"/>'
        f'<rect x="6" y="0" width="12" height="14" fill="{t["ship"]}"/>'
        f'<rect x="-6" y="-8" width="12" height="24" fill="{t["cockpit"]}"/>'
        f"</g></g>"
    )


def language_list(languages, x: int, y: int, width: int, words: dict, t: dict, pending: bool) -> str:
    out = f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="14" font-weight="600" fill="{t["muted"]}" letter-spacing="1.5">{words["languages"]}</text>'
    if pending:
        return out + f'<text x="{x}" y="{y + 30}" font-family="{SANS}" font-size="14" fill="{t["muted"]}">{esc(words["pending"])}</text>'
    for i, (name, share, color) in enumerate(languages):
        row = y + 32 + i * 34
        out += f'<text x="{x}" y="{row}" font-family="{SANS}" font-size="15" fill="{t["text"]}">{esc(name)}</text>'
        out += f'<text x="{x + width}" y="{row}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{share * 100:.0f} %</text>'
        out += f'<rect x="{x}" y="{row + 8}" width="{width}" height="6" rx="3" fill="{t["faint"]}"/>'
        bar = max(6, width * share)
        out += f'<rect class="bar" style="animation-delay:{400 + i * 120}ms" x="{x}" y="{row + 8}" width="{bar:.1f}" height="6" rx="3" fill="{color or t["accent"]}"/>'
    return out


def language_stack(languages, x: int, y: int, width: int, words: dict, t: dict, pending: bool) -> str:
    out = f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="18" font-weight="600" fill="{t["muted"]}" letter-spacing="1.5">{words["languages"]}</text>'
    if pending:
        return out + f'<text x="{x}" y="{y + 36}" font-family="{SANS}" font-size="20" fill="{t["muted"]}">{esc(words["pending"])}</text>'
    out += f'<rect x="{x}" y="{y + 18}" width="{width}" height="14" rx="7" fill="{t["faint"]}"/>'
    cursor = x
    used = sum(share for _, share, _ in languages) or 1
    for i, (name, share, color) in enumerate(languages):
        w = width * share / used
        out += f'<rect class="bar" style="animation-delay:{400 + i * 120}ms" x="{cursor:.1f}" y="{y + 18}" width="{max(w - 3, 3):.1f}" height="14" rx="4" fill="{color or t["accent"]}"/>'
        cursor += w
    lx, ly = x, y + 66
    for name, share, color in languages:
        label = f"{name} {share * 100:.0f} %"
        span = 44 + len(label) * 11
        if lx + span > x + width:
            lx, ly = x, ly + 32
        out += f'<circle cx="{lx + 8}" cy="{ly - 6}" r="7" fill="{color or t["accent"]}"/>'
        out += f'<text x="{lx + 22}" y="{ly}" font-family="{SANS}" font-size="19" fill="{t["text"]}">{esc(label)}</text>'
        lx += span
    return out


def desktop(summary: dict, lang: str, theme: str) -> str:
    t, words = THEMES[theme], TEXT[lang]
    width, height = 1200, 350
    cols = len(summary["weeks"]) or 53
    cell, gap = 13, 3
    travel = cols * (cell + gap) + 20
    out = card(width, height, t, words["aria"], travel)
    out += header(56, 1144, summary, words, t, 17)
    out += stats([(56, 120), (266, 120), (476, 120), (686, 120)], summary, words, lang, t, 38)
    out += calendar(summary["weeks"], 56, 196, cell, gap, words, t, 3600, 12)
    out += f'<path d="M56 324 H{56 + cols * (cell + gap) - gap}" stroke="{t["faint"]}" stroke-width="1"/>'
    out += ship(46, 314, t, 0.9)
    out += language_list(summary["languages"], 944, 110, 200, words, t, summary["pending"])
    return out + "</svg>\n"


def mobile(summary: dict, lang: str, theme: str) -> str:
    t, words = THEMES[theme], TEXT[lang]
    weeks = summary["weeks"][-23:]
    width, height = 720, 700
    cell, gap = 24, 4
    travel = len(weeks or range(23)) * (cell + gap) + 30
    out = card(width, height, t, words["aria"], travel, shot=200)
    out += f'<rect x="36" y="44" width="40" height="6" rx="3" fill="{t["accent"]}"/>'
    out += f'<text x="88" y="53" font-family="{MONO}" font-size="19" font-weight="600" fill="{t["accent"]}" letter-spacing="1.5">{esc(words["title"])}</text>'
    out += stats([(36, 132), (376, 132), (36, 226), (376, 226)], summary, words, lang, t, 48)
    out += calendar(weeks, 38, 300, cell, gap, words, t, 3600, 16, empty_cols=23)
    out += f'<path d="M38 518 H{38 + len(weeks or range(23)) * (cell + gap) - gap}" stroke="{t["faint"]}" stroke-width="1"/>'
    out += ship(28, 506, t, 1.1)
    out += language_stack(summary["languages"][:4], 36, 568, 648, words, t, summary["pending"])
    return out + "</svg>\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "Momik-jpg"))
    parser.add_argument("--placeholder", action="store_true")
    parser.add_argument("--fixture")
    args = parser.parse_args()

    if args.placeholder:
        data = None
    elif args.fixture:
        data = json.loads(Path(args.fixture).read_text(encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("GITHUB_TOKEN is required (or use --placeholder / --fixture).")
        data = fetch(args.user, token)

    summary = summarise(data)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for lang in TEXT:
        for theme in THEMES:
            (OUTPUT / f"activity-{lang}-{theme}.svg").write_text(desktop(summary, lang, theme), encoding="utf-8")
            (OUTPUT / f"activity-{lang}-mobile-{theme}.svg").write_text(mobile(summary, lang, theme), encoding="utf-8")
    print(f"Wrote 8 activity cards to {OUTPUT}")


if __name__ == "__main__":
    main()
