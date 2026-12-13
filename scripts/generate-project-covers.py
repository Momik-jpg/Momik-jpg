"""Generate the theme-aware project cover banners used in README.md.

Each project gets a light and a dark SVG with the same content. The covers are
language-neutral (number, repository, technologies, abstract motif) so the
German and English sections can share them. All essential information stays in
the README text; the covers are decorative previews with descriptive alt text.

Usage: python scripts/generate-project-covers.py
"""

from pathlib import Path
import random

WIDTH, HEIGHT = 1200, 220
OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "covers"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "card_a": "#0f1724",
        "card_b": "#0b1018",
        "border": "#30363d",
        "accent": "#58a6ff",
        "accent_soft": "#1f6feb",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "faint": "#21262d",
        "chip": "#161b22",
        "glow": "#1f6feb",
        "glow_opacity": "0.22",
        "ok": "#3fb950",
        "warm": "#a0715a",
        "teal": "#56d4bc",
    },
    "light": {
        "card_a": "#f6f8fa",
        "card_b": "#eaf2fc",
        "border": "#d0d7de",
        "accent": "#0969da",
        "accent_soft": "#54aeff",
        "text": "#1f2328",
        "muted": "#59636e",
        "faint": "#dbe3ec",
        "chip": "#ffffff",
        "glow": "#54aeff",
        "glow_opacity": "0.20",
        "ok": "#1a7f37",
        "warm": "#9a6a52",
        "teal": "#1b9e86",
    },
}

PROJECTS = [
    ("testcoldown", "Momik-jpg/TestColdown", ["Kotlin", "Android", "iCal"], "calendar"),
    ("codex-simple-accounts", "Momik-jpg/Codex-Simple-Accounts", ["C#", ".NET", "Windows"], "accounts"),
    ("orbit-defender", "Momik-jpg/orbit-defender-monogame", ["C#", "MonoGame"], "orbit"),
    ("co2-analysis", "Momik-jpg/LB259", ["Python", "scikit-learn", "Jupyter"], "chart"),
    ("heimatschutz", "Momik-jpg/Projekt-Heimatschutz-ANAMB", ["Node.js", "SQLite"], "worklist"),
]


def chips(labels, t, x, y):
    parts = []
    for label in labels:
        w = int(len(label) * 9.6 + 28)
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + w / 2}" y="{y + 20}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{t["text"]}">{escape(label)}</text>'
        )
        x += w + 10
    return "".join(parts)


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def motif_calendar(t):
    out = []
    # phone
    out.append(f'<rect x="884" y="22" width="132" height="176" rx="20" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="2"/>')
    out.append(f'<rect x="926" y="32" width="48" height="5" rx="2.5" fill="{t["faint"]}"/>')
    out.append(f'<rect x="900" y="50" width="100" height="12" rx="4" fill="{t["accent"]}" opacity="0.9"/>')
    for row in range(4):
        for col in range(5):
            x = 900 + col * 20
            y = 72 + row * 20
            fill = t["accent"] if (row, col) == (2, 3) else t["faint"]
            out.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{fill}"/>')
    out.append(f'<rect x="900" y="160" width="64" height="8" rx="4" fill="{t["faint"]}"/>')
    out.append(f'<rect x="900" y="174" width="44" height="8" rx="4" fill="{t["faint"]}"/>')
    # countdown ring
    out.append(f'<circle cx="1094" cy="76" r="34" fill="none" stroke="{t["faint"]}" stroke-width="7"/>')
    out.append(
        f'<circle cx="1094" cy="76" r="34" fill="none" stroke="{t["accent"]}" stroke-width="7" stroke-linecap="round" '
        f'stroke-dasharray="150 214" transform="rotate(-90 1094 76)"/>'
    )
    out.append(f'<circle cx="1094" cy="76" r="5" fill="{t["accent"]}"/>')
    # reminder card
    out.append(f'<rect x="1040" y="132" width="122" height="48" rx="10" fill="{t["chip"]}" stroke="{t["border"]}"/>')
    out.append(f'<circle cx="1062" cy="156" r="8" fill="{t["accent"]}" opacity="0.85"/>')
    out.append(f'<rect x="1078" y="146" width="66" height="7" rx="3.5" fill="{t["muted"]}" opacity="0.6"/>')
    out.append(f'<rect x="1078" y="160" width="44" height="7" rx="3.5" fill="{t["faint"]}"/>')
    # widget
    out.append(f'<rect x="776" y="60" width="84" height="84" rx="16" fill="{t["chip"]}" stroke="{t["border"]}"/>')
    out.append(f'<rect x="792" y="78" width="40" height="8" rx="4" fill="{t["accent"]}"/>')
    out.append(f'<rect x="792" y="96" width="52" height="7" rx="3.5" fill="{t["faint"]}"/>')
    out.append(f'<rect x="792" y="112" width="30" height="7" rx="3.5" fill="{t["faint"]}"/>')
    return "".join(out)


