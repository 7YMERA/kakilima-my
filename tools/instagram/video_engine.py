"""Playwright + Pillow + ffmpeg motion video & doc-GIF compositing engine for KakiLima Instagram posts.

Takes a rendered 1080x1350 slide PNG, punches crisp anti-aliased rounded-rect alpha holes at the
Playwright-measured `.vslot` / `.vslot-a` / `.vslot-b` rectangles, composites floating pills/captions
back on top, and uses ffmpeg to render:
  - 1080x1350 30 fps H.264 (yuv420p, +faststart) MP4s for Instagram upload
  - 400x500 10 fps 2-pass palettegen/paletteuse GIFs for GitHub Markdown docs
"""

from __future__ import annotations

import math
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SLIDE_W = 1080
SLIDE_H = 1350
FPS = 30


def _run_ffmpeg(args: list[str]) -> None:
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg failed ({res.returncode}):\nCMD: {' '.join(cmd)}\nSTDERR:\n{res.stderr}")


def _even(val: int) -> int:
    return max(2, val - (val % 2))


def measure_slots(slide_el, selectors: list[str]) -> list[dict]:
    """Measure exact inner content rects and floating badge rects inside each slot relative to slide."""
    return slide_el.evaluate(
        """(slide, selectors) => {
            const sr = slide.getBoundingClientRect();
            return selectors.map((sel) => {
                const slot = slide.querySelector(sel);
                if (!slot) return null;
                const r = slot.getBoundingClientRect();
                const cs = getComputedStyle(slot);
                const bl = parseFloat(cs.borderLeftWidth) || 0;
                const bt = parseFloat(cs.borderTopWidth) || 0;
                const br = parseFloat(cs.borderRightWidth) || 0;
                const bb = parseFloat(cs.borderBottomWidth) || 0;
                const rad = parseFloat(cs.borderTopLeftRadius) || 0;
                const x = Math.round(r.left - sr.left + bl);
                const y = Math.round(r.top - sr.top + bt);
                const w = Math.round(r.width - bl - br);
                const h = Math.round(r.height - bt - bb);
                const innerRad = Math.max(0, Math.round(rad - Math.max(bl, bt)));
                const badges = [];
                slot.querySelectorAll('.year-pill, .img-caption-bar').forEach((b, idx) => {
                    const br2 = b.getBoundingClientRect();
                    badges.push({
                        idx,
                        x: Math.round(br2.left - sr.left),
                        y: Math.round(br2.top - sr.top),
                        w: Math.round(br2.width),
                        h: Math.round(br2.height),
                    });
                });
                return { selector: sel, x, y, w, h, radius: innerRad, badges };
            });
        }""",
        selectors,
    )


def build_overlay_png(
    slide_el,
    slide_png: Path,
    slot_rects: list[dict],
    out_overlay: Path,
    tmp_dir: Path,
) -> None:
    """Punch anti-aliased rounded transparent holes in slide_png and re-composite floating badges."""
    base = Image.open(slide_png).convert("RGBA")
    scale = 4
    mask = Image.new("L", (SLIDE_W * scale, SLIDE_H * scale), 255)
    draw = ImageDraw.Draw(mask)
    for rect in slot_rects:
        x0 = rect["x"] * scale
        y0 = rect["y"] * scale
        x1 = (rect["x"] + rect["w"]) * scale
        y1 = (rect["y"] + rect["h"]) * scale
        rad = rect["radius"] * scale
        draw.rounded_rectangle([x0, y0, x1, y1], radius=rad, fill=0)
    mask = mask.resize((SLIDE_W, SLIDE_H), Image.Resampling.LANCZOS)

    # Combine existing alpha with hole mask
    r, g, b, a = base.split()
    new_a = Image.composite(a, Image.new("L", (SLIDE_W, SLIDE_H), 0), mask)
    overlay = Image.merge("RGBA", (r, g, b, new_a))

    # Re-composite floating pills and caption bars cleanly on top of the transparent hole
    for rect in slot_rects:
        if not rect["badges"]:
            continue
        slot_loc = slide_el.locator(rect["selector"]).first
        badge_locs = slot_loc.locator(".year-pill, .img-caption-bar")
        count = badge_locs.count()
        for bi in range(count):
            binfo = rect["badges"][bi]
            bpath = tmp_dir / f"badge_{abs(hash(rect['selector']))}_{bi}.png"
            badge_locs.nth(bi).screenshot(path=str(bpath), type="png", omit_background=True)
            bimg = Image.open(bpath).convert("RGBA")
            # Clamp paste coords safely within canvas
            bx = max(0, min(SLIDE_W - bimg.width, binfo["x"]))
            by = max(0, min(SLIDE_H - bimg.height, binfo["y"]))
            overlay.alpha_composite(bimg, (bx, by))

    overlay.save(out_overlay, "PNG")


