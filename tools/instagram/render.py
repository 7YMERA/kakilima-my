#!/usr/bin/env python3
"""Render all 20 KakiLima overview carousel slides (1080x1350 PNG) + hero cover MP4 & preview GIF."""

import functools
import http.server
import socketserver
import sys
import threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
POST_DIR = REPO_ROOT / "instagram-post-stories" / "00-full-manifesto-20-slides"
OUT_DIR = POST_DIR / "slides"
VIDEOS_DIR = POST_DIR / "videos"
GIFS_DIR = POST_DIR / "gifs"
CONTACT_SHEET = POST_DIR / "contact-sheet.jpg"

sys.path.insert(0, str(SCRIPT_DIR))
from video_engine import render_slide_video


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


def build_contact_sheet(paths: list[Path], out_path: Path):
    import math
    cols = 5
    rows = math.ceil(len(paths) / cols)
    tw, th = 432, 540  # 40% scale of 1080x1350
    pad = 16
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (17, 20, 24))
    for i, p in enumerate(paths):
        r, c = divmod(i, cols)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(out_path, quality=92)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.png"):
        old.unlink()
    httpd, port = start_server(REPO_ROOT)
    url = f"http://127.0.0.1:{port}/tools/instagram/slides.html"
    exported: list[Path] = []
    overflows = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)
            page.goto(url, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(400)

            broken = page.evaluate("""() => {
                return Array.from(document.querySelectorAll('img'))
                    .filter(img => !img.complete || img.naturalWidth === 0)
                    .map(img => img.getAttribute('src'));
            }""")
            if broken:
                print(f"WARNING: broken images: {broken}")
                sys.exit(1)

            fonts = page.evaluate("""() => {
                return Array.from(document.fonts)
                    .filter(f => f.status === 'loaded')
                    .map(f => `${f.family} (${f.weight})`);
            }""")
            print(f"Loaded fonts ({len(fonts)}): {', '.join(sorted(set(fonts)))}")

            slides = page.locator("section.slide")
            count = slides.count()
            print(f"Rendering {count} slides...")

            for i in range(count):
                el = slides.nth(i)
                name = el.get_attribute("data-name") or f"slide-{i+1:02d}"
                metrics = el.evaluate("""(node) => {
                    const body = node.querySelector('.body') || node;
                    const rect = node.getBoundingClientRect();
                    return {
                        slideW: Math.round(rect.width),
                        slideH: Math.round(rect.height),
                        overflow: Math.round(body.scrollHeight - body.clientHeight),
                    };
                }""")
                out_file = OUT_DIR / f"{name}.png"
                el.screenshot(path=str(out_file), type="png")
                exported.append(out_file)
                flag = ""
                if metrics["overflow"] > 2:
                    flag = "  <-- OVERFLOW!"
                    overflows.append((name, metrics["overflow"]))
                print(f"  [{i+1:02d}/{count}] {out_file.name} ({metrics['slideW']}x{metrics['slideH']}) overflow={metrics['overflow']}px{flag}")

                if name == "01-cover":
                    print("         -> Rendering hero cover MP4 + GIF from docs/clips/ride.mp4...")
                    out_mp4 = VIDEOS_DIR / "01-cover.mp4"
                    out_gif = GIFS_DIR / "01-cover.gif"
                    render_slide_video(
                        REPO_ROOT,
                        el,
                        out_file,
                        {"mode": "clip", "src": "docs/clips/ride.mp4", "speed": 1.4, "duration": 11.5, "slot": ".vslot"},
                        out_mp4,
                        out_gif,
                    )
                    print(
                        f"            OK: {out_mp4.name} ({out_mp4.stat().st_size / 1048576:.2f} MB) + "
                        f"{out_gif.name} ({out_gif.stat().st_size / 1048576:.2f} MB)"
                    )

            browser.close()
    finally:
        httpd.shutdown()

    build_contact_sheet(exported, CONTACT_SHEET)
    print(f"Saved contact sheet: {CONTACT_SHEET}")
    if overflows:
        print(f"OVERFLOWS DETECTED: {overflows}")
        sys.exit(1)


if __name__ == "__main__":
    main()
