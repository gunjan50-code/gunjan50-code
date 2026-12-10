"""
Shared minimal look for every SVG on the profile. Near-black, white type,
grey structure, purple used only as a rare accent. All art is plain SVG with
CSS/SMIL animation, so it renders inside GitHub's <img> sandbox.
"""

BG = "#050507"
CARD = "#0b0b0e"
LINE = "#23232b"
INK = "#fafafa"
TEXT = "#c9c9d3"
MUTED = "#9a9aa8"
DIM = "#6f6f7d"
ACCENT = "#8b5cf6"
ACCENT_SOFT = "#c4b5fd"
GLOW_PINK = "#e879f9"

SANS = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def doc(w, h, body, defs="", style="", label="Gunjan Gupta"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<defs>{RIM_DEFS}{defs}</defs>\n<style>{BASE_CSS}{style}</style>\n{body}\n</svg>\n')


RIM_DEFS = '''<linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".35" stop-color="#fff" stop-opacity=".06"/>
  <stop offset="1" stop-color="#fff" stop-opacity=".04"/></linearGradient>'''

BASE_CSS = '''
.in { opacity: 0; animation: in 1s ease-out forwards; }
@keyframes in { from { opacity: 0; transform: translateY(5px); } to { opacity: 1; transform: none; } }
'''


def card(w, h, inner, rx=16):
    """Near-black panel with a thin, top-lit glass edge."""
    return (f'<rect width="{w}" height="{h}" rx="{rx}" fill="{CARD}"/>{inner}'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="url(#rim)"/>')


def text_width(s, size):
    """Rough width estimate so chips and wrapping line up without a font engine."""
    w = 0
    for ch in s:
        if ch in "il.,:;|!'() ":
            w += 0.3
        elif ch in "mwMW@":
            w += 0.85
        elif ch.isupper() or ch.isdigit():
            w += 0.64
        else:
            w += 0.53
    return w * size


def wrap(text, size, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_width(t, size) > max_w and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines
