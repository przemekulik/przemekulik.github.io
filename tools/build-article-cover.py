#!/usr/bin/env python3
"""Make a LinkedIn article cover (1920x1080 PNG) for a piece, in the site's look.
Usage: python3 build-article-cover.py <slug or exact title> [out.png]
The title is read from the piece's front matter in ../src/content/posts/<slug>.md, never typed by hand.
Default output: drafts/<YYYY-MM>-<slug>/cover-<slug>.png next to the site folder, or ./cover-<slug>.png if that folder is missing.
Needs Google Chrome only. Fonts in ./fonts (SIL OFL). Accent is read from ../src/styles/theme.css, like build-piece-pdf.py."""
import html, os, pathlib, re, shutil, subprocess, sys, tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
SITE = TOOLS.parent
POSTS = SITE / "src/content/posts"
FD = TOOLS / "fonts"
W, H = 1920, 1080

def front_matter(p):
    fm = p.read_text().split("---")[1]
    m = re.search(r'^title:\s*"?(.*?)"?\s*$', fm, re.M)
    return m.group(1) if m else None

def find_piece(arg):
    p = POSTS / f"{arg}.md"
    if p.exists():
        return arg, front_matter(p)
    for p in sorted(POSTS.glob("*.md")):
        t = front_matter(p)
        if t and t.casefold() == arg.strip().casefold():
            return p.stem, t
    known = "\n  ".join(p.stem for p in sorted(POSTS.glob("*.md")))
    sys.exit(f"No piece with slug or title '{arg}'. Slugs:\n  {known}")

def accent():
    light = (SITE / "src/styles/theme.css").read_text().split('[data-theme="dark"]')[0]
    pick = re.search(r"--accent: var\(--(\w+)\)", light).group(1)
    return re.search(rf"--{pick}: (#[0-9a-fA-F]{{6}})", light).group(1)

slug, title = find_piece(sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__))
if len(sys.argv) > 2:
    out = pathlib.Path(sys.argv[2])
else:
    drafts = sorted(SITE.parent.glob(f"drafts/*-{slug}"))
    out = (drafts[0] if drafts else pathlib.Path.cwd()) / f"cover-{slug}.png"

# Same layout as the piece #1 cover (30 Nov): title right-aligned, walnut rule, domain under it.
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:SS4;src:url('file://{FD}/source-serif-4-latin-400-normal.woff2');font-weight:400}}
html,body{{margin:0}}
.b{{width:{W}px;height:{H}px;background:#F8F5EE;position:relative;overflow:hidden;color:#1C1B19}}
.c{{position:absolute;right:160px;left:360px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right}}
.t{{font-family:SS4;font-weight:400;font-size:104px;line-height:1.12;letter-spacing:-.012em;text-wrap:balance}}
.rule{{width:96px;height:3px;background:{accent()};margin:64px 0 40px}}
.dom{{font-family:SS4;font-size:56px;letter-spacing:-.01em}}
</style></head><body><div class="b"><div class="c">
<div class="t">{html.escape(title)}</div>
<div class="rule"></div><div class="dom">przemekulik.com</div></div></div></body></html>"""

with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
    f.write(page)
MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
chrome = shutil.which("google-chrome") or (MAC if os.path.exists(MAC) else None)
if not chrome:
    sys.exit("Google Chrome not found.")
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                "--force-device-scale-factor=1", f"--window-size={W},{H}", "--virtual-time-budget=3000",
                f"--screenshot={out.resolve()}", f"file://{f.name}"], check=True, capture_output=True)
os.unlink(f.name)
print(f"{title}\n-> {out}")
