#!/usr/bin/env python3
"""Generate agent- & human-readable Markdown review docs for all KakiLima Instagram posts.

Outputs:
  - docs/INSTAGRAM-POSTS.md               (master index & agent review checklist)
  - docs/instagram/<slug>.md              (per-topic review doc with full slide transcripts,
                                           3D assets used, alt text, caption, & cited sources)

Run anytime after editing tools/instagram/slides.html or tools/instagram/posts/*.py:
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
from posts.batch_a import POSTS_A
from posts.batch_b import POSTS_B
from posts.batch_c import POSTS_C

ALL_TOPIC_POSTS = POSTS_A + POSTS_B + POSTS_C

# Exact repo source files an agent should cross-check each post against
CHECK_AGAINST = {
    "00-full-manifesto-20-slides": [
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
    "01-roads-and-one-more-lane": [
        "app/why-trains/page.tsx",
        "src/evidence.js",
    ],
    "02-bus-lanes-and-brt": [
        "app/bring-back-brt/page.tsx",
        "components/BusRoute.tsx",
        "content/plan.ts",
        "content/ideas.ts",
        "src/evidence.js",
    ],
    "03-sidewalk-curbs-and-oku-safety": [
        "app/oku-safety/page.tsx",
        "content/access.ts",
        "content/ways.ts",
        "src/evidence.js",
        "data/advocates.ts",
    ],
    "04-carparks-into-hangouts": [
        "app/page.tsx",
        "content/plan.ts",
        "app/worth-it/page.tsx",
    ],
    "05-home-designs-courtyard-flats": [
        "app/courtyard-flats/page.tsx",
        "content/plan.ts",
    ],
    "06-land-use-shade-and-station-cities": [
        "content/plan.ts",
        "content/ideas.ts",
    ],
    "07-nuclear-and-clean-energy": [
        "app/clean-energy/page.tsx",
        "app/nuclear-101/page.tsx",
        "content/ideas.ts",
        "content/crash-course.ts",
    ],
    "08-tolls-mlff-and-governance": [
        "app/tolls/page.tsx",
        "app/who-decides/page.tsx",
    ],
    "09-intercity-local-trains-and-cost": [
        "app/page.tsx",
        "app/worth-it/page.tsx",
        "components/CarCost.tsx",
        "content/ideas.ts",
        "data/advocates.ts",
    ],
}

GENERATOR_FILE = {
    "00-full-manifesto-20-slides": "tools/instagram/slides.html",
    "01-roads-and-one-more-lane": "tools/instagram/posts/batch_a.py",
    "02-bus-lanes-and-brt": "tools/instagram/posts/batch_a.py",
    "03-sidewalk-curbs-and-oku-safety": "tools/instagram/posts/batch_a.py",
    "04-carparks-into-hangouts": "tools/instagram/posts/batch_b.py",
    "05-home-designs-courtyard-flats": "tools/instagram/posts/batch_b.py",
    "06-land-use-shade-and-station-cities": "tools/instagram/posts/batch_b.py",
    "07-nuclear-and-clean-energy": "tools/instagram/posts/batch_c.py",
    "08-tolls-mlff-and-governance": "tools/instagram/posts/batch_c.py",
    "09-intercity-local-trains-and-cost": "tools/instagram/posts/batch_c.py",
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
            if src and not src.endswith("logo.svg"):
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
        # Deduplicate exact consecutive duplicates and ignore bare decorative bullets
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


def parse_manifesto_20() -> dict:
    """Parse Post 00 from tools/instagram/slides.html and its CAPTION.md."""
    raw_html = (SCRIPT_DIR / "slides.html").read_text(encoding="utf-8")
    caption_md = (STORIES_DIR / "00-full-manifesto-20-slides" / "CAPTION.md").read_text(encoding="utf-8")

    # Extract caption block
    cap_match = re.search(r"```text\n(.*?)\n```", caption_md, re.S)
    caption = cap_match.group(1).strip() if cap_match else ""

    # Extract alt text map from CAPTION.md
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
        # Split off top-bar for lockup & pill, parse body for transcript
        lockup_m = re.search(r'<div class="brand-lockup">.*?<span>(.*?)</span>', inner, re.S)
        pill_m = re.search(r'<div class="section-pill">(.*?)</div>', inner, re.S)
        body_m = re.search(r'<div class="body"[^>]*>(.*?)<div class="rail-footer"', inner, re.S)
        lockup = html.unescape(lockup_m.group(1).strip()) if lockup_m else "KakiLima"
        pill = html.unescape(pill_m.group(1).strip()) if pill_m else ""
        body_html = body_m.group(1) if body_m else inner
        slides.append({
            "name": name,
            "theme": theme,
            "lockup": lockup,
            "pill": pill,
            "alt": alt_map.get(name, ""),
            "html": body_html,
        })

    return {
        "slug": "00-full-manifesto-20-slides",
        "title": "Full KakiLima Manifesto (20-Slide Overview)",
        "topic_badge": "Full Manifesto",
        "url_path": "/",
        "summary": "Complete 20-slide deep dive covering every section of KakiLima — Goals 1–3, wasted shade, PPRs & courtyard flats, street habits, OKU safety, KL–Klang BRT, road vs train receipts, one more lane, tolls, nuclear 101, governance, cost of inaction, and 3D explorer.",
        "caption": caption,
        "sources": [
            "Every figure across the 20-slide overview links to primary sources documented in content/plan.ts, content/ways.ts, content/access.ts, content/ideas.ts, content/crash-course.ts, src/evidence.js, and individual topic review docs 01–09.",
        ],
        "slides": slides,
    }


def render_topic_doc(num: int, post: dict) -> str:
    slug = post["slug"]
    total = len(post["slides"])
    gen_file = GENERATOR_FILE[slug]
    check_files = CHECK_AGAINST[slug]
    rerender_cmd = (
        "python3 tools/instagram/render.py && python3 tools/instagram/build_docs.py"
        if slug == "00-full-manifesto-20-slides"
        else "python3 tools/instagram/build_series.py && python3 tools/instagram/build_docs.py"
    )

    slide_blocks = []
    for idx, s in enumerate(post["slides"], start=1):
        lines, imgs = extract_slide_content(s["html"])
        transcript_md = "\n".join(f"> {line}" for line in lines)
        assets_md = ", ".join(f"`{p}`" for p in imgs) if imgs else "_Typography / vector SVG only_"
        png_rel = f"../../instagram-post-stories/{slug}/slides/{s['name']}.png"
        slide_blocks.append(f"""### Slide {idx:02d}/{total:02d} — `{s['name']}.png`