def _pan_filter(in_label: str, out_label: str, w: int, h: int, dur: float, pan: str) -> str:
    """2x supersampled cosine-eased pan crop for smooth, jitter-free motion."""
    w2, h2 = _even(w * 2), _even(h * 2)
    sw = _even(int(w2 * 1.16))
    sh = _even(int(h2 * 1.16))
    ease = f"0.5*(1-cos(PI*t/{dur:.3f}))"
    if pan in ("rl", "zoom_rl"):
        x_expr = f"(iw-ow)*(1-{ease})"
    else:
        x_expr = f"(iw-ow)*({ease})"
    y_expr = f"(ih-oh)*(0.38+0.24*({ease}))"
    return (
        f"[{in_label}]scale={sw}:{sh}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop=w={w2}:h={h2}:x='{x_expr}':y='{y_expr}',"
        f"scale={w}:{h}:flags=bilinear,setsar=1,format=rgba[{out_label}]"
    )


def _encode_gif(mp4_path: Path, gif_path: Path, tmp_dir: Path) -> None:
    """Generate a compact, crisp 400x500 10fps palette-optimized GIF for GitHub Markdown docs."""
    gif_path.parent.mkdir(parents=True, exist_ok=True)
    pal = tmp_dir / "palette.png"
    vf_base = "fps=10,scale=400:500:flags=lanczos"
    _run_ffmpeg([
        "-i", str(mp4_path),
        "-vf", f"{vf_base},palettegen=max_colors=128:stats_mode=diff",
        str(pal),
    ])
    _run_ffmpeg([
        "-i", str(mp4_path),
        "-i", str(pal),
        "-lavfi", f"{vf_base}[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle",
        str(gif_path),
    ])


