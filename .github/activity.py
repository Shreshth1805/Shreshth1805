"""Render the public stats and language data on a single opaque background."""
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from html import escape

def fields(path):
    with urlopen("https://github-readme-stats.vercel.app/api" + path, timeout=25) as response:
        root = ET.fromstring(response.read(250000))
    return [(node.get("data-testid"), "".join(node.itertext()).strip())
            for node in root.findall(".//{*}text")]

stats = dict(fields("?username=Shreshth1805&hide_rank=true"))
languages = [name for key, name in fields(
    "/top-langs/?username=Shreshth1805&layout=compact&hide_progress=true&langs_count=8"
) if key == "lang-name"]
if not languages:
    raise ValueError("No language data returned")

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="300" viewBox="0 0 960 300" style="background:#080808">',
       '<rect width="960" height="300" fill="#080808"/>',
       '<path d="M480 24V270" stroke="#401414" stroke-width="2"/>']

def text(x, y, value, size=22, color="#f5f5f5", weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(value)}</text>')

for x, title in [(36, "GitHub stats"), (514, "Most used languages")]:
    text(x, 53, title, 29, "#ff3838", 700)
for i, (key, label) in enumerate([("stars", "Stars earned"), ("commits", "Commits this past year"),
                                  ("prs", "Pull requests"), ("issues", "Issues"),
                                  ("contribs", "Repos contributed to (12 mo.)")]):
    y = 100 + i * 40
    text(36, y, label)
    text(394, y, stats[key], 23, "#ff4848", 700)
for i, name in enumerate(languages[:8]):
    x, y = 514 + 180 * (i // 4), 102 + 48 * (i % 4)
    svg.append(f'<circle cx="{x+5}" cy="{y-7}" r="5" fill="#ff3838"/>')
    text(x + 22, y, name, min(22, 345 // max(1, len(name))))
svg.append("</svg>")
Path("dist/activity.svg").write_text("\n".join(svg), encoding="utf-8")

light = "\n".join(svg)
for dark, green in {
    "#080808": "#ffffff", "#401414": "#cbe9db", "#f5f5f5": "#123f32",
    "#ff3838": "#006c45", "#ff4848": "#007e50",
}.items():
    light = light.replace(dark, green)
Path("dist/activity-light.svg").write_text(light, encoding="utf-8")
