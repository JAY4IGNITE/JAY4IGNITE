"""Generate GitHub-safe About Me panels. Run: python scripts/about.py."""

import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STICKER = base64.b64encode((ROOT / "assets/laptop_sprite.png").read_bytes()).decode()
BIO = (
    "I'm Jaya Sai Krishna, a Computer Science and Engineering student at Aditya University. "
    "I build useful web applications with Python and AI, from adaptive learning to code intelligence. "
    "I'm strengthening my data structures and algorithms foundations through hands-on project work. "
    "I got into coding to build the tools I wanted to use. That still shapes the projects I choose."
)


def panel(mobile=False):
    width, height = (480, 600) if mobile else (840, 430)
    left = 32 if mobile else 42
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
  width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">
  <title id="title">About Jaya Sai Krishna</title>
  <desc id="description">{escape(BIO)} Original orange coding sticker included.</desc>
  <style>
    .color-start {{ animation: color-start 12s ease-in-out infinite; }}
    .color-end {{ animation: color-end 12s ease-in-out infinite; }}
    .aurora-emerald {{ animation: drift-emerald 14s ease-in-out infinite alternate; }}
    .aurora-gold {{ animation: drift-gold 11s ease-in-out infinite alternate; }}
    .frame-light {{ animation: frame-travel 9s linear infinite; }}
    @keyframes color-start {{
      0%, 100% {{ stop-color: #163b31; }}
      50% {{ stop-color: #222923; }}
    }}
    @keyframes color-end {{
      0%, 100% {{ stop-color: #342d21; }}
      50% {{ stop-color: #15382e; }}
    }}
    @keyframes drift-emerald {{
      from {{ transform: translate(0, 0); opacity: .65; }}
      to {{ transform: translate({width*.48}px, {height*.38}px); opacity: .95; }}
    }}
    @keyframes drift-gold {{
      from {{ transform: translate(0, 0); opacity: .9; }}
      to {{ transform: translate(-{width*.42}px, -{height*.35}px); opacity: .55; }}
    }}
    @keyframes frame-travel {{ to {{ stroke-dashoffset: -100; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .color-start, .color-end, .aurora-emerald, .aurora-gold, .frame-light {{ animation: none; }}
    }}
  </style>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop class="color-start" stop-color="#163b31"/><stop offset=".5" stop-color="#0d1117"/><stop class="color-end" offset="1" stop-color="#342d21"/>
    </linearGradient>
    <radialGradient id="emerald-glow">
      <stop stop-color="#3fb986" stop-opacity=".58"/><stop offset="1" stop-color="#3fb986" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gold-glow">
      <stop stop-color="#c7a564" stop-opacity=".65"/><stop offset="1" stop-color="#c7a564" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="frame" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#85bfa0"/><stop offset=".5" stop-color="#665d45"/><stop offset="1" stop-color="#d8bd83"/>
    </linearGradient>
    <clipPath id="panel-clip"><rect x="3" y="3" width="{width-6}" height="{height-6}" rx="23"/></clipPath>
  </defs>
  <rect x="2" y="2" width="{width-4}" height="{height-4}" rx="24" fill="url(#background)" stroke="url(#frame)" stroke-width="2"/>
  <g clip-path="url(#panel-clip)">
    <ellipse class="aurora-emerald" cx="{width*.12}" cy="{height*.12}" rx="{width*.65}" ry="{height*.85}" fill="url(#emerald-glow)"/>
    <ellipse class="aurora-gold" cx="{width*.92}" cy="{height*.9}" rx="{width*.6}" ry="{height*.9}" fill="url(#gold-glow)"/>
    <rect width="{width}" height="{height}" fill="#0d1117" opacity=".32"/>
  </g>
  <rect class="frame-light" x="2" y="2" width="{width-4}" height="{height-4}" rx="24" fill="none" stroke="#f4dfac" stroke-width="3" pathLength="100" stroke-dasharray="9 91" stroke-linecap="round"/>
  <rect x="12" y="12" width="{width-24}" height="{height-24}" rx="15" fill="none" stroke="#d1bf96" stroke-opacity=".12"/>
  <path d="M{left} 48h32" stroke="#d8bd83" stroke-width="3" stroke-linecap="round"/>
  <g font-family="Segoe UI, Arial, sans-serif">''']

    def text(y, value, size=22, color="#d6dcd7", weight=400):
        parts.append(f'<text x="{left}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>')

    text(88, "Jaya Sai Krishna", 34 if mobile else 38, "#f5f2e9", 700)
    text(119, "CSE student · Aditya University", 20, "#cbb98e")
    if mobile:
        lines = [
            (174, "I build useful web applications"),
            (205, "with Python and AI — from adaptive"),
            (236, "learning to code intelligence."),
            (291, "I got into coding to build the tools"),
            (322, "I wanted to use. That still shapes"),
            (353, "the projects I choose."),
        ]
        divider, learning = 389, 427
        sticker = (310, 380, 144, 196)
        learning_lines = ["Strengthening my", "DSA foundations", "through hands-on", "project work."]
    else:
        lines = [
            (175, "I build useful web applications with Python and AI,"),
            (206, "from adaptive learning to code intelligence."),
            (255, "I got into coding to build the tools I wanted to use."),
            (286, "That still shapes the projects I choose."),
        ]
        divider, learning = 315, 347
        sticker = (624, 117, 180, 245)
        learning_lines = ["Strengthening my DSA foundations through project work."]
    for y, line in lines:
        text(y, line)
    parts.append(f'<path d="M{left} {divider}H{width-left}" stroke="#b6b6a2" stroke-opacity=".2"/>')
    text(learning, "LEARNING, EVERY DAY", 14, "#cbb98e", 600)
    for index, line in enumerate(learning_lines):
        text(learning + 30 + index * 28, line, 21)
    x, y, w, h = sticker
    parts.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{STICKER}"/>')
    parts.append('</g></svg>\n')
    return "\n".join(parts)


if __name__ == "__main__":
    for name, mobile in [("about-me.svg", False), ("about-me-mobile.svg", True)]:
        (ROOT / "assets" / name).write_text(panel(mobile), encoding="utf-8")
        print(f"Generated assets/{name}")