- **Header:** `{s['lockup']}` · Pill: `{s['pill']}` · Theme: `{s['theme']}`
- **Rendered PNG:** [{s['name']}.png]({png_rel})
- **3D / visual assets:** {assets_md}
- **Alt text:** {s['alt']}

**On-slide text:**
{transcript_md}
""")

    sources_md = "\n".join(f"- {src}" for src in post["sources"])
    check_md = "\n".join(f"- [`{f}`](../../{f})" for f in check_files)

    return f"""# {num:02d} · {post['title']}

> **Back to index:** [`docs/INSTAGRAM-POSTS.md`](../INSTAGRAM-POSTS.md) · **Slide assets:** [`instagram-post-stories/{slug}/`](../../instagram-post-stories/{slug}/) · **Live site page:** https://kakilima-my.vercel.app{post['url_path']}

![Contact sheet for {post['title']}](../../instagram-post-stories/{slug}/contact-sheet.jpg)

## Metadata & Review Controls

| Field | Value |
|---|---|
| **Post ID** | `{slug}` |
| **Slides** | {total} (`1080 × 1350 px`, 4:5 portrait PNG) |
| **Topic** | {post['topic_badge']} |
| **Generator source** | [`{gen_file}`](../../{gen_file}) |
| **Caption & alt-text file** | [`instagram-post-stories/{slug}/CAPTION.md`](../../instagram-post-stories/{slug}/CAPTION.md) |
| **Re-render after edits** | `{rerender_cmd}` |

### Agent Review Prompt (Copy/Paste to Any Reviewer Agent)

```text
Review docs/instagram/{slug}.md against the site source files listed below and AGENTS.md.
Check: (1) zero "Section 13" / "Seksyen 13" or other privacy leaks (must only use "Shah Alam" / "Shah Alam to KL"),
(2) every statistic, date, and source matches the site files accurately,
(3) projections/estimates are clearly labelled as such, and
(4) tone stays plain, honest, and faithful to KakiLima.
If edits are needed, update {gen_file} and re-run `{rerender_cmd}`.
```

### Website Source Files to Cross-Check Against

{check_md}

---

