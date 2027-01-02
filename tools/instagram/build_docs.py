#!/usr/bin/env python3
"""Generate agent- & human-readable Markdown review docs for all 15 KakiLima Instagram posts.

Outputs:
  - docs/INSTAGRAM-POSTS.md               (master index, guidelines links & agent review checklist)
  - docs/instagram/<slug>.md              (per-topic review doc with embedded preview GIFs,
                                           downloadable MP4 links, full slide transcripts,
                                           3D assets used, alt text, caption, & cited sources)

Run anytime after editing tools/instagram/slides.html or tools/instagram/posts/group_*.py:
  python3 tools/instagram/build_docs.py
"""

from html.parser import HTMLParser
import html
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
DOCS_DIR = REPO_ROOT / "docs" / "instagram"
INDEX_MD = REPO_ROOT / "docs" / "INSTAGRAM-POSTS.md"
STORIES_DIR = REPO_ROOT / "instagram-post-stories"

sys.path.insert(0, str(SCRIPT_DIR))
from posts.group_1 import POSTS_1
from posts.group_2 import POSTS_2
from posts.group_3 import POSTS_3
from posts.group_4 import POSTS_4
from posts.group_5 import POSTS_5
from posts.group_6 import POSTS_6

ALL_TOPIC_POSTS = POSTS_1 + POSTS_2 + POSTS_3 + POSTS_4 + POSTS_5 + POSTS_6

GENERATOR_FILE = {
    "00-full-manifesto-20-slides": "tools/instagram/slides.html",
    **{p["slug"]: "tools/instagram/posts/group_1.py" for p in POSTS_1},
    **{p["slug"]: "tools/instagram/posts/group_2.py" for p in POSTS_2},
    **{p["slug"]: "tools/instagram/posts/group_3.py" for p in POSTS_3},
    **{p["slug"]: "tools/instagram/posts/group_4.py" for p in POSTS_4},
    **{p["slug"]: "tools/instagram/posts/group_5.py" for p in POSTS_5},
    **{p["slug"]: "tools/instagram/posts/group_6.py" for p in POSTS_6},
}


class SlideTextExtractor(HTMLParser):
    """Extract readable text blocks and image asset paths from a slide's HTML."""

    BLOCK_TAGS = {"h1", "h2", "h3", "p", "li", "div", "small"}
    SKIP_TAGS = {"svg", "script", "style"}

    def __init__(self):
        super().__init__()
        self.lines: list[str] = []
        self.images: list[str] = []
        self._buf: list[str] = []
        self._skip_depth = 0
        self._in_flaps = 0
        self._flaps_chars: list[str] = []

    def _flush(self):
        text = "".join(self._buf)
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            self.lines.append(text)
        self._buf = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        cls = attr_map.get("class", "")
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        if "flaps" in cls.split():
            self._flush()
            self._in_flaps += 1
            self._flaps_chars = []
            return
        if tag == "img":
            src = attr_map.get("src", "")
            if src and not src.endswith("logo.svg") and "/tools/instagram/emoji/" not in src:
                self.images.append(src.lstrip("/"))
        if tag == "br":
            self._buf.append(" ")
        elif tag in self.BLOCK_TAGS and not self._in_flaps:
            self._flush()

    def handle_endtag(self, tag):
        if tag in self.SKIP_TAGS:
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if self._skip_depth:
            return
        if self._in_flaps and tag == "div":
            self._in_flaps -= 1
            if self._in_flaps == 0:
                word = "".join(self._flaps_chars).strip()
                word = re.sub(r"\s+", " ", word)
                if word:
                    self.lines.append(f"[Split-flap board: {word}]")
            return
        if tag in self.BLOCK_TAGS and not self._in_flaps:
            self._flush()

    def handle_data(self, data):
        if self._skip_depth:
            return
        cleaned = html.unescape(data)
        if self._in_flaps:
            self._flaps_chars.append(cleaned)
        else:
            self._buf.append(cleaned)

    def finalize(self):
        self._flush()
        out = []
        for line in self.lines:
            if line in {"·", "—", "|"}:
                continue
            if not out or out[-1] != line:
                out.append(line)
        return out, sorted(set(self.images))


