#!/usr/bin/env python3
"""
Renders assets/stats.svg (numbers + weekly activity + languages) from
data/contributions.json (written by fetch_contributions.py) and language
totals from the GitHub API. Runs daily in .github/workflows/update-profile-art.yml.
"""
import datetime
import json
import math
import os

import requests

from config import ROOT, USERNAME
from theme import LINE, INK, TEXT, MUTED, DIM, ACCENT, ACCENT_SOFT, SANS, esc, doc, card, text_width

DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "assets")
SKIP_LANGS = {"Jupyter Notebook"}  # notebook JSON/output bloats byte counts
LANG_COLORS = [ACCENT, ACCENT_SOFT, "#71717a", "#52525b", "#3f3f46"]


def fmt_date(s):
    return datetime.date.fromisoformat(s).strftime("%b %d").replace(" 0", " ")


def languages():
    cache = os.path.join(DATA, "languages.json")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-bot/1.0"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    try:
        repos = requests.get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100",
                             headers=headers, timeout=30).json()
        if not isinstance(repos, list):
            raise RuntimeError(repos.get("message", "unexpected response"))
        totals = {}
        for r in repos:
            if r.get("fork") or r.get("name") == USERNAME:
                continue
            langs = requests.get(r["languages_url"], headers=headers, timeout=30).json()
            if not isinstance(langs, dict):
                continue
            for k, v in langs.items():
                if k not in SKIP_LANGS and isinstance(v, int):
                    totals[k] = totals.get(k, 0) + v
        if totals:
            with open(cache, "w", encoding="utf-8") as f:
                json.dump(totals, f, indent=2)
            return totals
    except Exception as e:  # keep the last good numbers rather than failing the run
        print("language fetch failed:", e)
    with open(cache, encoding="utf-8") as f:
        return json.load(f)


