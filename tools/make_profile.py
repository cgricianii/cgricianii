"""Build the GitHub profile assets: banner (light/dark), pixel divider and pixel icons.

Palette and pixel bitmaps come from cgricianii.github.io so the profile and the site look like one brand.
"""
import json
import math
import random
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
(OUT / "assets" / "icons").mkdir(parents=True, exist_ok=True)
PIX = json.load(open("Path(__file__).with_name("pixels.json")", encoding="utf-8"))

LIGHT = dict(bg="#f5f1e8", border="#ded6c8", dot="#cdc4b3", ink="#2a2724", ink2="#5b554d", muted="#8a8378",
             moss="#586f55", sage="#8ea587", sage2="#c2d0ba", blush="#c2958b", blush2="#f0dfd9", node="#fbf9f4",
             ring="#d3cab9", grass=["#c2d0ba", "#8ea587", "#6f8a6a", "#586f55"])
DARK = dict(bg="#1c1a17", border="#34302a", dot="#3b3730", ink="#efe9dd", ink2="#cfc6b8", muted="#9b9384",
            moss="#9db596", sage="#7f9779", sage2="#4f6150", blush="#d4a79d", blush2="#4a3934", node="#26231f",
            ring="#4a453d", grass=["#3f4e40", "#566b55", "#6f8a6a", "#8ea587"])

SERIF = "Fraunces, Georgia, 'Times New Roman', serif"
SANS = "Inter, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def grass(width, height, y0, palette, seed, flowers="#c2958b", px=4):
    """Pixel grass: one column of blades every px, rooted at y0 + height."""
    rnd = random.Random(seed)
    out = []
    base = y0 + height
    for x in range(0, width, px):
        h = rnd.choice([1, 1, 2, 2, 2, 3, 3, 4, 5])
        if rnd.random() < 0.08:
            h += 2
        for k in range(h):
            shade = palette[min(len(palette) - 1, k + (1 if rnd.random() < 0.35 else 0))]
            out.append(f'<rect x="{x}" y="{base - (k + 1) * px}" width="{px}" height="{px}" fill="{palette[::-1][min(k, len(palette) - 1)] if k == 0 else shade}"/>')
        if rnd.random() < 0.035:
            top = base - (h + 1) * px
            out.append(f'<rect x="{x}" y="{top}" width="{px}" height="{px}" fill="{flowers}"/>')
    return "".join(out)


def pixel_group(name, x, y, cell, c1, c2):
    rows = PIX[name]
    out = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in "#o":
                out.append(f'<rect x="{x + i * cell}" y="{y + j * cell}" width="{cell}" height="{cell}" fill="{c1 if ch == "#" else c2}"/>')
    return "".join(out)


def banner(p, dark):
    W, H = 1200, 330
    cx, cy, r = 955, 150, 82
    stages = ["design", "produce", "use", "collect", "sort", "recycle"]
    nodes, labels = [], []
    period = 9.0
    for i, s in enumerate(stages):
        a = math.radians(-90 + 60 * i)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        lx, ly = cx + (r + 22) * math.cos(a), cy + (r + 22) * math.sin(a)
        anchor = "middle" if abs(math.cos(a)) < 0.2 else ("start" if math.cos(a) > 0 else "end")
        if abs(math.cos(a)) < 0.2:
            ly += -6 if math.sin(a) < 0 else 14
        else:
            ly += 5
        delay = period * i / 6
        nodes.append(f'<rect class="n" style="animation-delay:{delay:.2f}s" x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12"/>')
        labels.append(f'<text class="l" style="animation-delay:{delay:.2f}s" x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}">{s}</text>')
    ring = f"M {cx} {cy - r} A {r} {r} 0 1 1 {cx - 0.01} {cy - r}"
    leaf = pixel_group("leaf", cx - 22, cy - 22, 4, p["moss"], p["blush"])
    g = grass(W, 34, H - 40, p["grass"], 7, p["blush"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Cristina Gricianii — Data &amp; AI for a Circular Economy</title>
<desc id="d">Banner with a small animated loop: design, produce, use, collect, sort, recycle.</desc>
<style>
.n{{fill:{p["node"]};stroke:{p["moss"]};stroke-width:2;animation:pulse {period}s step-end infinite}}
.l{{font:500 14px {MONO};fill:{p["ink2"]};animation:lab {period}s step-end infinite}}
@keyframes pulse{{0%{{fill:{p["blush"]};stroke:{p["blush"]}}}16.66%{{fill:{p["node"]};stroke:{p["moss"]}}}}}
@keyframes lab{{0%{{fill:{p["blush"]}}}16.66%{{fill:{p["ink2"]}}}}}
@media (prefers-reduced-motion:reduce){{.n,.l,.dotm{{animation:none}}}}
</style>
<defs>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><rect x="8" y="8" width="2" height="2" fill="{p["dot"]}"/></pattern>
<clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#dots)" opacity=".8"/>
{g}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="{p["border"]}" stroke-width="2"/>
<text x="64" y="86" style="font:500 15px {MONO};letter-spacing:1px" fill="{p["moss"]}">[ data × circular economy ]</text>
<text x="62" y="158" style="font:400 64px {SERIF}" fill="{p["ink"]}">Cristina <tspan style="font-style:italic" fill="{p["moss"]}">Gricianii</tspan></text>
<text x="64" y="204" style="font:400 26px {SERIF}" fill="{p["ink2"]}">Data &amp; AI for a Circular Economy</text>
<text x="64" y="240" style="font:400 16px {SANS}" fill="{p["muted"]}">EPR audits · automation · AI tools  —  Paris</text>
<path d="{ring}" fill="none" stroke="{p["ring"]}" stroke-width="2" stroke-dasharray="4 6"/>
{leaf}
{"".join(nodes)}
{"".join(labels)}
<rect class="dotm" width="8" height="8" x="-4" y="-4" fill="{p["blush"]}">
<animateMotion dur="{period}s" repeatCount="indefinite" path="{ring}"/>
</rect>
</svg>
'''


def divider(p):
    W, H = 1200, 30
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'shape-rendering="crispEdges" aria-hidden="true">{grass(W, H, 0, p["grass"], 11, p["blush"])}</svg>\n')


def icon(name):
    # mid tones read well on GitHub's light and dark themes
    body = pixel_group(name, 0, 0, 1, "#6f8a6a", "#c2958b")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 13 13" width="26" height="26" '
            f'shape-rendering="crispEdges" aria-hidden="true">{body}</svg>\n')


(OUT / "assets" / "banner-light.svg").write_text(banner(LIGHT, False), encoding="utf-8")
(OUT / "assets" / "banner-dark.svg").write_text(banner(DARK, True), encoding="utf-8")
(OUT / "assets" / "grass-light.svg").write_text(divider(LIGHT), encoding="utf-8")
(OUT / "assets" / "grass-dark.svg").write_text(divider(DARK), encoding="utf-8")
for n in ["leaf", "chart", "gear", "cycle", "yarn", "tag"]:
    (OUT / "assets" / "icons" / f"{n}.svg").write_text(icon(n), encoding="utf-8")
print("ok")
