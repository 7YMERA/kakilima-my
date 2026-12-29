#!/usr/bin/env python3
"""Build & render all 9 KakiLima topic deep-dive Instagram carousel posts (1080x1350 PNGs)."""

import functools
import http.server
import math
import socketserver
import sys
import threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
OUT_ROOT = REPO_ROOT / "instagram-post-stories"
GEN_HTML_DIR = SCRIPT_DIR / "generated"

sys.path.insert(0, str(SCRIPT_DIR))
from posts.batch_a import POSTS_A
from posts.batch_b import POSTS_B
from posts.batch_c import POSTS_C

ALL_POSTS = POSTS_A + POSTS_B + POSTS_C


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def build_html(post: dict) -> str:
    total = len(post["slides"])
    sections = []
    for idx, s in enumerate(post["slides"], start=1):
        sections.append(f"""
<section class="slide {s['theme']}" data-slide="{idx:02d}" data-name="{s['name']}">
  <div class="lane-ribbon"><span></span><span></span><span></span><span></span></div>
  <div class="top-bar">
    <div class="brand-lockup">
      <img src="/public/img/logo.svg" alt="" />
      <span>{s['lockup']}</span>
    </div>
    <div class="section-pill">{s['pill']}</div>
  </div>
  <div class="body">
    {s['html']}
  </div>
  <div class="rail-footer" data-step="{idx}" data-total="{total}"></div>
</section>
""")

    return f"""<!DOCTYPE html>
<html lang="en-MY">
<head>
  <meta charset="UTF-8" />
  <title>{post['title']} — KakiLima</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;600;700;800&family=Overpass:wght@700;800;900&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/tools/instagram/theme.css" />
</head>
<body>
{''.join(sections)}
<script>
  document.querySelectorAll('.rail-footer').forEach((el) => {{
    const step = Number(el.dataset.step);
    const total = Number(el.dataset.total);
    const pct = total > 1 ? ((step - 1) / (total - 1)) * 100 : 100;
    const stops = Array.from({{ length: total }}, (_, idx) =>
      `<span class="rail-stop ${{idx + 1 <= step ? 'passed' : ''}}"></span>`
    ).join('');
    const num = String(step).padStart(2, '0');
    const tot = String(total).padStart(2, '0');
    const cta = step === total ? 'SAVE & SHARE ★' : 'SWIPE →';
    el.innerHTML = `
      <span class="rail-count">${{num}} / ${{tot}}</span>
      <div class="rail-track">
        <div class="rail-stops">${{stops}}</div>
        <div class="rail-fill" style="width: ${{Math.max(pct, 3)}}%">
          <span class="rail-train"></span>
        </div>
      </div>
      <span class="rail-cta">${{cta}}</span>
    `;
  }});
</script>
</body>
</html>
"""


def build_contact_sheet(paths: list[Path], out_path: Path):
    n = len(paths)
    cols = 4 if n >= 7 else min(n, 4)
    rows = math.ceil(n / cols)
    tw, th = 432, 540
    pad = 16
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (17, 20, 24))
    for i, p in enumerate(paths):
        r, c = divmod(i, cols)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(out_path, quality=90)


def write_caption_md(post: dict, post_dir: Path):
    alt_lines = "\n".join(
        f"{i}. **{s['name']}.png**: {s['alt']}"
        for i, s in enumerate(post["slides"], start=1)
    )
    src_lines = "\n".join(f"- {src}" for src in post["sources"])
    md = f"""# {post['title']}

**Format:** {len(post['slides'])} slides · `1080 × 1350 px` (4:5 Instagram portrait)  
**Website page:** https://kakilima-my.vercel.app{post['url_path']}

![Contact sheet](contact-sheet.jpg)

---

## Ready-to-Paste Instagram Caption

```text
{post['caption']}
```

---

## Real Studies & Articles Cited

{src_lines}

---

## Slide-by-Slide Accessibility Alt Text

{alt_lines}
"""
    (post_dir / "CAPTION.md").write_text(md, encoding="utf-8")


