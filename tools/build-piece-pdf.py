#!/usr/bin/env python3
"""Typeset a piece as a PDF in the site's look (Source Serif 4 text, Inter small text, paper background, site accent).
Usage: python3 build-piece-pdf.py <piece.md> <out.pdf> "<byline>" ["<end note>"]
Uses only the text above the first '---' line. Needs: python packages markdown and pypdf, Google Chrome. Fonts in ./fonts (SIL OFL). Accent is read from ../src/styles/theme.css, so the site's accent switch applies here too."""
import markdown, re, subprocess, sys, pathlib, os, tempfile, shutil
from pypdf import PdfReader, PdfWriter
src, out, byline = sys.argv[1], sys.argv[2], sys.argv[3]
note = sys.argv[4] if len(sys.argv) > 4 else ""
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
def face(fam, f, w, st="normal"):
    return f"@font-face{{font-family:'{fam}';src:url('file://{FD}/{f}-latin-{w}-{st}.woff2');font-weight:{w};font-style:{st}}}"
FACES = "".join([face("Inter","inter",w) for w in (400,500,600)] + [face("Source Serif 4","source-serif-4",w) for w in (400,600,700)] + [face("Source Serif 4","source-serif-4",400,"italic")])
text = pathlib.Path(src).read_text().split("\n---")[0]
title = re.search(r"^# (.+)$", text, re.M).group(1)
body = markdown.markdown(re.sub(r"^# .+\n", "", text, count=1, flags=re.M), extensions=["smarty"])
body = re.sub(r"(https://[^\s,)<]+)", r'<a href="\1">\1</a>', body)
THEME = pathlib.Path(__file__).resolve().parent.parent / "src/styles/theme.css"
_light = THEME.read_text().split('[data-theme="dark"]')[0]
_pick = re.search(r"--accent: var\(--(\w+)\)", _light).group(1)
A = re.search(rf"--{_pick}: (#[0-9a-fA-F]{{6}})", _light).group(1)
PAPER, TEXT, MUTED = "#f8f5ee", "#1c1b19", "#5f5b54"
css = f"""{FACES}
*{{font-variant-ligatures:common-ligatures}} html,body{{margin:0;background:{PAPER}}}
@page{{size:A4;margin:22mm 24mm 24mm 24mm;background:{PAPER};
 @bottom-left{{content:"Przemek Kulik · przemekulik.com";font:7.5pt Inter;color:{MUTED}}}
 @bottom-right{{content:counter(page);font:500 7.5pt Inter;color:{MUTED}}}}}
body{{font-family:'Source Serif 4';font-size:10.5pt;line-height:1.55;color:{TEXT}}}
.hdr{{border-bottom:0.5pt solid #ddd6c8;padding:0 0 12pt;margin:0 0 18pt}}
h1{{font-family:'Source Serif 4';font-weight:600;font-size:22pt;line-height:1.15;margin:0 0 6pt;text-wrap:balance}}
.by{{font-family:Inter;font-size:8.5pt;color:{MUTED};margin:0}}
h2{{font-family:'Source Serif 4';font-weight:600;font-size:13pt;margin:16pt 0 4pt;break-after:avoid}}
p{{margin:0 0 7pt}} ul{{margin:0 0 7pt;padding-left:14pt}} li{{margin-bottom:4pt}} li::marker{{color:{MUTED}}}
p,li{{orphans:2;widows:2}} a{{color:{A};text-decoration:none;word-break:break-all}}
.note{{margin-top:18pt;font-family:Inter;font-size:8pt;color:{MUTED}}}"""
note_html = f'<p class="note">{note}</p>' if note else ""
html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body><div class="hdr"><h1>{title}</h1><p class="by">{byline}</p></div>{body}{note_html}</body></html>'
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as h:
    h.write(html)
MAC="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
chrome = shutil.which("google-chrome") or (MAC if os.path.exists(MAC) else None)
raw = out + ".tmp.pdf"
subprocess.run([chrome,"--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={os.path.abspath(raw)}",h.name],check=True,capture_output=True)
# Metadata: author only; remove the browser/engine stamps Chrome writes
w = PdfWriter(clone_from=PdfReader(raw))
w._info.get_object().clear()
w.add_metadata({"/Title": title, "/Author": "Przemek Kulik", "/Creator": "Przemek Kulik", "/Producer": ""})
with open(out, "wb") as f: w.write(f)
os.remove(raw); os.remove(h.name)
print(out)