def extract_slide_content(snippet: str) -> tuple[list[str], list[str]]:
    parser = SlideTextExtractor()
    parser.feed(snippet)
    return parser.finalize()


def _format_source(src) -> str:
    if isinstance(src, (tuple, list)) and len(src) == 2:
        return f"**{src[0]}** — {src[1]}"
    return str(src)


def parse_manifesto_20() -> dict:
    """Parse Post 00 from tools/instagram/slides.html and its CAPTION.md."""
    raw_html = (SCRIPT_DIR / "slides.html").read_text(encoding="utf-8")
    caption_md = (STORIES_DIR / "00-full-manifesto-20-slides" / "CAPTION.md").read_text(encoding="utf-8")

    cap_match = re.search(r"```text\n(.*?)\n```", caption_md, re.S)
    caption = cap_match.group(1).strip() if cap_match else ""

    alt_map = {}
    for m in re.finditer(r"^\d+\.\s+\*\*([^*]+)\.png\*\*:\s*(.+)$", caption_md, re.M):
        alt_map[m.group(1).strip()] = m.group(2).strip()

    slides = []
    pattern = re.compile(
        r'<section class="slide ([^"]+)" data-slide="(\d+)" data-name="([^"]+)">(.*?)</section>',
        re.S,
    )
    for m in pattern.finditer(raw_html):
        theme, num, name, inner = m.group(1), m.group(2), m.group(3), m.group(4)
        lockup_m = re.search(r'<div class="brand-lockup">.*?<span>(.*?)</span>', inner, re.S)
        pill_m = re.search(r'<div class="section-pill">(.*?)</div>', inner, re.S)
        body_m = re.search(r'<div class="body"[^>]*>(.*?)<div class="rail-footer"', inner, re.S)
        lockup = html.unescape(lockup_m.group(1).strip()) if lockup_m else "KakiLima"
        pill = html.unescape(pill_m.group(1).strip()) if pill_m else ""
        body_html = body_m.group(1) if body_m else inner
        sdict = {
            "name": name,
            "theme": theme,
            "lockup": lockup,
            "pill": pill,
            "alt": alt_map.get(name, ""),
            "html": body_html,
        }
        if name == "01-cover":
            sdict["video"] = {"mode": "clip", "src": "docs/clips/ride.mp4", "speed": 1.4, "duration": 11.5}
        slides.append(sdict)

    return {
        "slug": "00-full-manifesto-20-slides",
        "title": "Full KakiLima Manifesto (22-Slide Overview)",
        "topic_badge": "Full Manifesto",
        "url_path": "/",
        "page_name": "KakiLima",
        "summary": "Complete 22-slide deep dive covering every section of KakiLima — Goals 1–3, wasted shade, PPRs & courtyard flats, street habits, OKU safety, KL–Klang BRT, road vs train receipts, one more lane, tolls, nuclear 101, governance, cost of inaction, boxed References, Visit CTA, and full-bleed KakiLima Promo End-Card.",
        "check_files": [
            "app/page.tsx",
            "app/about/page.tsx",
            "content/plan.ts",
            "content/ways.ts",
            "content/access.ts",
            "content/ideas.ts",
            "content/crash-course.ts",
            "data/advocates.ts",
            "src/evidence.js",
        ],
        "caption": caption,
        "sources": [
            (
                "All Site Sources",
                "Every figure across the overview links to primary sources documented in content/plan.ts, content/ways.ts, content/access.ts, content/ideas.ts, content/crash-course.ts, src/evidence.js, and topic docs 01–13.",
            ),
        ],
        "slides": slides,
    }


