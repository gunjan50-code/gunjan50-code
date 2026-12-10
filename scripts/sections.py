"""Hero, About, Education & Experience and Toolkit cards, plus the purple planet."""
import base64
import os

from theme import BG, LINE, INK, TEXT, MUTED, DIM, ACCENT, ACCENT_SOFT, GLOW_PINK, SANS, esc, doc, card, text_width, wrap

ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "art-src")


def img(name, x, y, w, h, extra=""):
    with open(os.path.join(ART, name), "rb") as f:
        b = base64.b64encode(f.read()).decode()
    return f'<image href="data:image/webp;base64,{b}" x="{x}" y="{y}" width="{w}" height="{h}" {extra}/>'


def hero(save, NAME, ROLE):
    W, H = 1000, 320
    defs = f'''<clipPath id="hc"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<filter id="b70" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="70"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" stitchTiles="stitch"/>
  <feColorMatrix values="0 0 0 0 .85  0 0 0 0 .8  0 0 0 0 1  0 0 0 2.2 -1.15"/></filter>
<radialGradient id="cornerG" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="scale(560 380)">
  <stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="cm"><rect width="{W}" height="{H}" fill="url(#cornerG)"/></mask>
<radialGradient id="soft" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".3"/>
  <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".1"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>'''
    style = f'''
.name {{ font: 600 50px {SANS}; fill: {INK}; letter-spacing: -1.2px; }}
.role {{ font: 400 18px {SANS}; fill: {TEXT}; }}
.tex {{ animation: tx 18s ease-in-out infinite alternate; }}
@keyframes tx {{ from {{ transform: translate(0,0) scale(1.06); opacity: .8; }} to {{ transform: translate(-30px,-8px) scale(1.06); opacity: 1; }} }}
.f1 {{ animation: f1 9s ease-in-out infinite; }}
.f2 {{ animation: f1 11s ease-in-out infinite; animation-delay: -4s; }}
.f3 {{ animation: f1 8s ease-in-out infinite; animation-delay: -2s; }}
@keyframes f1 {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
.glow {{ animation: gw 10s ease-in-out infinite; }}
@keyframes gw {{ 50% {{ opacity: .6; }} }}'''
    body = f'''<g clip-path="url(#hc)"><rect width="{W}" height="{H}" fill="{BG}"/>
<g mask="url(#cm)"><ellipse cx="0" cy="0" rx="420" ry="280" fill="{ACCENT}" opacity=".12"/>
  <rect width="{W}" height="{H}" filter="url(#grain)" opacity=".3"/></g>
<ellipse cx="770" cy="170" rx="300" ry="220" fill="url(#soft)" class="glow"/>
<g class="f3">{img("sphere.webp", 538, 40, 58, 58)}</g>
<g class="f2">{img("atom.webp", 680, 86, 130, 130)}</g>
<g class="f1">{img("saturn.webp", 800, 196, 210, 119)}</g>
<rect x="64" y="104" width="36" height="3" rx="1.5" fill="{ACCENT}" class="in"/>
<text x="62" y="170" class="name in" style="animation-delay:.2s">{esc(NAME)}</text>
<text x="64" y="208" class="role in" style="animation-delay:.5s">{esc(ROLE)}</text></g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="url(#rim)"/>'''
    save("hero.svg", doc(W, H, body, defs, style, "Gunjan Gupta: AI & Data Science and UI/UX Design"))


def about(save, ABOUT, _unused=None):
    W = 1000
    size, lh, y, paras = 16.5, 27, 108, []
    for i, p in enumerate(ABOUT):
        lines = wrap(p, size, 500)
        t = "".join(f'<tspan x="40" dy="{0 if j == 0 else lh}">{esc(s)}</tspan>' for j, s in enumerate(lines))
        paras.append(f'<text y="{y}" class="p in" style="animation-delay:{.15 + i * .2:.2f}s">{t}</text>')
        y += lh * len(lines) + 16
    H = max(300, y + 14)
    kx, ky, kw, kh = 690, (H - 222) // 2, 230, 222
    defs = '<filter id="b50" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="50"/></filter>'
    style = f'''
.h {{ font: 600 20px {SANS}; fill: {INK}; }}
.p {{ font: 400 {size}px {SANS}; fill: {TEXT}; }}
.float {{ animation: fl 7s ease-in-out infinite; transform-origin: {kx + kw / 2}px {ky + kh / 2}px; }}
@keyframes fl {{ 0%,100% {{ transform: translateY(0) rotate(-2deg); }} 50% {{ transform: translateY(-10px) rotate(2deg); }} }}
.halo {{ animation: ha 7s ease-in-out infinite; transform-origin: {kx + kw / 2}px {ky + kh * .65}px; }}
@keyframes ha {{ 50% {{ transform: scale(.8); opacity: .3; }} }}'''
    inner = f'''<clipPath id="ac"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#ac)">
<circle cx="{kx + kw / 2}" cy="{ky + kh * .6}" r="130" fill="{ACCENT}" opacity=".55" filter="url(#b50)" class="halo"/>
<circle cx="{kx - 40}" cy="{H}" r="90" fill="{GLOW_PINK}" opacity=".12" filter="url(#b50)"/></g>
<text x="40" y="58" class="h">About</text><rect x="40" y="72" width="28" height="2.5" rx="1.2" fill="{ACCENT}"/>
{"".join(paras)}
<g class="float">{img("keycap.webp", kx, ky, kw, kh)}</g>'''
    save("about.svg", doc(W, H, card(W, H, inner), defs, style, "About"))


