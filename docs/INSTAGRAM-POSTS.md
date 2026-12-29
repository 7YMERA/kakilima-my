# KakiLima — Instagram Posts Documentation & Agent Review Hub

All **10 Instagram carousel posts (88 slides total)** documented in plain Markdown by topic so both humans and other AI agents can read every slide word-for-word, verify facts against website sources, check privacy rules, and request edits without opening image files.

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
| 00 | **[Full KakiLima Manifesto (20-Slide Overview)](instagram/00-full-manifesto-20-slides.md)** | 20 slides | Full Manifesto | [PNGs & Caption](../instagram-post-stories/00-full-manifesto-20-slides/) · [`tools/instagram/slides.html`](../tools/instagram/slides.html) |
| 01 | **[“Trains Lose Money.” So Do Roads. (+ Why One More Lane Fails)](instagram/01-roads-and-one-more-lane.md)** | 8 slides | Roads & Transit Maths | [PNGs & Caption](../instagram-post-stories/01-roads-and-one-more-lane/) · [`tools/instagram/posts/batch_a.py`](../tools/instagram/posts/batch_a.py) |
| 02 | **[Give the Bus Its Own Lane + Bring Back the KL–Klang BRT](instagram/02-bus-lanes-and-brt.md)** | 8 slides | Bus Lanes & BRT | [PNGs & Caption](../instagram-post-stories/02-bus-lanes-and-brt/) · [`tools/instagram/posts/batch_a.py`](../tools/instagram/posts/batch_a.py) |
| 03 | **[Sidewalk Curbs, 30 km/h Streets & Zero-Step OKU Safety](instagram/03-sidewalk-curbs-and-oku-safety.md)** | 8 slides | Sidewalk Curbs & OKU | [PNGs & Caption](../instagram-post-stories/03-sidewalk-curbs-and-oku-safety/) · [`tools/instagram/posts/batch_a.py`](../tools/instagram/posts/batch_a.py) |
| 04 | **[From Musty Car Parks & Shop Lots to Places People Actually Hang Out](instagram/04-carparks-into-hangouts.md)** | 7 slides | Car Parks & Shop Lots | [PNGs & Caption](../instagram-post-stories/04-carparks-into-hangouts/) · [`tools/instagram/posts/batch_b.py`](../tools/instagram/posts/batch_b.py) |
| 05 | **[Home Designs: Courtyard Flats & Giving PPR Grounds Back to Kids](instagram/05-home-designs-courtyard-flats.md)** | 7 slides | Home Designs & PPRs | [PNGs & Caption](../instagram-post-stories/05-home-designs-courtyard-flats/) · [`tools/instagram/posts/batch_b.py`](../tools/instagram/posts/batch_b.py) |
| 06 | **[Land Use: Station Cities & Using the Shade We Already Built](instagram/06-land-use-shade-and-station-cities.md)** | 7 slides | Land Use & Shade | [PNGs & Caption](../instagram-post-stories/06-land-use-shade-and-station-cities/) · [`tools/instagram/posts/batch_b.py`](../tools/instagram/posts/batch_b.py) |
| 07 | **[The Scary One Is Coal: Why I’d Run Malaysia’s Trains on Nuclear](instagram/07-nuclear-and-clean-energy.md)** | 8 slides | Clean Energy & Nuclear | [PNGs & Caption](../instagram-post-stories/07-nuclear-and-clean-energy/) · [`tools/instagram/posts/batch_c.py`](../tools/instagram/posts/batch_c.py) |
| 08 | **[Barrier-Free Tolls (MLFF) & Fixing Who’s Actually in Charge](instagram/08-tolls-mlff-and-governance.md)** | 7 slides | Tolls & Governance | [PNGs & Caption](../instagram-post-stories/08-tolls-mlff-and-governance/) · [`tools/instagram/posts/batch_c.py`](../tools/instagram/posts/batch_c.py) |
| 09 | **[40,000 ECRL Tickets, Made-in-Malaysia Trains & What Doing Nothing Costs](instagram/09-intercity-local-trains-and-cost.md)** | 8 slides | Economy & Big Ideas | [PNGs & Caption](../instagram-post-stories/09-intercity-local-trains-and-cost/) · [`tools/instagram/posts/batch_c.py`](../tools/instagram/posts/batch_c.py) |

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
