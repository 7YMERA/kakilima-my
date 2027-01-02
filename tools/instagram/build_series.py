#!/usr/bin/env python3
"""Build & render all 15 KakiLima topic Instagram carousel posts:
  - 1080x1350 PNG slides (with 0px overflow & 0 broken image checks)
  - 1080x1350 30fps H.264 MP4 video slides (for Instagram upload)
  - 400x500 10fps palette-optimized GIF previews (for GitHub Markdown docs)
  - Contact sheets, CAPTION.md kits, and instagram-post-stories/README.md
"""

import argparse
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
from posts.group_1 import POSTS_1
from posts.group_2 import POSTS_2
from posts.group_3 import POSTS_3
from posts.group_4 import POSTS_4
from posts.group_5 import POSTS_5
from posts.group_6 import POSTS_6
from video_engine import render_slide_video

ALL_POSTS = POSTS_1 + POSTS_2 + POSTS_3 + POSTS_4 + POSTS_5 + POSTS_6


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
        if s.get("full_bleed"):
            sections.append(f"""
<section class="slide {s['theme']} full-bleed" data-slide="{idx:02d}" data-name="{s['name']}">
  {s['html']}
</section>
""")
        else:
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


def _format_source(src) -> str:
    if isinstance(src, (tuple, list)) and len(src) == 2:
        return f"**{src[0]}** — {src[1]}"
    return str(src)


def write_caption_md(post: dict, post_dir: Path):
    alt_lines = []
    video_lines = []
    for i, s in enumerate(post["slides"], start=1):
        suffix = " _(animated MP4 + GIF)_" if s.get("video") else ""
        alt_lines.append(f"{i}. **{s['name']}.png**{suffix}: {s['alt']}")
        if s.get("video"):
            mode = s["video"]["mode"]
            dur = s["video"].get("duration", 9.0)
            video_lines.append(
                f"- Slide {i:02d} (`{s['name']}` · `{mode}`, ~{dur:.1f}s): "
                f"[`videos/{s['name']}.mp4`](videos/{s['name']}.mp4) · "
                f"[`gifs/{s['name']}.gif`](gifs/{s['name']}.gif)"
            )

    src_lines = "\n".join(f"- {_format_source(src)}" for src in post["sources"])
    vid_section = (
        "## Motion Videos (MP4 for Instagram) & Preview GIFs\n\n" + "\n".join(video_lines) + "\n\n---\n\n"
        if video_lines
        else ""
    )
    md = f"""# {post['title']}

**Format:** {len(post['slides'])} slides · `1080 × 1350 px` (4:5 Instagram portrait PNG + 30fps H.264 MP4)  
**Website page:** https://kakilima-my.vercel.app{post['url_path']}  
**Agent Review Doc:** [`docs/instagram/{post['slug']}.md`](../../docs/instagram/{post['slug']}.md)

![Contact sheet](contact-sheet.jpg)

---

{vid_section}## Ready-to-Paste Instagram Caption

```text
{post['caption']}
```

---

## Real Studies & Articles Cited

{src_lines}

---

## Slide-by-Slide Accessibility Alt Text

{chr(10).join(alt_lines)}
"""
    (post_dir / "CAPTION.md").write_text(md, encoding="utf-8")
    if post.get("linkedin"):
        (post_dir / "LINKEDIN.md").write_text(
            f"# LinkedIn: {post['title']}\n\nUpload [`linkedin.pdf`](linkedin.pdf) as a document, or use the film. Paste this:\n\n```text\n{post['linkedin']}\n```\n", encoding="utf-8"
        )
        pages = [Image.open(post_dir / "slides" / f"{s['name']}.png").convert("RGB") for s in post["slides"]]
        pages[0].save(post_dir / "linkedin.pdf", save_all=True, append_images=pages[1:], quality=88, resolution=144)


