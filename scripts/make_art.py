#!/usr/bin/env python3
"""
Builds the static profile art into assets/: the hero banner, the two link
buttons, and the About / Toolkit cards. Edit the content below, then run:
    python scripts/make_art.py
Stats are separate and refreshed daily by render_stats_svg.py.
"""
import os

from theme import (BG, LINE, INK, TEXT, MUTED, DIM, ACCENT, GLOW_PINK, SANS,
                   esc, doc, card, text_width, wrap)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets")
KEYCAP = os.path.join(ROOT, "art-src", "keycap.webp")

# ---------------------------------------------------------------- content ---
NAME = "Gunjan Gupta"
ROLE = "AI & Data Science  ·  UI/UX Design"

ABOUT = [
    "I did my diploma in Electronics & Telecommunication, then moved to AI & Data Science for my degree. "
    "I'm now in my final year at DYPIEMR, Akurdi (Pune).",
    "I mostly work with Python and SQL, and I've worked as a web developer and automation intern at The Scaling Point (UK).",
    "Outside tech, I like designing, journaling, movies and travelling.",
]
EXPERIENCE = [
    ("Web Developer & Automation Intern", "The Scaling Point (UK) · Remote", "Jan – Mar 2026"),
]
EDUCATION = [
    ("B.E. Artificial Intelligence & Data Science", "D.Y. Patil College of Engineering, Management & Research, Pune", "2027 · CGPA 8.18"),
    ("Diploma, Electronics & Telecommunication", "Government Polytechnic, Ahilyanagar", "First Class with Distinction"),
]
TOOLKIT = [
    ("Languages", ["Python", "SQL", "C++", "JavaScript", "HTML", "CSS"]),
    ("Data & ML", ["pandas", "scikit-learn", "PyTorch", "Transformers", "NetworkX"]),
    ("Analytics & Apps", ["Power BI", "DAX", "MySQL", "SQLite", "Streamlit", "Flask", "Git"]),
]
CERTS = "OCI Generative AI Professional  ·  OCI Foundations of AI  ·  CS50 Python, Harvard"


def save(name, svg):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# ------------------------------------------------------------ link buttons --
def link_button(fname, label, icon):
    W, H = 168, 50
    defs = '''<linearGradient id="sh" x1="-1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
  <stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  <animate attributeName="x1" values="-1;-1;1" keyTimes="0;.7;1" dur="6s" repeatCount="indefinite"/>
  <animate attributeName="x2" values="0;0;2" keyTimes="0;.7;1" dur="6s" repeatCount="indefinite"/></linearGradient>'''
    style = f'.lbl {{ font: 500 15px {SANS}; fill: {INK}; }}'
    body = f'''<rect width="{W}" height="{H}" rx="12" fill="#0f0f13"/>
<rect width="{W}" height="{H}" rx="12" fill="url(#sh)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="url(#rim)"/>
<g transform="translate(20,15)">{icon}</g>
<text x="52" y="30" class="lbl">{esc(label)}</text>
<path d="M{W - 30},{H / 2 + 4} l8,-8 m-6,0 h6 v6" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round"/>'''
    save(fname, doc(W, H, body, defs, style, label))


LINKEDIN_ICON = ('<rect width="20" height="20" rx="4" fill="none" stroke="#fafafa" stroke-width="1.4"/>'
                 '<path d="M6,9 v6 M6,5.6 v.1 M9.5,15 v-6 M9.5,11.5 c0,-3 5,-3.4 5,0 v3.5" fill="none" stroke="#fafafa" '
                 'stroke-width="1.6" stroke-linecap="round"/>')
MAIL_ICON = ('<rect y="2" width="21" height="16" rx="3" fill="none" stroke="#fafafa" stroke-width="1.4"/>'
             '<path d="M2,5 L10.5,11 L19,5" fill="none" stroke="#fafafa" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/>')


def bust_cache():
    """Tag each asset link in README.md with a hash of the file, so browsers and
    GitHub's image cache fetch the new version as soon as it changes."""
    import hashlib
    import re
    readme = os.path.join(ROOT, "README.md")
    with open(readme, encoding="utf-8") as f:
        md = f.read()

    def tag(m):
        path = os.path.join(ROOT, "assets", m.group(1))
        with open(path, "rb") as f:
            v = hashlib.sha1(f.read()).hexdigest()[:8]
        return f'src="./assets/{m.group(1)}?v={v}"'
    md = re.sub(r'src="\./assets/([\w.-]+\.(?:svg|webp))(?:\?v=\w+)?"', tag, md)
    with open(readme, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)


if __name__ == "__main__":
    import sections
    sections.hero(save, NAME, ROLE)
    link_button("link-linkedin.svg", "LinkedIn", LINKEDIN_ICON)
    link_button("link-email.svg", "Email", MAIL_ICON)
    sections.about(save, ABOUT, KEYCAP)
    sections.journey(save, EXPERIENCE, EDUCATION)
    sections.toolkit(save, TOOLKIT, CERTS)
    bust_cache()
    print("art written to", OUT)