def render_topic_doc(num: int, post: dict) -> str:
    slug = post["slug"]
    total = len(post["slides"])
    gen_file = GENERATOR_FILE[slug]
    check_files = post.get("check_files", ["content/plan.ts"])
    n_vids = sum(1 for s in post["slides"] if s.get("video"))
    rerender_cmd = (
        "python3 tools/instagram/render.py && python3 tools/instagram/build_docs.py"
        if slug == "00-full-manifesto-20-slides"
        else f"python3 tools/instagram/build_series.py --only {slug[:2]} && python3 tools/instagram/build_docs.py"
    )

    slide_blocks = []
    for idx, s in enumerate(post["slides"], start=1):
        lines, imgs = extract_slide_content(s["html"])
        transcript_md = "\n".join(f"> {line}" for line in lines)
        assets_md = ", ".join(f"`{p}`" for p in imgs) if imgs else "_Typography / vector SVG only_"
        png_rel = f"../../instagram-post-stories/{slug}/slides/{s['name']}.png"

        motion_block = ""
        if s.get("video"):
            v = s["video"]
            mode = v["mode"]
            dur = v.get("duration", 9.0)
            mp4_rel = f"../../instagram-post-stories/{slug}/videos/{s['name']}.mp4"
            gif_rel = f"../../instagram-post-stories/{slug}/gifs/{s['name']}.gif"
            motion_block = (
                f"- **Motion video (`{mode}`, ~{dur:.1f}s):** "
                f"[Download `1080×1350` MP4]({mp4_rel}) · [GIF file]({gif_rel})\n\n"
                f"![Animated preview of {s['name']}]({gif_rel})\n\n"
            )

        slide_blocks.append(f"""### Slide {idx:02d}/{total:02d} — `{s['name']}`

- **Header:** `{s['lockup']}` · Pill: `{s['pill']}` · Theme: `{s['theme']}`
- **Static PNG:** [{s['name']}.png]({png_rel})
{motion_block}- **3D / visual assets:** {assets_md}
- **Alt text:** {s['alt']}

**On-slide text:**
{transcript_md}
""")

    sources_md = "\n".join(f"- {_format_source(src)}" for src in post["sources"])
    check_md = "\n".join(f"- [`{f}`](../../{f})" for f in check_files)

    return f"""# {num:02d} · {post['title']}

> **Back to index:** [`docs/INSTAGRAM-POSTS.md`](../INSTAGRAM-POSTS.md) · **Owner prompts:** [`OWNER-PROMPTS-VERBATIM.md`](OWNER-PROMPTS-VERBATIM.md) · **Guidelines:** [`GUIDELINES.md`](GUIDELINES.md) · **Slide assets:** [`instagram-post-stories/{slug}/`](../../instagram-post-stories/{slug}/) · **Live site page:** https://kakilima-my.vercel.app{post['url_path']}

![Contact sheet for {post['title']}](../../instagram-post-stories/{slug}/contact-sheet.jpg)

## Metadata & Review Controls

| Field | Value |
|---|---|
| **Post ID** | `{slug}` |
| **Slides** | {total} (`1080 × 1350 px` PNG · {n_vids} animated MP4 + preview GIF) |
| **Topic** | {post['topic_badge']} |
| **Closing Visit Page** | `{post.get('page_name', 'KakiLima')}` (`https://kakilima-my.vercel.app{post['url_path']}`) |
| **Generator source** | [`{gen_file}`](../../{gen_file}) |
| **Caption & alt-text file** | [`instagram-post-stories/{slug}/CAPTION.md`](../../instagram-post-stories/{slug}/CAPTION.md) |
| **Re-render after edits** | `{rerender_cmd}` |

### Agent Review Prompt (Copy/Paste to Any Reviewer Agent)

```text
Read docs/instagram/OWNER-PROMPTS-VERBATIM.md, docs/instagram/GUIDELINES.md, AGENTS.md, and docs/instagram/{slug}.md.
Cross-check every slide against the site source files listed below:
(1) Zero "Section 13" / "Seksyen 13" or other privacy leaks (use "Shah Alam" / "Shah Alam to KL" only),
(2) Every statistic, date, and source matches the site files accurately,
(3) Projections & examples are clearly labelled as such,
(4) Closing 3 slides follow the exact structure: N-2 = References & Sources (individual boxes: yellow title on top, newline, details below), N-1 = Visit [Page] [Link] for more in site styling, N = Full-bleed KakiLima promotional end-card (logo, wordmark, URL badge, tagline, disclaimer in 4:5),
(5) Any emojis use Apple emoji PNGs (not Noto), and motion pacing is calm (not too fast, not too slow).
If edits are needed, update {gen_file} and re-run `{rerender_cmd}`.
```

### Website Source Files to Cross-Check Against

{check_md}

---

## Slide-by-Slide Copy Transcript & Animated Previews

{chr(10).join(slide_blocks)}
---

## Ready-to-Paste Instagram Caption

```text
{post['caption']}
```

---

## Cited Studies & Articles

{sources_md}
"""