def journey(save, EXPERIENCE, EDUCATION):
    W = 1000
    rows, y = [], 104
    for label, items in [("Experience", EXPERIENCE), ("Education", EDUCATION)]:
        rows.append(f'<text x="40" y="{y}" class="lab">{label}</text>')
        y += 30
        for title, place, when in items:
            rows.append(f'<g class="in" style="animation-delay:{.1 + len(rows) * .08:.2f}s">'
                        f'<circle cx="46" cy="{y - 5}" r="4" fill="{ACCENT}"/>'
                        f'<text x="64" y="{y}" class="tt">{esc(title)}</text>'
                        f'<text x="{W - 40}" y="{y}" text-anchor="end" class="when">{esc(when)}</text>'
                        f'<text x="64" y="{y + 22}" class="pl">{esc(place)}</text></g>')
            y += 62
        y += 12
    H = y + 6
    style = f'''
.h {{ font: 600 20px {SANS}; fill: {INK}; }}
.lab {{ font: 500 13px {SANS}; fill: {ACCENT_SOFT}; }}
.tt {{ font: 500 16px {SANS}; fill: {INK}; }}
.pl {{ font: 400 14px {SANS}; fill: {MUTED}; }}
.when {{ font: 400 13.5px {SANS}; fill: {DIM}; }}
.f1 {{ animation: f1 10s ease-in-out infinite; }}
@keyframes f1 {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-5px); }} }}'''
    inner = (f'<text x="40" y="58" class="h">Education &amp; Experience</text>'
             f'<rect x="40" y="72" width="28" height="2.5" rx="1.2" fill="{ACCENT}"/>'
             f'<g class="f1">{img("saturn.webp", W - 150, 22, 110, 62)}</g>' + "".join(rows))
    save("journey.svg", doc(W, H, card(W, H, inner), "", style, "Education and Experience"))


def toolkit(save, TOOLKIT, CERTS):
    W = 1000
    rows = []
    x0, y0, colgap = 40, 104, 30
    colw = (W - 2 * x0 - 2 * colgap) / 3
    cellw, cellh, gap = (colw - 10) / 2, 32, 10
    maxrows = max((len(items) + 1) // 2 for _, items in TOOLKIT)
    for ci, (title, items) in enumerate(TOOLKIT):
        cx0 = x0 + ci * (colw + colgap)
        rows.append(f'<text x="{cx0:.0f}" y="{y0}" class="ct">{esc(title)}</text>'
                    f'<rect x="{cx0:.0f}" y="{y0 + 10}" width="{colw:.0f}" height="1" fill="{LINE}"/>')
        for k, it in enumerate(items):
            x = cx0 + (k % 2) * (cellw + gap)
            yy = y0 + 26 + (k // 2) * (cellh + gap)
            rows.append(f'<g class="in" style="animation-delay:{.1 + ci * .15 + k * .05:.2f}s">'
                        f'<rect x="{x:.1f}" y="{yy}" width="{cellw:.1f}" height="{cellh}" rx="{cellh / 2}" fill="{ACCENT}" fill-opacity=".06" stroke="#2e2e37"/>'
                        f'<text x="{x + cellw / 2:.1f}" y="{yy + 21}" text-anchor="middle" class="chip">{esc(it)}</text></g>')
    y = y0 + 26 + maxrows * (cellh + gap) + 10
    rows.append(f'<line x1="40" y1="{y}" x2="{W - 40}" y2="{y}" stroke="{LINE}" stroke-opacity=".6"/>')
    y += 22
    H = y + 50
    style = f'''
.h {{ font: 600 20px {SANS}; fill: {INK}; }}
.ct {{ font: 500 14px {SANS}; fill: {MUTED}; }}
.chip {{ font: 400 13px {SANS}; fill: {TEXT}; }}
.cert {{ font: 400 13.5px {SANS}; fill: {MUTED}; }}'''
    inner = (f'<text x="40" y="58" class="h">Toolkit</text><rect x="40" y="72" width="28" height="2.5" rx="1.2" fill="{ACCENT}"/>'
             + "".join(rows)
             + f'<text x="40" y="{y + 18}" class="cert in" style="animation-delay:.8s"><tspan fill="{ACCENT_SOFT}">Certified</tspan>'
               f'<tspan dx="14">{esc(CERTS)}</tspan></text>')
    save("toolkit.svg", doc(W, H, card(W, H, inner), "", style, "Toolkit"))
