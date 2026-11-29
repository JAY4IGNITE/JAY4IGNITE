"""Build the README's dark-gradient SVG panels from the existing profile assets.

Run with Python's standard library: python scripts/profile_design.py
The responsive variants keep type readable without CSS that GitHub strips.
"""

import base64
import html
import json
from pathlib import Path
import re
import textwrap
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "profile"
SURFACE, INK, MUTED, ACCENT, LINE = "#121923", "#f2ede4", "#a9b0bb", "#d6ac7b", "#33404e"
NS = "{http://www.w3.org/2000/svg}"


def text(value, x, y, size=18, color=INK, serif=False, weight=400):
    font = "Georgia, 'Times New Roman', serif" if serif else "'Segoe UI', Arial, sans-serif"
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-family="{font}" font-weight="{weight}" text-anchor="middle">'
            f'{html.escape(str(value))}</text>')


def line(x1, y, x2):
    return f'<path d="M{x1} {y}H{x2}" stroke="{LINE}" stroke-linecap="round"/>'


def image(file, x, y, width, height, *, still=False, blend=False):
    path = ROOT / file
    optimized = ROOT / "assets" / "profile-source" / (path.stem + ".webp")
    if path.suffix == ".png" and optimized.exists():
        path = optimized
    data = path.read_bytes()
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp"}[path.suffix]
    if mime == "image/svg+xml":
        source = data.decode("utf-8")
        if still:
            source = re.sub(r"<style>.*?</style>", "", source, flags=re.S)
        if blend:
            root = ET.fromstring(source)
            background = root.find(f"{NS}rect")
            if background is not None:
                background.set("fill", "none")
            source = ET.tostring(root, encoding="unicode")
        data = source.encode("utf-8")
    encoded = base64.b64encode(data).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{width}" height="{height}" '
            f'href="data:{mime};base64,{encoded}"/>')


def panel(name, width, height, body, description):
    OUT.mkdir(exist_ok=True)
    radius = 20 if width <= 400 else 28
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">'
           f'<title id="title">{html.escape(description)}</title>'
           '<defs><linearGradient id="surface" x1="0" y1="0" x2="1" y2="1">'
           '<stop stop-color="#10151f"/><stop offset=".58" stop-color="#182737"/>'
           '<stop offset="1" stop-color="#24262c"/></linearGradient>'
           '<radialGradient id="glow" cx="1" cy="0" r="1">'
           '<stop stop-color="#b27c4c" stop-opacity=".10"/>'
           '<stop offset="1" stop-color="#b27c4c" stop-opacity="0"/></radialGradient>'
           f'<clipPath id="panel-clip"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath></defs>'
           '<g clip-path="url(#panel-clip)">'
           f'<rect width="{width}" height="{height}" fill="url(#surface)"/>'
           f'<rect width="{width}" height="{height}" fill="url(#glow)"/>'
           + "".join(body) + "</g></svg>\n")
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


def stats():
    root = ET.parse(ROOT / "assets/card-stats-light.svg").getroot()
    items = ["".join(e.itertext()).strip() for e in root.iter(f"{NS}text")]
    labels = ["Total stars", "Public repos", "Followers", "Contributions (1y)", "Current streak", "Longest streak"]
    values = []
    for label in labels:
        index = items.index(label)
        values.append((items[index - 1], label))
    return values


def languages():
    root = ET.parse(ROOT / "assets/metrics.languages.svg").getroot()
    content = " ".join(root.itertext())
    found = re.findall(r"([A-Za-z+#]+(?: [A-Za-z]+)?)\s+[\d.]+\s+(?:MB|kB|B)\s+([\d.]+)%", content)
    if not found:
        raise ValueError("No language percentages found in metrics.languages.svg")
    return sorted([(name, float(value)) for name, value in found], key=lambda v: -v[1])


