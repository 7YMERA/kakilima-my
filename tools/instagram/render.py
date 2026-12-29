#!/usr/bin/env python3
"""Render all 20 KakiLima Instagram carousel slides (1080x1350 PNG) using Playwright."""

import functools
import http.server
import os
import socketserver
import threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "instagram-post-stories" / "00-full-manifesto-20-slides" / "slides"
CONTACT_SHEET = REPO_ROOT / "instagram-post-stories" / "00-full-manifesto-20-slides" / "contact-sheet.jpg"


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
    cols, rows = 5, 4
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
    httpd, port = start_server(REPO_ROOT)
    url = f"http://127.0.0.1:{port}/tools/instagram/slides.html"
    exported: list[Path] = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)
            page.goto(url, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(400)

            # Verify all images loaded
            broken = page.evaluate("""() => {
                return Array.from(document.querySelectorAll('img'))
                    .filter(img => !img.complete || img.naturalWidth === 0)
                    .map(img => img.getAttribute('src'));
            }""")
            if broken:
                print(f"WARNING: broken images: {broken}")

            # Verify fonts loaded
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
                # Check for body overflow
                metrics = el.evaluate("""(node) => {
                    const body = node.querySelector('.body');
                    const rect = node.getBoundingClientRect();
                    const footer = node.querySelector('.rail-footer').getBoundingClientRect();
                    const bodyRect = body.getBoundingClientRect();
                    return {
                        slideW: Math.round(rect.width),
                        slideH: Math.round(rect.height),
                        bodyScrollH: Math.round(body.scrollHeight),
                        bodyClientH: Math.round(body.clientHeight),
                        overflow: Math.round(body.scrollHeight - body.clientHeight),
                        footerGap: Math.round(footer.top - bodyRect.bottom)
                    };
                }""")
                out_file = OUT_DIR / f"{name}.png"
                el.screenshot(path=str(out_file), type="png")
                exported.append(out_file)
                flag = "  <-- OVERFLOW!" if metrics["overflow"] > 2 else ""
                print(f"  [{i+1:02d}/{count}] {out_file.name} ({metrics['slideW']}x{metrics['slideH']}) overflow={metrics['overflow']}px{flag}")

            browser.close()
    finally:
        httpd.shutdown()

    build_contact_sheet(exported, CONTACT_SHEET)
    print(f"Saved contact sheet: {CONTACT_SHEET}")


if __name__ == "__main__":
    main()