def write_catalog_readme():
    rows = [
        "| 00 | **[Full KakiLima Manifesto (Overview)](00-full-manifesto-20-slides/)** | 20 slides | Complete 2026→2036 tour covering every section of the website | [Caption & Alt Text](00-full-manifesto-20-slides/CAPTION.md) |"
    ]
    previews = [
        "### 00 · Full KakiLima Manifesto (20 Slides)\n\n[![Full Manifesto Contact Sheet](00-full-manifesto-20-slides/contact-sheet.jpg)](00-full-manifesto-20-slides/CAPTION.md)"
    ]
    for i, post in enumerate(ALL_POSTS, start=1):
        num = f"{i:02d}"
        slug = post["slug"]
        n_slides = len(post["slides"])
        rows.append(
            f"| {num} | **[{post['title']}]({slug}/)** | {n_slides} slides | {post['summary']} | [Caption & Sources]({slug}/CAPTION.md) |"
        )
        previews.append(
            f"### {num} · {post['title']} ({n_slides} Slides)\n\n[![{post['title']} Contact Sheet]({slug}/contact-sheet.jpg)]({slug}/CAPTION.md)"
        )

    total_slides = 20 + sum(len(p["slides"]) for p in ALL_POSTS)
    readme = f"""# KakiLima — Instagram Post Stories Series

A complete library of **{len(ALL_POSTS) + 1} Instagram carousel posts ({total_slides} slides total)**, all exported at **`1080 × 1350 px` (4:5 portrait)** using KakiLima’s exact design system (`Overpass` + `Atkinson Hyperlegible Next`, Malaysian highway road-sign plates, route shields, torn receipts, split-flap boards, and Blender 3D renders from [`public/img/`](../public/img/)).

Each topic post deep-dives into one core subject from [kakilima-my.vercel.app](https://kakilima-my.vercel.app), citing the **real peer-reviewed studies, government data, and Malaysian news articles** referenced on the website — along with a ready-to-paste `CAPTION.md`, full source list, and slide-by-slide accessibility alt text.

## Posts Index

| # | Post | Length | What It Covers | Kit |
|---|---|---|---|---|
{chr(10).join(rows)}

---

## Visual Previews

{chr(10).join(chr(10) + p for p in previews)}

---

## Regenerating Slides

Edit any post definition in [`tools/instagram/posts/`](../tools/instagram/posts/) (or the 20-slide overview in [`tools/instagram/slides.html`](../tools/instagram/slides.html)) and run:

```bash
python3 tools/instagram/build_series.py   # Rebuild topic posts 01–09
python3 tools/instagram/render.py         # Rebuild 20-slide overview (00)
```
"""
    (OUT_ROOT / "README.md").write_text(readme, encoding="utf-8")


def main():
    GEN_HTML_DIR.mkdir(parents=True, exist_ok=True)
    for post in ALL_POSTS:
        (GEN_HTML_DIR / f"{post['slug']}.html").write_text(build_html(post), encoding="utf-8")

    httpd, port = start_server(REPO_ROOT)
    overflows = []
    broken_all = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)

            for post in ALL_POSTS:
                slug = post["slug"]
                post_dir = OUT_ROOT / slug
                slides_dir = post_dir / "slides"
                slides_dir.mkdir(parents=True, exist_ok=True)

                url = f"http://127.0.0.1:{port}/tools/instagram/generated/{slug}.html"
                page.goto(url, wait_until="networkidle")
                page.evaluate("() => document.fonts.ready")
                page.wait_for_timeout(250)

                broken = page.evaluate("""() => {
                    return Array.from(document.querySelectorAll('img'))
                        .filter(img => !img.complete || img.naturalWidth === 0)
                        .map(img => img.getAttribute('src'));
                }""")
                if broken:
                    broken_all.append((slug, broken))
                    print(f"WARNING [{slug}] broken images: {broken}")

                slides_loc = page.locator("section.slide")
                count = slides_loc.count()
                exported = []
                print(f"\n=== {slug} ({count} slides) ===")
                for i in range(count):
                    el = slides_loc.nth(i)
                    name = el.get_attribute("data-name") or f"slide-{i+1:02d}"
                    metrics = el.evaluate("""(node) => {
                        const body = node.querySelector('.body');
                        return {
                            w: Math.round(node.getBoundingClientRect().width),
                            h: Math.round(node.getBoundingClientRect().height),
                            overflow: Math.round(body.scrollHeight - body.clientHeight),
                        };
                    }""")
                    out_file = slides_dir / f"{name}.png"
                    el.screenshot(path=str(out_file), type="png")
                    exported.append(out_file)
                    flag = ""
                    if metrics["overflow"] > 2:
                        flag = "  <-- OVERFLOW!"
                        overflows.append((slug, name, metrics["overflow"]))
                    print(f"  [{i+1:02d}/{count}] {out_file.name} ({metrics['w']}x{metrics['h']}) overflow={metrics['overflow']}px{flag}")

                build_contact_sheet(exported, post_dir / "contact-sheet.jpg")
                write_caption_md(post, post_dir)

            browser.close()
    finally:
        httpd.shutdown()

    write_catalog_readme()
    print(f"\nDONE! Built {len(ALL_POSTS)} topic posts + catalog README.")
    if overflows:
        print(f"OVERFLOWS DETECTED ({len(overflows)}): {overflows}")
        sys.exit(1)
    if broken_all:
        print(f"BROKEN IMAGES DETECTED: {broken_all}")
        sys.exit(1)


if __name__ == "__main__":
    main()