def _render_mrt_vs_cars_clip(w: int, h: int, dur: float, out_clip: Path) -> None:
    """Synthesize a smooth 30fps animation of 1 4-car MRT gliding swiftly above 800 creeping cars."""
    w, h = _even(w), _even(h)
    total_frames = int(round(dur * FPS))

    # Load crisp display font if available, fallback to default
    font_lg = font_sm = None
    for cand in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]:
        if Path(cand).exists():
            font_lg = ImageFont.truetype(cand, 23)
            font_sm = ImageFont.truetype(cand, 17)
            break
    if font_lg is None:
        font_lg = ImageFont.load_default()
        font_sm = ImageFont.load_default()

    # Pre-render static background card
    bg = Image.new("RGB", (w, h), (20, 25, 31))
    d0 = ImageDraw.Draw(bg)
    pad = 24
    # Header 1
    d0.text((pad, 20), "1,200 PEOPLE · ONE MRT TRAIN", fill=(255, 192, 46), font=font_lg)
    d0.text((w - pad - 210, 24), "Full 4-car Kajang Line", fill=(207, 216, 227), font=font_sm)
    # Track rail
    track_y = 66
    track_h = 68
    d0.rounded_rectangle([pad, track_y, w - pad, track_y + track_h], radius=12, fill=(32, 39, 48))
    d0.line([(pad + 8, track_y + track_h - 10), (w - pad - 8, track_y + track_h - 10)], fill=(90, 104, 120), width=4)
    # Track sleepers
    for sx in range(pad + 16, w - pad - 16, 26):
        d0.rectangle([sx, track_y + track_h - 13, sx + 10, track_y + track_h - 7], fill=(120, 134, 150))

    # Divider
    div_y = track_y + track_h + 20
    d0.line([(pad, div_y), (w - pad, div_y)], fill=(54, 64, 76), width=2)

    # Header 2
    hdr2_y = div_y + 18
    d0.text((pad, hdr2_y), "SAME 1,200 PEOPLE IN CARS", fill=(255, 255, 255), font=font_lg)
    d0.text((w - pad - 248, hdr2_y + 4), "5+ KM BUMPER-TO-BUMPER", fill=(255, 192, 46), font=font_sm)

    # Car grid box
    grid_y = hdr2_y + 42
    grid_h = h - grid_y - 22
    grid_x = pad
    grid_w = w - 2 * pad
    d0.rounded_rectangle([grid_x, grid_y, grid_x + grid_w, grid_y + grid_h], radius=12, fill=(30, 36, 44))

    # Pre-render a 4-car MRT sprite (width ~760px, height 44px)
    car_w = 166
    car_gap = 6
    train_w = 4 * car_w + 3 * car_gap
    train_h = 44
    train_img = Image.new("RGBA", (train_w, train_h), (0, 0, 0, 0))
    td = ImageDraw.Draw(train_img)
    for ci in range(4):
        cx = ci * (car_w + car_gap)
        rad = 10 if ci in (0, 3) else 4
        td.rounded_rectangle([cx, 2, cx + car_w, 40], radius=rad, fill=(244, 245, 245, 255))
        td.rectangle([cx + 2, 27, cx + car_w - 2, 34], fill=(255, 192, 46, 255))
        td.rectangle([cx + 2, 34, cx + car_w - 2, 37], fill=(11, 85, 196, 255))
        for wx in (14, 52, 90, 128):
            td.rounded_rectangle([cx + wx, 9, cx + wx + 24, 22], radius=2, fill=(20, 25, 31, 255))
    # Headlight on front car
    td.rectangle([train_w - 5, 15, train_w, 24], fill=(255, 232, 130, 255))

    # Pre-render a seamless tiled car-jam strip (2x wide) for creeping motion
    cell_w, cell_h = 24, 19
    cols = (grid_w // cell_w) + 3
    rows = max(4, (grid_h - 14) // cell_h)
    strip_w = cols * cell_w
    strip_h = rows * cell_h
    cars_strip = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cars_strip)
    for r in range(rows):
        for c in range(cols):
            cx = c * cell_w + 3
            cy = r * cell_h + 4
            # Slight color variation between yellow and warm amber
            body = (255, 192, 46, 255) if (r + c) % 3 != 0 else (245, 175, 24, 255)
            cd.rounded_rectangle([cx, cy, cx + 18, cy + 10], radius=3, fill=body)
            cd.rounded_rectangle([cx + 5, cy + 1, cx + 12, cy + 9], radius=1, fill=(20, 25, 31, 255))
            # Red brake lights on left side (tail)
            cd.rectangle([cx, cy + 1, cx + 2, cy + 3], fill=(217, 35, 50, 255))
            cd.rectangle([cx, cy + 7, cx + 2, cy + 9], fill=(217, 35, 50, 255))

    proc = subprocess.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{w}x{h}", "-r", str(FPS),
            "-i", "pipe:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
            str(out_clip),
        ],
        stdin=subprocess.PIPE,
    )
    assert proc.stdin is not None

    inner_x0 = pad + 8
    inner_w = w - 2 * (pad + 8)
    train_y = track_y + 10

    for f in range(total_frames):
        t = f / FPS
        frame = bg.copy()

        # Train glides briskly across 2 full passes in `dur` seconds
        pass_frac = (t / (dur / 2.0)) % 1.0
        tx = int(-train_w + pass_frac * (inner_w + train_w + 80))
        # Crop train cleanly inside track viewport
        track_crop = Image.new("RGBA", (inner_w, train_h), (0, 0, 0, 0))
        track_crop.alpha_composite(train_img, (tx, 0))
        frame.paste(track_crop, (inner_x0, train_y), track_crop)

        # Creeping car jam moves agonizingly slowly (~10 px/s with stop-and-go pulse)
        creep_px = int((t * 10.0 + 2.5 * math.sin(t * 2.1)) % cell_w)
        crop_box = (cell_w - creep_px, 0, cell_w - creep_px + grid_w - 16, min(strip_h, grid_h - 14))
        jam_slice = cars_strip.crop(crop_box)
        frame.paste(jam_slice, (grid_x + 8, grid_y + 7), jam_slice)

        # Subtle pulsing brake-light glow badge bottom-right of jam
        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"mrt_vs_cars ffmpeg exited with {ret}")