def write_catalog_readme():
    rows = [
        "| 00 | **[Full KakiLima Manifesto (Overview)](00-full-manifesto-20-slides/)** | 22 slides (1 MP4/GIF) | Complete 2026→2036 tour covering every section of the site + Boxed References + Full Promo Card | [Caption](00-full-manifesto-20-slides/CAPTION.md) · [Review Doc](../docs/instagram/00-full-manifesto-20-slides.md) |"
    ]
    previews = [
        "### 00 · Full KakiLima Manifesto (22 Slides + Hero Cover Video)\n\n[![Full Manifesto Contact Sheet](00-full-manifesto-20-slides/contact-sheet.jpg)](00-full-manifesto-20-slides/CAPTION.md)"
    ]
    total_videos = 1
    for i, post in enumerate(ALL_POSTS, start=1):
        num = f"{i:02d}"
        slug = post["slug"]
        n_slides = len(post["slides"])
        n_vids = sum(1 for s in post["slides"] if s.get("video"))
        total_videos += n_vids
        vid_tag = f" ({n_vids} MP4/GIF)" if n_vids else ""
        rows.append(
            f"| {num} | **[{post['title']}]({slug}/)** | {n_slides} slides{vid_tag} | {post['summary']} | "
            f"[Caption]({slug}/CAPTION.md) · [Review Doc](../docs/instagram/{slug}.md) |"
        )
        previews.append(
            f"### {num} · {post['title']} ({n_slides} Slides{vid_tag})\n\n[![{post['title']} Contact Sheet]({slug}/contact-sheet.jpg)]({slug}/CAPTION.md)"
        )

    total_slides = 22 + sum(len(p["slides"]) for p in ALL_POSTS)
    readme = f"""# KakiLima — Instagram Post Stories Series (Motion Video Bundle + Carousels)

A complete library of **{len(ALL_POSTS) + 1} Instagram carousel posts ({total_slides} slides total, including {total_videos} animated `1080 × 1350` MP4 videos + GitHub-ready preview GIFs)** built in KakiLima’s exact design system (`Overpass` + `Atkinson Hyperlegible Next`, Malaysian highway road-sign plates, route shields, torn receipts, split-flap boards, authentic Apple emojis, and Blender 3D assets from [`public/img/`](../public/img/) and [`public/video/`](../public/video/)).

- **Standalone Full Promotional End-Card (`1080 × 1350` 4:5):** [`kakilima-promo-card.png`](kakilima-promo-card.png)
- **Agent & human review docs (with embedded animated GIFs):** [`docs/INSTAGRAM-POSTS.md`](../docs/INSTAGRAM-POSTS.md)
- **Owner’s verbatim prompts (word-for-word):** [`docs/instagram/OWNER-PROMPTS-VERBATIM.md`](../docs/instagram/OWNER-PROMPTS-VERBATIM.md)
- **Production guidelines & rules:** [`docs/instagram/GUIDELINES.md`](../docs/instagram/GUIDELINES.md)

Every post finishes with the mandatory 3-slide closing sequence:
1. **`N-2 / N` — References & Sources** (individually boxed sources with yellow title on top and details directly underneath)
2. **`N-1 / N` — Visit `[Page Name]` · `kakilima-my.vercel.app/[path]` for more** (site-styled road sign + split-flap board)
3. **`N / N` — Full-Bleed KakiLima Promotional End-Card** (`promo-kakilima.png`, pure centered logo, wordmark, URL badge, tagline & disclaimer in 4:5 Instagram ratio)

## Posts Index

| # | Post | Format | What It Covers | Kit & Docs |
|---|---|---|---|---|
{chr(10).join(rows)}

---

## Visual Previews

{chr(10).join(chr(10) + p for p in previews)}

---

## Regenerating Slides, Videos, GIFs & Docs

Edit any post in [`tools/instagram/posts/`](../tools/instagram/posts/) (`group_1.py`–`group_6.py`) or Post 00 in [`tools/instagram/slides.html`](../tools/instagram/slides.html), then run:

```bash
python3 tools/instagram/render.py        # Rebuild Post 00 (20-slide overview + hero video/GIF)
python3 tools/instagram/build_series.py  # Rebuild Posts 01–15 (PNGs + MP4s + GIFs)
python3 tools/instagram/build_docs.py    # Sync docs/INSTAGRAM-POSTS.md & docs/instagram/*.md
```
"""
    (OUT_ROOT / "README.md").write_text(readme, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Render KakiLima Instagram carousel PNGs, MP4s, and GIFs.")
    parser.add_argument("--only", nargs="*", help="Only render posts whose slug starts with one of these prefixes (e.g. 01 07).")
    parser.add_argument("--skip-video", action="store_true", help="Only render static PNGs/contact sheets/captions (skip MP4/GIF).")
    args = parser.parse_args()

    selected = ALL_POSTS
    if args.only:
        selected = [p for p in ALL_POSTS if any(p["slug"].startswith(pre) for pre in args.only)]
        if not selected:
            print(f"No posts matched --only {args.only}")
            sys.exit(1)

    GEN_HTML_DIR.mkdir(parents=True, exist_ok=True)
    for post in selected:
        (GEN_HTML_DIR / f"{post['slug']}.html").write_text(build_html(post), encoding="utf-8")

    httpd, port = start_server(REPO_ROOT)
    overflows = []
    broken_all = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)

            for post in selected:
                slug = post["slug"]
                post_dir = OUT_ROOT / slug
                slides_dir = post_dir / "slides"
                videos_dir = post_dir / "videos"
                gifs_dir = post_dir / "gifs"
                slides_dir.mkdir(parents=True, exist_ok=True)

                # Clean stale slides in this directory so renames don't leave ghosts
                valid_names = {f"{s['name']}.png" for s in post["slides"]}
                for old in slides_dir.glob("*.png"):
                    if old.name not in valid_names:
                        old.unlink()

                url = f"http://127.0.0.1:{port}/tools/instagram/generated/{slug}.html"
                page.goto(url, wait_until="networkidle")
                page.evaluate("() => document.fonts.ready")
                page.wait_for_timeout(250)

                # Animated slides: the PNG shows how they end.
                page.evaluate("() => document.getAnimations().forEach((a) => a.finish())")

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
                    sdef = post["slides"][i]
                    name = el.get_attribute("data-name") or f"slide-{i+1:02d}"
                    metrics = el.evaluate("""(node) => {
                        const body = node.querySelector('.body') || node;
                        return {
                            w: Math.round(node.getBoundingClientRect().width),
                            h: Math.round(node.getBoundingClientRect().height),
                            overflow: Math.round(body.scrollHeight - body.clientHeight),
                        };
                    }""")
                    out_file = slides_dir / f"{name}.png"
                    el.screenshot(path=str(out_file), type="png")
                    if name == "promo-kakilima":
                        (OUT_ROOT / "kakilima-promo-card.png").write_bytes(out_file.read_bytes())
                    exported.append(out_file)
                    flag = ""
                    if metrics["overflow"] > 2:
                        flag = "  <-- OVERFLOW!"
                        overflows.append((slug, name, metrics["overflow"]))
                    print(f"  [{i+1:02d}/{count}] {out_file.name} ({metrics['w']}x{metrics['h']}) overflow={metrics['overflow']}px{flag}")

                    if sdef.get("video") and not args.skip_video:
                        out_mp4 = videos_dir / f"{name}.mp4"
                        out_gif = gifs_dir / f"{name}.gif"
                        vspec = sdef["video"]
                        print(f"         -> Rendering {vspec['mode']} video ({vspec.get('duration', 9.0)}s)...")
                        render_slide_video(REPO_ROOT, el, out_file, vspec, out_mp4, out_gif)
                        mp4_mb = out_mp4.stat().st_size / (1024 * 1024)
                        gif_mb = out_gif.stat().st_size / (1024 * 1024)
                        print(f"            OK: {out_mp4.name} ({mp4_mb:.2f} MB) + {out_gif.name} ({gif_mb:.2f} MB)")

                build_contact_sheet(exported, post_dir / "contact-sheet.jpg")
                write_caption_md(post, post_dir)

            browser.close()
    finally:
        httpd.shutdown()

    if not args.only:
        write_catalog_readme()
    print(f"\nDONE! Built {len(selected)} topic posts.")
    if overflows:
        print(f"OVERFLOWS DETECTED ({len(overflows)}): {overflows}")
        sys.exit(1)
    if broken_all:
        print(f"BROKEN IMAGES DETECTED: {broken_all}")
        sys.exit(1)


if __name__ == "__main__":
    main()
