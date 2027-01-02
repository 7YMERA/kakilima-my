# KakiLima — Instagram Posts Documentation & Agent Review Hub

All **16 Instagram video-bundle & carousel posts (157 slides total, 54 animated `1080 × 1350` MP4s + embedded GitHub preview GIFs)** documented in plain Markdown by topic so both humans and other AI agents can watch the animations inline, read every slide word-for-word, verify facts against website sources, check privacy rules, and request edits cleanly.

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
| 00 | **[Full KakiLima Manifesto (22-Slide Overview)](instagram/00-full-manifesto-20-slides.md)** | 22 slides (1 MP4/GIF) | Full Manifesto | [MP4s, GIFs & PNGs](../instagram-post-stories/00-full-manifesto-20-slides/) · [`tools/instagram/slides.html`](../tools/instagram/slides.html) |
| 01 | **[“Trains Lose Money.” So Do Roads.](instagram/01-trains-lose-money-so-do-roads.md)** | 8 slides (2 MP4/GIF) | Roads vs Trains | [MP4s, GIFs & PNGs](../instagram-post-stories/01-trains-lose-money-so-do-roads/) · [`tools/instagram/posts/group_1.py`](../tools/instagram/posts/group_1.py) |
| 02 | **[Induced Demand: Why “One More Lane” Never Fixes the Jam](instagram/02-induced-demand-one-more-lane.md)** | 8 slides (2 MP4/GIF) | Induced Demand | [MP4s, GIFs & PNGs](../instagram-post-stories/02-induced-demand-one-more-lane/) · [`tools/instagram/posts/group_1.py`](../tools/instagram/posts/group_1.py) |
| 03 | **[Goal 1: Own Lanes for Buses & Motorbikes](instagram/03-own-lanes-for-buses-and-motorbikes.md)** | 8 slides (3 MP4/GIF) | Own Lanes · Goal 1 | [MP4s, GIFs & PNGs](../instagram-post-stories/03-own-lanes-for-buses-and-motorbikes/) · [`tools/instagram/posts/group_1.py`](../tools/instagram/posts/group_1.py) |
| 04 | **[Bring Back the KL–Klang BRT](instagram/04-bring-back-the-kl-klang-brt.md)** | 8 slides (2 MP4/GIF) | KL–Klang BRT | [MP4s, GIFs & PNGs](../instagram-post-stories/04-bring-back-the-kl-klang-brt/) · [`tools/instagram/posts/group_1.py`](../tools/instagram/posts/group_1.py) |
| 05 | **[Three Street Habits That Work Anywhere](instagram/05-three-street-habits.md)** | 8 slides (3 MP4/GIF) | Three Street Habits | [MP4s, GIFs & PNGs](../instagram-post-stories/05-three-street-habits/) · [`tools/instagram/posts/group_2.py`](../tools/instagram/posts/group_2.py) |
| 06 | **[OKU Accessibility: Front Door to Train Seat, Zero Steps](instagram/06-oku-accessibility.md)** | 8 slides (2 MP4/GIF) | OKU Safety | [MP4s, GIFs & PNGs](../instagram-post-stories/06-oku-accessibility/) · [`tools/instagram/posts/group_2.py`](../tools/instagram/posts/group_2.py) |
| 07 | **[Car Parks Into Places for People (Timelapse)](instagram/07-carparks-into-hangouts.md)** | 7 slides (1 MP4/GIF) | Goal 3 · Car Parks | [MP4s, GIFs & PNGs](../instagram-post-stories/07-carparks-into-hangouts/) · [`tools/instagram/posts/group_2.py`](../tools/instagram/posts/group_2.py) |
| 08 | **[Stack the Cars: Giving PPR & Shop Lot Ground Back to People](instagram/08-stack-the-cars-ppr-and-shoplots.md)** | 8 slides (3 MP4/GIF) | Stack the Cars | [MP4s, GIFs & PNGs](../instagram-post-stories/08-stack-the-cars-ppr-and-shoplots/) · [`tools/instagram/posts/group_3.py`](../tools/instagram/posts/group_3.py) |
| 09 | **[Courtyard Flats: Every Kitchen Should Look Onto a Garden](instagram/09-courtyard-flats.md)** | 8 slides (2 MP4/GIF) | Courtyard Flats | [MP4s, GIFs & PNGs](../instagram-post-stories/09-courtyard-flats/) · [`tools/instagram/posts/group_3.py`](../tools/instagram/posts/group_3.py) |
| 10 | **[Use the Shade We Already Built: Station Cities, Under-LRT & Highways](instagram/10-land-use-shade-and-station-cities.md)** | 8 slides (4 MP4/GIF) | Land Use & Shade | [MP4s, GIFs & PNGs](../instagram-post-stories/10-land-use-shade-and-station-cities/) · [`tools/instagram/posts/group_3.py`](../tools/instagram/posts/group_3.py) |
| 11 | **[The Scary One Is Coal: Why I’d Run Malaysia’s Trains on Nuclear](instagram/11-nuclear-and-clean-energy.md)** | 9 slides (1 MP4/GIF) | Clean Energy & Nuclear | [MP4s, GIFs & PNGs](../instagram-post-stories/11-nuclear-and-clean-energy/) · [`tools/instagram/posts/group_4.py`](../tools/instagram/posts/group_4.py) |
| 12 | **[Barrier-Free Tolls (MLFF) & Fixing Who’s Actually in Charge](instagram/12-tolls-mlff-and-governance.md)** | 9 slides (1 MP4/GIF) | Tolls & Governance | [MP4s, GIFs & PNGs](../instagram-post-stories/12-tolls-mlff-and-governance/) · [`tools/instagram/posts/group_4.py`](../tools/instagram/posts/group_4.py) |
| 13 | **[40,000 ECRL Tickets, Made-in-Malaysia Trains & What Doing Nothing Costs](instagram/13-ecrl-local-trains-recycling-and-cost.md)** | 9 slides (3 MP4/GIF) | Economy & Big Ideas | [MP4s, GIFs & PNGs](../instagram-post-stories/13-ecrl-local-trains-recycling-and-cost/) · [`tools/instagram/posts/group_4.py`](../tools/instagram/posts/group_4.py) |
| 14 | **[They Said It “Overlaps”](instagram/14-they-said-it-overlaps.md)** | 11 slides (10 MP4/GIF) | KL–Klang BRT | [MP4s, GIFs & PNGs](../instagram-post-stories/14-they-said-it-overlaps/) · [`tools/instagram/posts/group_5.py`](../tools/instagram/posts/group_5.py) |
| 15 | **[Did You Hear About the Gridlock?](instagram/15-did-you-hear-about-the-gridlock.md)** | 18 slides (14 MP4/GIF) | Klang Valley gridlock | [MP4s, GIFs & PNGs](../instagram-post-stories/15-did-you-hear-about-the-gridlock/) · [`tools/instagram/posts/group_6.py`](../tools/instagram/posts/group_6.py) |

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