def _cards_on_top(slide_el, r: dict, overlay_png: Path, tmp_dir: Path) -> None:
    """Put the cards of a .scene back over the hole, so the footage runs behind words that stay still."""
    css = "html,body,.slide{background:transparent!important}.footage{visibility:hidden!important}"
    tag = slide_el.evaluate_handle("(el, css) => { const t = document.createElement('style'); t.textContent = css; document.head.append(t); return t; }", css)
    shot = tmp_dir / "cards.png"
    slide_el.screenshot(path=str(shot), type="png", omit_background=True)
    tag.evaluate("(t) => t.remove()")
    box = (r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"])
    overlay = Image.open(overlay_png).convert("RGBA")
    overlay.alpha_composite(Image.open(shot).convert("RGBA").crop(box), box[:2])
    overlay.save(overlay_png, "PNG")


def _render_live(slide_el, dur: float, tmp_dir: Path, out_mp4: Path) -> None:
    """Film the slide's own CSS animations one frame at a time. Frames after the last movement are repeated, not shot."""
    seek = """(el, ms) => { const all = el.getAnimations({ subtree: true });
        all.forEach((a) => { a.pause(); a.currentTime = ms; });
        return Math.max(0, ...all.map((a) => a.effect.getComputedTiming().endTime)); }"""
    end = slide_el.evaluate(seek, 0) / 1000
    shots = min(int(dur * FPS), int(end * FPS) + 2)
    for i in range(shots):
        slide_el.evaluate(seek, i * 1000 / FPS)
        slide_el.screenshot(path=str(tmp_dir / f"f{i:04d}.jpg"), type="jpeg", quality=95)
    slide_el.evaluate(seek, 60_000)
    _run_ffmpeg([
        "-framerate", str(FPS), "-i", str(tmp_dir / "f%04d.jpg"),
        "-vf", f"tpad=stop_mode=clone:stop_duration={dur},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-movflags", "+faststart", "-an", str(out_mp4),
    ])


def render_slide_video(
    repo_root: Path,
    slide_el,
    slide_png: Path,
    video_spec: dict,
    out_mp4: Path,
    out_gif: Path,
) -> None:
    """Composite a slide's motion video (MP4 + preview GIF) using its video_spec."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_gif.parent.mkdir(parents=True, exist_ok=True)
    mode = video_spec["mode"]
    dur = float(video_spec.get("duration", 9.0))

    with tempfile.TemporaryDirectory(prefix="kakilima_vid_") as tmp:
        tmp_dir = Path(tmp)
        if mode == "live":
            _render_live(slide_el, dur, tmp_dir, out_mp4)
            _encode_gif(out_mp4, out_gif, tmp_dir)
            return

        overlay_png = tmp_dir / "overlay.png"

        if mode == "dual_pan":
            slots_cfg = video_spec["slots"]
            selectors = [s["selector"] for s in slots_cfg]
        else:
            selectors = [video_spec.get("slot", ".vslot")]

        rects = measure_slots(slide_el, selectors)
        if any(r is None for r in rects):
            raise RuntimeError(f"Missing video slot selector(s) {selectors} on {slide_png.name}")

        build_overlay_png(slide_el, slide_png, rects, overlay_png, tmp_dir)
        if mode == "clip" and video_spec.get("behind"):
            _cards_on_top(slide_el, rects[0], overlay_png, tmp_dir)

        if mode == "clip":
            src = repo_root / video_spec["src"]
            speed = float(video_spec.get("speed", 1.0))
            r = rects[0]
            w, h = _even(r["w"]), _even(r["h"])
            fc = (
                f"color=c=0x14191f:s={SLIDE_W}x{SLIDE_H}:r={FPS}:d={dur:.3f}[bg];"
                f"[0:v]setpts=PTS/{speed:.4f},fps={FPS},"
                f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
                f"crop={w}:{h},setsar=1[v0];"
                f"[bg][v0]overlay=x={r['x']}:y={r['y']}:shortest=1[comp];"
                f"[comp][1:v]overlay=0:0:shortest=1,format=yuv420p[out]"
            )
            _run_ffmpeg([
                "-stream_loop", "-1", "-i", str(src),
                "-loop", "1", "-r", str(FPS), "-i", str(overlay_png),
                "-filter_complex", fc,
                "-map", "[out]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-movflags", "+faststart", "-an",
                str(out_mp4),
            ])

        elif mode == "pan":
            src = repo_root / video_spec["src"]
            pan = video_spec.get("pan", "zoom_lr")
            r = rects[0]
            w, h = _even(r["w"]), _even(r["h"])
            fc = (
                f"color=c=0x14191f:s={SLIDE_W}x{SLIDE_H}:r={FPS}:d={dur:.3f}[bg];"
                f"{_pan_filter('0:v', 'v0', w, h, dur, pan)};"
                f"[bg][v0]overlay=x={r['x']}:y={r['y']}:shortest=1[comp];"
                f"[comp][1:v]overlay=0:0:shortest=1,format=yuv420p[out]"
            )
            _run_ffmpeg([
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(src),
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(overlay_png),
                "-filter_complex", fc,
                "-map", "[out]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-movflags", "+faststart", "-an",
                str(out_mp4),
            ])

        elif mode == "dual_pan":
            ra, rb = rects[0], rects[1]
            wa, ha = _even(ra["w"]), _even(ra["h"])
            wb, hb = _even(rb["w"]), _even(rb["h"])
            src_a = repo_root / slots_cfg[0]["src"]
            src_b = repo_root / slots_cfg[1]["src"]
            pan_a = slots_cfg[0].get("pan", "lr")
            pan_b = slots_cfg[1].get("pan", "rl")
            fc = (
                f"color=c=0x14191f:s={SLIDE_W}x{SLIDE_H}:r={FPS}:d={dur:.3f}[bg];"
                f"{_pan_filter('0:v', 'va', wa, ha, dur, pan_a)};"
                f"{_pan_filter('1:v', 'vb', wb, hb, dur, pan_b)};"
                f"[bg][va]overlay=x={ra['x']}:y={ra['y']}:shortest=1[c1];"
                f"[c1][vb]overlay=x={rb['x']}:y={rb['y']}:shortest=1[c2];"
                f"[c2][2:v]overlay=0:0:shortest=1,format=yuv420p[out]"
            )
            _run_ffmpeg([
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(src_a),
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(src_b),
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(overlay_png),
                "-filter_complex", fc,
                "-map", "[out]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-movflags", "+faststart", "-an",
                str(out_mp4),
            ])

        elif mode == "drone_showcase":
            images = [repo_root / p for p in video_spec["images"]]
            r = rects[0]
            w, h = _even(r["w"]), _even(r["h"])
            n = len(images)
            xfade_d = 0.55
            # Total duration = n*seg_d - (n-1)*xfade_d  =>  seg_d = (dur + (n-1)*xfade_d) / n
            seg_d = (dur + (n - 1) * xfade_d) / n

            inputs: list[str] = []
            filters: list[str] = [f"color=c=0x14191f:s={SLIDE_W}x{SLIDE_H}:r={FPS}:d={dur:.3f}[bg]"]
            for i, img in enumerate(images):
                inputs.extend(["-loop", "1", "-framerate", str(FPS), "-t", f"{seg_d:.3f}", "-i", str(img)])
                pan_dir = "lr" if i % 2 == 0 else "rl"
                filters.append(
                    _pan_filter(f"{i}:v", f"s{i}", w, h, seg_d, pan_dir).replace(",format=rgba", ",format=yuv420p")
                )

            # Chain xfade transitions cleanly
            prev = "s0"
            for i in range(1, n):
                offset = i * (seg_d - xfade_d)
                nxt = f"x{i}" if i < n - 1 else "vchain"
                filters.append(f"[{prev}][s{i}]xfade=transition=fade:duration={xfade_d:.3f}:offset={offset:.3f}[{nxt}]")
                prev = nxt

            inputs.extend(["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(overlay_png)])
            ov_idx = n
            filters.append(f"[bg][{prev}]overlay=x={r['x']}:y={r['y']}:shortest=1[comp]")
            filters.append(f"[comp][{ov_idx}:v]overlay=0:0:shortest=1,format=yuv420p[out]")

            _run_ffmpeg([
                *inputs,
                "-filter_complex", ";".join(filters),
                "-map", "[out]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-movflags", "+faststart", "-an",
                str(out_mp4),
            ])

        elif mode == "mrt_vs_cars":
            r = rects[0]
            w, h = _even(r["w"]), _even(r["h"])
            inner_clip = tmp_dir / "mrt_vs_cars.mp4"
            _render_mrt_vs_cars_clip(w, h, dur, inner_clip)
            fc = (
                f"color=c=0x14191f:s={SLIDE_W}x{SLIDE_H}:r={FPS}:d={dur:.3f}[bg];"
                f"[bg][0:v]overlay=x={r['x']}:y={r['y']}:shortest=1[comp];"
                f"[comp][1:v]overlay=0:0:shortest=1,format=yuv420p[out]"
            )
            _run_ffmpeg([
                "-i", str(inner_clip),
                "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(overlay_png),
                "-filter_complex", fc,
                "-map", "[out]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "22",
                "-movflags", "+faststart", "-an",
                str(out_mp4),
            ])
        else:
            raise ValueError(f"Unknown video mode: {mode}")

        _encode_gif(out_mp4, out_gif, tmp_dir)