def motif_accounts(t):
    out = []
    out.append(f'<rect x="790" y="26" width="270" height="168" rx="12" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="2"/>')
    out.append(f'<path d="M790 38 a12 12 0 0 1 12 -12 h246 a12 12 0 0 1 12 12 v16 h-270 z" fill="{t["faint"]}"/>')
    for i, c in enumerate([t["muted"], t["muted"], t["accent"]]):
        out.append(f'<circle cx="{1040 - i * 16}" cy="40" r="4" fill="{c}" opacity="0.8"/>')
    rows = [(76, True), (116, False), (156, False)]
    for y, active in rows:
        stroke = t["accent"] if active else t["border"]
        out.append(f'<rect x="806" y="{y - 16}" width="238" height="32" rx="8" fill="none" stroke="{stroke}" stroke-width="{2 if active else 1}"/>')
        out.append(f'<circle cx="826" cy="{y}" r="9" fill="{t["accent"] if active else t["faint"]}"/>')
        out.append(f'<rect x="846" y="{y - 4}" width="{110 if active else 90}" height="8" rx="4" fill="{t["muted"] if active else t["faint"]}" opacity="0.8"/>')
        if active:
            out.append(f'<path d="M1016 {y} l6 6 l12 -12" fill="none" stroke="{t["ok"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    # shield / lock
    out.append(
        f'<path d="M1110 40 l40 14 v34 c0 30 -18 48 -40 58 c-22 -10 -40 -28 -40 -58 v-34 z" fill="{t["chip"]}" stroke="{t["accent"]}" stroke-width="3"/>'
    )
    out.append(f'<rect x="1096" y="88" width="28" height="22" rx="4" fill="{t["accent"]}"/>')
    out.append(f'<path d="M1102 88 v-8 a8 8 0 0 1 16 0 v8" fill="none" stroke="{t["accent"]}" stroke-width="3"/>')
    # switch arrows
    out.append(f'<path d="M1084 168 h52 l-10 -8 M1136 182 h-52 l10 8" fill="none" stroke="{t["muted"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)


def motif_orbit(t):
    rng = random.Random(7)
    out = []
    out.append(f'<rect x="770" y="22" width="392" height="176" rx="12" fill="#070b12" stroke="{t["border"]}" stroke-width="2"/>')
    for _ in range(46):
        x = rng.uniform(780, 1152)
        y = rng.uniform(52, 190)
        r = rng.choice([0.8, 1, 1.2, 1.6])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#c9d1d9" opacity="{rng.uniform(0.3, 0.9):.2f}"/>')
    out.append('<rect x="784" y="34" width="120" height="6" rx="3" fill="#56d4bc"/>')
    out.append('<rect x="1060" y="34" width="88" height="6" rx="3" fill="#30363d"/>')
    for x, y, s in [(842, 78, 26), (1046, 64, 22), (1100, 120, 18)]:
        out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#a0715a"/>')
        out.append(f'<rect x="{x + s * 0.3:.1f}" y="{y + s * 0.3:.1f}" width="{s * 0.4:.1f}" height="{s * 0.4:.1f}" fill="#f0c8a8"/>')
    # ship
    sx, sy = 952, 160
    out.append(f'<rect x="{sx - 18}" y="{sy}" width="12" height="14" fill="#4493f8"/>')
    out.append(f'<rect x="{sx + 6}" y="{sy}" width="12" height="14" fill="#4493f8"/>')
    out.append(f'<rect x="{sx - 6}" y="{sy - 8}" width="12" height="24" fill="#dbeafe"/>')
    # shots
    for y in (138, 116, 94):
        out.append(f'<rect x="{sx - 1.5}" y="{y}" width="3" height="10" fill="#79c0ff" opacity="{0.9 - (138 - y) / 80:.2f}"/>')
    out.append(f'<path d="M784 186 h364" stroke="{t["border"]}" stroke-width="1" opacity="0.6"/>')
    return "".join(out)


def motif_chart(t):
    out = []
    ox, oy, w, h = 790, 186, 360, 156
    for i in range(1, 5):
        y = oy - i * h / 4
        out.append(f'<path d="M{ox} {y:.1f} h{w}" stroke="{t["faint"]}" stroke-width="1"/>')
    out.append(f'<path d="M{ox} {oy - h} V{oy} H{ox + w}" fill="none" stroke="{t["muted"]}" stroke-width="2"/>')
    rng = random.Random(42)
    for i in range(34):
        x = rng.uniform(0.04, 0.96)
        y = 0.15 + 0.62 * x + rng.gauss(0, 0.08)
        y = min(max(y, 0.04), 0.96)
        out.append(
            f'<circle cx="{ox + x * w:.1f}" cy="{oy - y * h:.1f}" r="4.2" fill="{t["accent_soft"]}" opacity="0.55"/>'
        )
    out.append(
        f'<path d="M{ox + 8} {oy - 0.17 * h:.1f} L{ox + w - 8} {oy - 0.76 * h:.1f}" stroke="{t["accent"]}" stroke-width="3.5" stroke-linecap="round"/>'
    )
    steps = [(0, 0.2), (0.25, 0.32), (0.5, 0.46), (0.72, 0.6), (0.9, 0.72), (1, 0.72)]
    d = f"M{ox + 8} {oy - steps[0][1] * h:.1f}"
    for (x0, y0), (x1, y1) in zip(steps, steps[1:]):
        d += f" H{ox + 8 + x1 * (w - 16):.1f} V{oy - y1 * h:.1f}"
    out.append(f'<path d="{d}" fill="none" stroke="{t["ok"]}" stroke-width="2.5" stroke-dasharray="7 6"/>')
    return "".join(out)


def motif_worklist(t):
    out = []
    out.append(f'<rect x="780" y="24" width="300" height="172" rx="12" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="2"/>')
    out.append(f'<rect x="798" y="40" width="120" height="10" rx="5" fill="{t["muted"]}" opacity="0.7"/>')
    statuses = [t["accent"], t["ok"], t["faint"], t["accent"]]
    for i, color in enumerate(statuses):
        y = 66 + i * 32
        out.append(f'<rect x="798" y="{y}" width="264" height="24" rx="6" fill="none" stroke="{t["faint"]}"/>')
        out.append(f'<rect x="808" y="{y + 8}" width="{100 - i * 12}" height="8" rx="4" fill="{t["faint"]}"/>')
        out.append(f'<rect x="{930 - i * 6}" y="{y + 8}" width="46" height="8" rx="4" fill="{t["faint"]}" opacity="0.7"/>')
        out.append(f'<rect x="1010" y="{y + 5}" width="42" height="14" rx="7" fill="{color}" opacity="0.85"/>')
    # house
    out.append(f'<path d="M1104 110 l34 -30 l34 30 v62 h-68 z" fill="{t["chip"]}" stroke="{t["accent"]}" stroke-width="3" stroke-linejoin="round"/>')
    out.append(f'<rect x="1128" y="136" width="20" height="36" fill="{t["accent"]}" opacity="0.85"/>')
    # magnifier
    out.append(f'<circle cx="1128" cy="58" r="16" fill="none" stroke="{t["muted"]}" stroke-width="3.5"/>')
    out.append(f'<path d="M1140 70 l14 14" stroke="{t["muted"]}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(out)


MOTIFS = {
    "calendar": motif_calendar,
    "accounts": motif_accounts,
    "orbit": motif_orbit,
    "chart": motif_chart,
    "worklist": motif_worklist,
}


def cover(index, total, repo, techs, motif, theme):
    t = THEMES[theme]
    owner, name = repo.split("/")
    name_size = 34 if len(name) <= 20 else 28
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{escape(repo)}: {escape(', '.join(techs))}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["card_a"]}"/><stop offset="1" stop-color="{t["card_b"]}"/></linearGradient>
<radialGradient id="glow" cx="0.78" cy="0.5" r="0.45"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="{t["glow_opacity"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t["faint"]}"/></pattern>
</defs>
<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
<rect x="640" y="2" width="{WIDTH - 642}" height="{HEIGHT - 4}" rx="16" fill="url(#dots)" opacity="0.9"/>
<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#glow)"/>
<rect x="56" y="48" width="44" height="6" rx="3" fill="{t["accent"]}"/>
<text x="114" y="56" font-family="{MONO}" font-size="18" font-weight="600" fill="{t["accent"]}" letter-spacing="2">{index:02d} / {total:02d}</text>
<text x="56" y="112" font-family="{MONO}" font-size="{name_size}" font-weight="700" fill="{t["text"]}"><tspan fill="{t["muted"]}" font-weight="400">{escape(owner)}/</tspan>{escape(name)}</text>
{chips(techs, t, 56, 144)}
{MOTIFS[motif](t)}
</svg>
"""


MOBILE_WIDTH, MOBILE_HEIGHT = 720, 250


def mobile_cover(index, total, repo, techs, motif, theme):
    """Narrow-screen variant: larger type, motif scaled into the top-right corner."""
    t = THEMES[theme]
    name = repo.split("/")[1]
    name_size = 44 if len(name) <= 16 else (34 if len(name) <= 23 else 30)
    chip_row = chips(techs, t, 0, 0)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{MOBILE_WIDTH}" height="{MOBILE_HEIGHT}" viewBox="0 0 {MOBILE_WIDTH} {MOBILE_HEIGHT}" role="img" aria-label="{escape(repo)}: {escape(', '.join(techs))}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["card_a"]}"/><stop offset="1" stop-color="{t["card_b"]}"/></linearGradient>
<radialGradient id="glow" cx="0.8" cy="0.25" r="0.6"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="{t["glow_opacity"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
</defs>
<rect x="1" y="1" width="{MOBILE_WIDTH - 2}" height="{MOBILE_HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
<rect x="1" y="1" width="{MOBILE_WIDTH - 2}" height="{MOBILE_HEIGHT - 2}" rx="18" fill="url(#glow)"/>
<rect x="36" y="44" width="40" height="6" rx="3" fill="{t["accent"]}"/>
<text x="88" y="53" font-family="{MONO}" font-size="22" font-weight="600" fill="{t["accent"]}" letter-spacing="2">{index:02d} / {total:02d}</text>
<g transform="translate(452 8) scale(0.6) translate(-770 0)">{MOTIFS[motif](t)}</g>
<text x="36" y="170" font-family="{MONO}" font-size="{name_size}" font-weight="700" fill="{t["text"]}">{escape(name)}</text>
<g transform="translate(36 192) scale(1.3)">{chip_row}</g>
</svg>
"""


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for index, (slug, repo, techs, motif) in enumerate(PROJECTS, start=1):
        for theme in THEMES:
            path = OUTPUT / f"{slug}-{theme}.svg"
            path.write_text(cover(index, len(PROJECTS), repo, techs, motif, theme), encoding="utf-8")
            print(path.relative_to(OUTPUT.parent.parent))
            path = OUTPUT / f"{slug}-mobile-{theme}.svg"
            path.write_text(mobile_cover(index, len(PROJECTS), repo, techs, motif, theme), encoding="utf-8")
            print(path.relative_to(OUTPUT.parent.parent))


if __name__ == "__main__":
    main()