def render_master_index(all_posts: list[dict]) -> str:
    total_slides = sum(len(p["slides"]) for p in all_posts)
    total_videos = sum(sum(1 for s in p["slides"] if s.get("video")) for p in all_posts)
    rows = []
    for i, post in enumerate(all_posts):
        slug = post["slug"]
        n = len(post["slides"])
        v = sum(1 for s in post["slides"] if s.get("video"))
        rows.append(
            f"| {i:02d} | **[{post['title']}](instagram/{slug}.md)** | {n} slides ({v} MP4/GIF) | {post['topic_badge']} | "
            f"[MP4s, GIFs & PNGs](../instagram-post-stories/{slug}/) · [`{GENERATOR_FILE[slug]}`](../{GENERATOR_FILE[slug]}) |"
        )

    return f"""# KakiLima — Instagram Posts Documentation & Agent Review Hub

All **{len(all_posts)} Instagram video-bundle & carousel posts ({total_slides} slides total, {total_videos} animated `1080 × 1350` MP4s + embedded GitHub preview GIFs)** documented in plain Markdown by topic so both humans and other AI agents can watch the animations inline, read every slide word-for-word, verify facts against website sources, check privacy rules, and request edits cleanly.

- **Standalone Full-Bleed KakiLima Promotional End-Card (`1080 × 1350`):** [`instagram-post-stories/kakilima-promo-card.png`](../instagram-post-stories/kakilima-promo-card.png)

> [!IMPORTANT]
> **Mandatory Reading Before Creating or Editing Any Post:**
> 1. **[Owner’s Verbatim Prompts (`OWNER-PROMPTS-VERBATIM.md`)](instagram/OWNER-PROMPTS-VERBATIM.md)** — Every single user instruction preserved word-for-word so no agent ever loses context.
> 2. **[Post Production Guidelines (`GUIDELINES.md`)](instagram/GUIDELINES.md)** — Motion specs, Apple emoji rule, boxed Reference slide (`N-2`), Visit CTA (`N-1`), full-bleed KakiLima Promo End-Card (`N`), and rendering pipeline.
> 3. **[Repo Privacy Guardrails (`AGENTS.md`)](../AGENTS.md)** — Non-negotiable privacy checklist.

> [!CAUTION]
> **Privacy Check Before Approving Any Post (see [`AGENTS.md`](../AGENTS.md))**
> - **NEVER** mention `"Section 13"` or `"Seksyen 13"` — use **`"Shah Alam"`** or **`"Shah Alam to KL"`** only.
> - **NEVER** mention author age (calendar years only), employer/client/colleague names, bus route numbers tied to home, or the Goal 3 hypermarket brand.
> - Run before committing any edit:
>   ```bash
>   git grep -inE "section[[:space:]]*13|seksyen[[:space:]]*13" -- app/ components/ content/ src/ instagram-post-stories/ docs/instagram/ docs/INSTAGRAM-POSTS.md tools/ README.md
>   ```

## Posts by Topic

| # | Review Doc (GIF Previews + Full Slide Text + Sources + Caption) | Format | Topic | Assets & Generator |
|---|---|---|---|---|
{chr(10).join(rows)}

---

## How to Ask Another Agent to Review or Edit These Posts

Point any agent (Claude, Codex, Gemini, etc.) at the guidelines + a single topic doc (or the entire folder):

- **Single-topic fact check:** *"Read `docs/instagram/GUIDELINES.md` and `docs/instagram/11-nuclear-and-clean-energy.md`, and verify every figure, date, and source against `content/ideas.ts` and `content/crash-course.ts`."*
- **Full-series copy & privacy audit:** *"Read `docs/instagram/OWNER-PROMPTS-VERBATIM.md`, `AGENTS.md`, and all files in `docs/instagram/`, and check tone, privacy, 3-slide closing sequence, and factual accuracy against `app/` and `content/`."*
- **Editing & re-rendering:**
  1. Edit the post in `tools/instagram/posts/group_1.py` (Posts 01–04), `group_2.py` (Posts 05–07), `group_3.py` (Posts 08–10), `group_4.py` (Posts 11–13), `group_5.py` (Post 14), `group_6.py` (Post 15), or `tools/instagram/slides.html` (Post 00).
  2. Re-render PNGs (`0px` overflow verified), `1080 × 1350` MP4 videos, `400 × 500` preview GIFs, and Markdown docs:
     ```bash
     python3 tools/instagram/render.py        # Rebuilds Post 00 (22-slide overview + hero MP4/GIF)
     python3 tools/instagram/build_series.py  # Rebuilds Posts 01–15 (PNGs + MP4s + GIFs)
     python3 tools/instagram/build_docs.py    # Syncs docs/INSTAGRAM-POSTS.md & docs/instagram/*.md
     ```

## Agent Review Checklist

When reviewing any doc in [`docs/instagram/`](instagram/):
- [ ] **Privacy:** Zero mentions of Section 13 / Seksyen 13, author age, employers, or hypermarket brand.
- [ ] **Mandatory Final 3 Pages:**
  - `N-2 / N`: **References & Sources** with individual stacked boxes (yellow topic/source title on top, newline, details directly underneath inside each box).
  - `N-1 / N`: Site-styled **`Visit [Page Name] · [URL] for more`** CTA slide.
  - `N / N`: Full-bleed minimalist **KakiLima Promotional End-Card** (`promo-kakilima.png`, 4:5 Instagram ratio, centered logo + wordmark + URL badge + tagline + disclaimer, zero header/footer chrome).
- [ ] **Motion & Media:** Every motion slide has both `videos/<name>.mp4` (for Instagram) and `gifs/<name>.gif` (embedded in docs), paced smoothly ("not too fast, not too slow").
- [ ] **Apple Emoji Only:** Any emoji graphic rendered on slides comes from local Apple PNGs (`tools/instagram/emoji/`), never Linux Noto.
- [ ] **Numbers & Sources:** Every stat matches the linked website source files; projections/estimates are clearly labelled.
- [ ] **Render Check:** All edited slides pass `overflow=0px` and are visually checked via `contact-sheet.jpg`.
"""


def main():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    all_posts = [parse_manifesto_20()] + ALL_TOPIC_POSTS

    for idx, post in enumerate(all_posts):
        content = render_topic_doc(idx, post)
        body_check = re.sub(r'Zero "Section 13" / "Seksyen 13"', "", content, flags=re.I)
        if re.search(r"section\s*13|seksyen\s*13", body_check, re.I):
            raise ValueError(f"Privacy violation detected in {post['slug']}!")
        out_path = DOCS_DIR / f"{post['slug']}.md"
        out_path.write_text(content, encoding="utf-8")
        print(f"  Wrote {out_path.relative_to(REPO_ROOT)} ({len(post['slides'])} slides)")

    INDEX_MD.write_text(render_master_index(all_posts), encoding="utf-8")
    print(f"Wrote {INDEX_MD.relative_to(REPO_ROOT)} ({len(all_posts)} posts indexed)")


if __name__ == "__main__":
    main()
