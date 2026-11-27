#!/usr/bin/env python3
"""Make the "PK" favicon (Source Serif 4 semibold, site accent on paper; dark variant via
prefers-color-scheme) as public/favicon.svg, plus public/favicon.ico and public/apple-touch-icon.png.
Needs: fonttools, brotli, pillow; Google Chrome for the PNG render. Colours come from src/styles/theme.css."""
import pathlib, re, subprocess, tempfile, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
css = (ROOT / "src/styles/theme.css").read_text()
light, dark = css.split('[data-theme="dark"]')
def accent(block):
    name = re.search(r"--accent: var\(--(\w+)\)", block).group(1)
    return re.search(rf"--{name}: (#[0-9a-fA-F]{{6}})", block).group(1)
def var(block, n): return re.search(rf"--{n}: (#[0-9a-fA-F]{{6}})", block).group(1)

font = TTFont(ROOT / "tools/fonts/source-serif-4-latin-600-normal.woff2")
gs, cmap = font.getGlyphSet(), font.getBestCmap()
d, x = [], 0
for ch in "PK":
    g = cmap[ord(ch)]
    pen = SVGPathPen(gs)
    gs[g].draw(pen)
    d.append(f'<path transform="translate({x} 0)" d="{pen.getCommands()}"/>')
    x += gs[g].width - 40  # slight tightening
cap = font["OS/2"].sCapHeight or 660
w = x + 40
scale = 64 / max(w, cap) * 0.78
tx = (64 - w * scale) / 2
ty = (64 + cap * scale) / 2
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<style>
  .bg {{ fill: {var(light,'background')}; }} .fg {{ fill: {accent(light)}; }}
  @media (prefers-color-scheme: dark) {{ .bg {{ fill: {var(dark,'background')}; }} .fg {{ fill: {accent(dark)}; }} }}
</style>
<rect class="bg" width="64" height="64" rx="12"/>
<g class="fg" transform="translate({tx:.2f} {ty:.2f}) scale({scale:.5f} {-scale:.5f})">{"".join(d)}</g>
</svg>
'''
(ROOT / "public/favicon.svg").write_text(svg)

# PNGs via Chrome (light colours), then ICO
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
with tempfile.TemporaryDirectory() as t:
    html = pathlib.Path(t, "f.html")
    html.write_text(f'<html><body style="margin:0;background:transparent">{svg.replace("@media", "@media not all and")}</body></html>'.replace("<svg ", '<svg width="180" height="180" '))
    png = pathlib.Path(t, "f.png")
    subprocess.run([chrome, "--headless=new", f"--user-data-dir={t}/prof", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", "--window-size=180,180", f"--screenshot={png}", html.as_uri()],
                   check=True, capture_output=True, timeout=60)
    img = Image.open(png).convert("RGBA").crop((0, 0, 180, 180))
    img.save(ROOT / "public/apple-touch-icon.png")
    img.save(ROOT / "public/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("favicon.svg, favicon.ico, apple-touch-icon.png")