def smooth(points, floor):
    """Catmull-Rom to cubic bezier, never dipping below the zero line."""
    d = f"M{points[0][0]:.1f},{points[0][1]:.1f}"
    for i in range(len(points) - 1):
        p0, p1, p2 = points[max(i - 1, 0)], points[i], points[i + 1]
        p3 = points[min(i + 2, len(points) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, min(p1[1] + (p2[1] - p0[1]) / 6, floor))
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, min(p2[1] - (p3[1] - p1[1]) / 6, floor))
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def render(d, langs):
    W = 1000
    cur, lng = d["current_streak"], d["longest_streak"]
    # ---- numbers row
    tiles = [
        (f'{d["total_contributions"]:,}', "Contributions", "in the past year"),
        (str(cur["length"]), "Current streak",
         f'{fmt_date(cur["start"])} – {fmt_date(cur["end"])}' if cur.get("start") else "—"),
        (str(lng["length"]), "Longest streak",
         f'{fmt_date(lng["start"])} – {fmt_date(lng["end"])}' if lng.get("start") else "—"),
        (str(d["active_days"]), "Active days", f'best day: {d["best_day"]["count"]}'),
    ]
    colw = (W - 80) / 4
    parts = ['<text x="40" y="56" class="h">Activity</text>']
    for i, (val, lab, sub) in enumerate(tiles):
        x = 40 + colw * i
        parts.append(f'<g class="in" style="animation-delay:{.1 + i * .12:.2f}s">'
                     f'<text x="{x:.0f}" y="128" class="big">{esc(val)}</text>'
                     f'<text x="{x:.0f}" y="154" class="lab">{esc(lab)}</text>'
                     f'<text x="{x:.0f}" y="174" class="sub">{esc(sub)}</text></g>')
    # thin streak bar under "Current streak": how close to the record
    ratio = min(1, cur["length"] / max(1, lng["length"]))
    bx = 40 + colw
    parts.append(f'<rect x="{bx:.0f}" y="188" width="150" height="2" rx="1" fill="{LINE}"/>'
                 f'<rect x="{bx:.0f}" y="188" width="{max(150 * ratio, 3):.0f}" height="2" rx="1" fill="{ACCENT}" class="grow" '
                 f'style="transform-origin:{bx:.0f}px 189px"/>')
    # ---- weekly activity chart
    days = d["days"]
    weeks = [sum(x["count"] for x in days[i:i + 7]) for i in range(0, len(days), 7)]
    gx0, gx1, gy0, gy1 = 40, W - 40, 250, 380
    mx = max(max(weeks), 1)
    pts = [(gx0 + (gx1 - gx0) * i / (len(weeks) - 1), gy1 - (gy1 - gy0) * w / mx) for i, w in enumerate(weeks)]
    line = smooth(pts, gy1)
    area = line + f" L{gx1},{gy1} L{gx0},{gy1} Z"
    months, last = [], None
    for i in range(0, len(days), 7):
        m = days[i]["date"][:7]
        if m != last:
            x = gx0 + (gx1 - gx0) * (i // 7) / (len(weeks) - 1)
            if x < gx1 - 20:
                months.append(f'<text x="{x:.0f}" y="{gy1 + 22}" class="ax">'
                              f'{datetime.date.fromisoformat(days[i]["date"]).strftime("%b")}</text>')
            last = m
    parts.append(f'<text x="{gx0}" y="{gy0 - 22}" class="lab">Weekly contributions</text>'
                 f'<line x1="{gx0}" y1="{gy1}" x2="{gx1}" y2="{gy1}" stroke="{LINE}"/>'
                 + "".join(months)
                 + f'<g clip-path="url(#reveal)"><path d="{area}" fill="url(#area)"/>'
                   f'<path d="{line}" fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-linejoin="round"/></g>')
    # ---- languages
    total = sum(langs.values()) or 1
    top = [kv for kv in sorted(langs.items(), key=lambda kv: -kv[1])[:4] if kv[1] / total >= .01]
    other = total - sum(v for _, v in top)
    if other / total >= .005:
        top.append(("Other", other))
    ly = gy1 + 78
    parts.append(f'<text x="40" y="{ly - 18}" class="lab">Languages</text>')
    x, lx, lw, bars, legend = 40, 40, W - 80, [], []
    for i, (k, v) in enumerate(top):
        w = lw * v / total
        col = LANG_COLORS[i % len(LANG_COLORS)]
        bars.append(f'<rect x="{x:.1f}" y="{ly}" width="{max(w - 3, 1):.1f}" height="6" rx="3" fill="{col}"/>')
        label = f"{k}  {100 * v / total:.0f}%"
        legend.append(f'<circle cx="{lx + 4}" cy="{ly + 29}" r="4" fill="{col}"/><text x="{lx + 14}" y="{ly + 33}" class="sub">{esc(label)}</text>')
        lx += text_width(label, 12.5) + 40
        x += w
    parts.append(f'<g class="grow" style="transform-origin:40px {ly}px">{"".join(bars)}</g>'
                 f'<g class="in" style="animation-delay:1.2s">{"".join(legend)}</g>')
    H = ly + 60
    defs = f'''
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".18"/>
  <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>
<clipPath id="reveal"><rect x="{gx0 - 4}" y="0" width="0" height="{H}">
  <animate attributeName="width" to="{gx1 - gx0 + 8}" begin=".4s" dur="2s" fill="freeze" calcMode="spline"
    keySplines=".4 0 .2 1" keyTimes="0;1"/></rect></clipPath>'''
    style = f'''
.h {{ font: 600 20px {SANS}; fill: {INK}; }}
.big {{ font: 600 38px {SANS}; fill: {INK}; letter-spacing: -1px; }}
.lab {{ font: 500 13px {SANS}; fill: {TEXT}; }}
.sub {{ font: 400 12.5px {SANS}; fill: {DIM}; }}
.ax {{ font: 400 11.5px {SANS}; fill: {DIM}; }}
.grow {{ transform: scaleX(0); animation: grow 1.4s cubic-bezier(.3,0,.2,1) .8s forwards; }}
@keyframes grow {{ to {{ transform: scaleX(1); }} }}'''
    return doc(W, H, card(W, H, "".join(parts)), defs, style, "Contribution activity and languages")


if __name__ == "__main__":
    with open(os.path.join(DATA, "contributions.json"), encoding="utf-8") as f:
        d = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "stats.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render(d, languages()))
    print("stats written")