def build(mobile=False):
    w = 400 if mobile else 800
    suffix = "-mobile" if mobile else ""
    c = w / 2

    body = [image("assets/portrait.svg", c - 85, 24, 170, 170, still=True),
            text("Jaya Sai Krishna", c, 244, 34 if mobile else 46, serif=True),
            text("Full Stack Python & AI Developer", c, 278, 17 if mobile else 20, MUTED),
            line(c - 28, 311, c + 28)]
    panel("intro" + suffix, w, 332, body, "Jaya Sai Krishna. Full Stack Python and AI Developer.")

    size = 68 if mobile else 90
    body = [image("assets/cat.png", 24, 8, size, size),
            image("assets/cat_peace.png", w - 24 - size, 8, size, size)]
    panel("cats" + suffix, w, size + 24, body, "Original cat stickers: left and right below the social links.")

    quote_center = 172 if mobile else 355
    body = [text("Build the tools", quote_center, 62, 30 if mobile else 42, serif=True),
            text("you wish existed.", quote_center, 105, 30 if mobile else 42, ACCENT, serif=True),
            image("assets/laptop_sprite.png", w - (86 if mobile else 158), 33, 66 if mobile else 110, 82 if mobile else 136),
            line(32, 140, w - 32),
            text("Computer Science and Engineering", c, 185, 18 if mobile else 21),
            text("at Aditya University", c, 214, 18 if mobile else 21, weight=600),
            text("Learning data structures and algorithms.", c, 249, 16 if mobile else 18, MUTED),
            line(32, 280, w - 32),
            text("2nd among 160 teams", c, 333, 30 if mobile else 38, serif=True),
            text("Project Space Hackathon · team placement", c, 365, 16 if mobile else 18, MUTED)]
    panel("about" + suffix, w, 392, body, "Build the tools you wish existed. Computer Science and Engineering at Aditya University; learning data structures and algorithms. Our team placed second among 160 teams at the Project Space Hackathon.")

    for platform, solved, rating in [("leetcode", "454", "1,689"), ("codechef", "560", "1,400")]:
        positions = (130, 285) if mobile else (325, 525)
        body = [image(f"assets/{platform}.svg", 32 if mobile else 175, 35, 28, 28),
                text(solved, positions[0], 55, 30, weight=600),
                text("problems solved", positions[0], 80, 16 if mobile else 14, MUTED),
                text(rating, positions[1], 55, 30, weight=600),
                text("contest rating", positions[1], 80, 16 if mobile else 14, MUTED)]
        height = 104
        if platform == "codechef":
            body.append(text("Profile stats checked 29 November 2026", c, 116, 14, MUTED))
            height = 140
        panel(platform + suffix, w, height, body, f"{platform.title()}: {solved} problems solved, {rating} contest rating. Checked 29 November 2026.")

    body = []
    for i, (name, iw) in enumerate([("web", 352 if mobile else 442), ("backend", 217), ("core", 217), ("tools", 273)]):
        body.append(image(f"assets/tech-{name}.svg", (w - iw) / 2, 32 + i * 58, iw, 40))
    panel("skills" + suffix, w, 274, body, "Technologies: React, TypeScript, JavaScript, Tailwind CSS, HTML, CSS, Vite, Three.js; Node.js, Java, PostgreSQL, MongoDB; Python, C++, PyTorch, TensorFlow; Git, GitHub, VS Code, Windows and Vercel.")

    margin = 16 if mobile else 32
    iw = w - margin * 2
    chart_h = round(iw * 850 / 1280)
    root = ET.parse(ROOT / "dist/snake.svg").getroot()
    box = [float(v) for v in root.get("viewBox").split()]
    snake_h = round(iw * box[3] / box[2])
    body = [image("profile-3d-contrib/profile-night-green.svg", margin, 16, iw, chart_h, blend=True),
            image("dist/snake-dark.svg", margin, 32 + chart_h, iw, snake_h)]
    panel("activity" + suffix, w, chart_h + snake_h + 52, body, "Live 3D contribution calendar and contribution snake.")

    body = [image("assets/music_sprite_cropped.png", 20, 20, 62 if mobile else 96, 92 if mobile else 110),
            image("assets/detective_sprite.png", w - (82 if mobile else 116), 20, 62 if mobile else 96, 82 if mobile else 100)]
    cols = 2 if mobile else 3
    start = 144 if mobile else 176
    for i, (value, label) in enumerate(stats()):
        x = (i % cols + 0.5) * w / cols
        y = start + (i // cols) * 76
        body += [text(value, x, y, 30 if mobile else 36, weight=600), text(label, x, y + 24, 16 if mobile else 14, MUTED)]
    base = start + (3 if mobile else 2) * 76 + 24
    body.append(line(32, base - 12, w - 32))
    langs = languages()
    for i, (name, value) in enumerate(langs):
        col = 0 if mobile else i % 2
        row = i if mobile else i // 2
        left = 32 + col * (w / 2)
        span = w - 64 if mobile else w / 2 - 64
        y = base + 24 + row * 48
        body.append(f'<text x="{left}" y="{y}" fill="{INK}" font-size="15" font-family="Segoe UI, Arial">{html.escape(name)}</text>')
        body.append(f'<text x="{left + span}" y="{y}" fill="{MUTED}" text-anchor="end" font-size="14" font-family="Segoe UI, Arial">{value:g}%</text>')
        body.append(f'<rect x="{left}" y="{y + 10}" width="{span}" height="3" fill="{LINE}"/>')
        body.append(f'<rect x="{left}" y="{y + 10}" width="{span * value / 100:.2f}" height="3" fill="{ACCENT}"/>')
    height = base + (len(langs) if mobile else (len(langs) + 1) // 2) * 48 + 32
    panel("statistics" + suffix, w, height, body, "GitHub statistics and language percentages, with the music sticker on the left and detective sticker on the right. " + "; ".join(f"{v} {k}" for v, k in stats()))

    body = [image("assets/astronaut.png", w - (112 if mobile else 164), 8, 88 if mobile else 132, 64 if mobile else 92)]
    panel("astronaut" + suffix, w, 84 if mobile else 112, body, "Original astronaut sticker on the right above the projects.")
    projects = json.loads((ROOT / "assets/projects.json").read_text(encoding="utf-8"))["projects"]
    for project in projects:
        lines = textwrap.wrap(project["description"], width=40 if mobile else 76)
        body = [text(project["repo"], c, 45, 27 if mobile else 32, serif=True)]
        for i, content in enumerate(lines):
            body.append(text(content, c, 80 + i * 25, 17 if mobile else 18, MUTED))
        bottom = 108 + len(lines) * 25
        body.append(line(32, bottom - 12, w - 32))
        panel(project["repo"] + suffix, w, bottom, body, project["repo"] + ": " + project["description"])


if __name__ == "__main__":
    build()
    build(mobile=True)
    print(f"Built responsive profile panels in {OUT}")