## Slide-by-Slide Copy Transcript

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
    rows = []
    for i, post in enumerate(all_posts):
        slug = post["slug"]
        n = len(post["slides"])
        rows.append(
            f"| {i:02d} | **[{post['title']}](instagram/{slug}.md)** | {n} slides | {post['topic_badge']} | "
            f"[PNGs & Caption](../instagram-post-stories/{slug}/) · [`{GENERATOR_FILE[slug]}`](../{GENERATOR_FILE[slug]}) |"
        )

    return f"""# KakiLima — Instagram Posts Documentation & Agent Review Hub

All **{len(all_posts)} Instagram carousel posts ({total_slides} slides total)** documented in plain Markdown by topic so both humans and other AI agents can read every slide word-for-word, verify facts against website sources, check privacy rules, and request edits without opening image files.

> [!CAUTION]
> **Privacy Check Before Approving Any Post (see [`AGENTS.md`](../AGENTS.md))**
> - **NEVER** mention `"Section 13"` or `"Seksyen 13"` — use **`"Shah Alam"`** or **`"Shah Alam to KL"`** only.
> - **NEVER** mention author age (calendar years only), employer/client/colleague names, bus route numbers tied to home, or the Goal 3 hypermarket brand.
> - Run before committing any edit:
>   ```bash
>   git grep -inE "section[[:space:]]*13|seksyen[[:space:]]*13" -- app/ components/ content/ src/ instagram-post-stories/ docs/instagram/ docs/INSTAGRAM-POSTS.md tools/ README.md
>   ```

## Posts by Topic

| # | Review Doc (Full Slide Text + Sources + Caption) | Slides | Topic | Assets & Generator |
|---|---|---|---|---|
{chr(10).join(rows)}

---

## How to Ask Another Agent to Review These Posts

You can point any agent (Claude, Codex, Opus, etc.) at a single topic doc or the whole folder:

- **Single-topic fact check:** *"Read `docs/instagram/07-nuclear-and-clean-energy.md` and verify every figure, date, and source against `content/ideas.ts` and `content/crash-course.ts`."*
- **Full-series copy & privacy audit:** *"Read all files in `docs/instagram/` and check tone, privacy rules in `AGENTS.md`, honest trade-offs, and factual accuracy against `app/` and `content/`."*
- **Requesting edits & re-rendering:**
  1. Edit the post copy in `tools/instagram/posts/batch_a.py` (Posts 01–03), `batch_b.py` (Posts 04–06), `batch_c.py` (Posts 07–09), or `tools/instagram/slides.html` (Post 00).
  2. Re-render PNGs (`1080 × 1350`, automatic `0px` overflow check) and regenerate these Markdown docs:
     ```bash
     python3 tools/instagram/render.py        # Rebuilds Post 00 (20-slide overview)
     python3 tools/instagram/build_series.py  # Rebuilds Posts 01–09 (topic deep dives)
     python3 tools/instagram/build_docs.py    # Syncs docs/INSTAGRAM-POSTS.md & docs/instagram/*.md
     ```

## Agent Review Checklist

When reviewing any doc in [`docs/instagram/`](instagram/):
- [ ] **Privacy:** Zero mentions of Section 13 / Seksyen 13, author age, employers, or hypermarket brand.
- [ ] **Numbers & Sources:** Every stat matches the linked website source files; projections/estimates are explicitly labelled as projections or examples.
- [ ] **Honest Trade-Offs:** Downsides and caveats stay intact (no hype, no hidden costs).
- [ ] **Style & Accessibility:** Matches KakiLima's plain Malaysian English voice, `Overpass` + `Atkinson Hyperlegible Next` road-sign aesthetic, no purple/magenta, and complete alt text for every slide.
- [ ] **Render Check:** All edited slides re-rendered cleanly with `overflow=0px` and visually checked via `contact-sheet.jpg`.
"""


def main():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    all_posts = [parse_manifesto_20()] + ALL_TOPIC_POSTS

    for idx, post in enumerate(all_posts):
        content = render_topic_doc(idx, post)
        # Guardrail: fail loudly if Section 13 / Seksyen 13 sneaks into generated copy
        # (ignoring the explicit prohibition line inside the Agent Review Prompt)
        body_check = re.sub(r'zero "Section 13" / "Seksyen 13"', "", content, flags=re.I)
        if re.search(r"section\s*13|seksyen\s*13", body_check, re.I):
            raise ValueError(f"Privacy violation detected in {post['slug']}!")
        out_path = DOCS_DIR / f"{post['slug']}.md"
        out_path.write_text(content, encoding="utf-8")
        print(f"  Wrote {out_path.relative_to(REPO_ROOT)} ({len(post['slides'])} slides)")

    INDEX_MD.write_text(render_master_index(all_posts), encoding="utf-8")
    print(f"Wrote {INDEX_MD.relative_to(REPO_ROOT)} ({len(all_posts)} posts indexed)")


if __name__ == "__main__":
    main()
