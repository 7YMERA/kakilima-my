# KakiLima — Instagram Posts & Video Carousel Guideline

> **Mandatory reading for any agent or contributor making/reviewing Instagram posts.**
> Also read [`OWNER-PROMPTS-VERBATIM.md`](OWNER-PROMPTS-VERBATIM.md) (Alif's exact words + unabridged visual breakdown) and [`AGENTS.md`](../../AGENTS.md) (privacy guardrails).

---

## 1. Non-Negotiable Privacy & Honesty Rules

1. **NEVER mention `"Section 13"` or `"Seksyen 13"`** anywhere—copy, slides, captions, video frames, alt text, 3D signs, or metadata. Always use **`"Shah Alam"`** or **`"Shah Alam to KL"`** only.
2. **NEVER mention the author's age** (calendar years only), **employers/clients/colleagues**, **bus route numbers tied to home**, or the **Goal 3 hypermarket brand**.
3. **Every claim needs a real source** from the website (`content/`, `app/`, `src/evidence.js`). Projections, rough sums, and examples must explicitly say they are projections or examples.
4. **Keep honest trade-offs & catches visible** — never hype, never hide costs or downsides.

---

## 2. Post Structure & Mandatory 3-Slide Closing Sequence

Every topic gets its **own dedicated post** (one post = one deep-dive topic), and **EVERY post across the entire series (`00`–`13` and all future posts)** MUST use the exact same structure — never leave older posts un-updated when a new layout standard is introduced:

1. **Cover slide (`01 / N`):** Strong visual hook in KakiLima's Malaysian road-sign / asphalt / sky aesthetic (animated where applicable).
2. **Body slides (`02` .. `N-3`):** Informative video-bundle slides pairing crisp headlines, concise stats/studies, and moving 3D visuals (or animated charts/traffic).
   - **Memes get their own dedicated page** (e.g., the *"my brother thats just trains 😭😭😭"* meme sits on its own slide in the Induced Demand post with authentic Apple emojis, not cramped onto a data slide).
   - **Three Street Habits** gets its own separate post with an overview slide covering all 3 habits together + individual evidence slides.
   - **OKU Accessibility**, **KL–Klang BRT**, **"Trains Lose Money"**, and **Induced Demand** each get their own separate post.
3. **Mandatory Boxed Reference Page (`N-2 / N` — `references.png`):**
   - Purpose: *"so ppl know im not a bullshitter"* — lists the real studies, reports, government budgets, and news articles used.
   - **Exact Required Format (DO NOT use a 2-column horizontal table inside one big half-empty box!):**
     - Render a vertical flex stack of **individually boxed source cards** (`#14191f` fill, `2px solid rgba(255,255,255,0.16)` border, `6px solid #ffc02e` bold yellow left accent bar, `border-radius: 14px`, `flex: 1` so cards fill the height evenly with zero empty void).
     - Inside every box:
       1. **Top line:** The topic/source title in bold KakiLima yellow (`#ffc02e`, `Overpass` 900).
       2. **New line (`\n`) directly below:** The full citation details continuing underneath across the full card width in crisp light text (`#e6eef7`, `Atkinson Hyperlegible Next`).
     - Include the bottom `.source-box` note confirming clickable URLs & full calculations live on `kakilima-my.vercel.app`.
4. **Mandatory Site-Styled Visit CTA Page (`N-1 / N` — `visit-more.png`):**
   - Matches the **exact color palette and visual style of the website itself** (cobalt highway blue `#0b55c4`, yellow road-sign plate `#ffc02e`, 4-lane ribbon, dark asphalt panel `#14191f`, 14-cell split-flap board, 2–3 3D preview cards, `SAVE & SHARE ★` button) and clearly directs viewers to the exact page:
     - **`Visit [Page Name] · kakilima-my.vercel.app/[path] for more`**
5. **Mandatory Full-Bleed KakiLima Promotional End-Card (`N / N` — `promo-kakilima.png`, plus standalone `instagram-post-stories/kakilima-promo-card.png`):**
   - Pure minimalist full-bleed promotional poster in **Instagram's 4:5 portrait ratio (`1080 × 1350 px`)** in the full context of KakiLima (inspired by the clean solid-yellow Mind The Train end-card & KakiLima's own `trailer-wide.mp4` end-card).
   - **Zero header bar, zero section pill, zero transit progress footer** (`full_bleed: True`).
   - Solid KakiLima signature yellow `#ffc02e` canvas with:
     - Centered large **KakiLima logo** (`public/img/logo.svg`, `176 × 176 px`, rounded corners + soft elevation shadow).
     - Giant bold **`KakiLima`** wordmark (`Overpass` 900, `152px`, `#14191f`).
     - Cobalt highway-sign URL plate **`kakilima-my.vercel.app`** (`#0b55c4` with white double inset border).
     - Bold tagline **`Streets Malaysia could have. Dreamed up by Alif Najmi.`** + bilingual motto **`Lintas dengan selamat dan tak harapkan nasib.`**
     - Centered bottom mini 4-lane accent bar + independent disclaimer (`Independent concepts, not Prasarana, MRT Corp, KTMB, DBKL or government projects. / Personal manifesto with public sources & 3D scenes · Nothing gets torn down.`) + `16px` 4-lane ribbon along the bottom edge.

---

## 3. Video-Bundle & Motion Rules

Instagram carousels natively support **video slides (`.mp4`)** mixed with or replacing static images. Build posts as an **informative bundle of moving videos** (`1080 × 1350 px`, 4:5 portrait, 30 fps H.264 `yuv420p`) while keeping **preview `.gif`s** (`400 × 500 px`, 10 fps palette-optimized) embedded inside `docs/instagram/*.md` so humans and reviewers see motion right inside GitHub docs!

### Only the visuals move
The owner's rule from 2 January 2027: every word is there from the first frame and stays still. Cars, buses, trains, maps and the camera move behind it. No fade-ins, pops or highlighter sweeps on text. Use `_scene` in `tools/instagram/posts/group_6.py` for new slides. The full standard for every website is `personal/agent-skills/techniques/instagram-posts-guideline/SKILL.md` in `agent-skills-index`.

### Pacing Rule
- **Not too fast, not too slow** — calm, legible, deliberate motion (`7–12.5 seconds` per looping slide, drone pan, or timelapse) so viewers can read the text while watching the 3D world move.

### Motion Style by Topic
| Topic | Required Motion Style |
|---|---|
| **Own lanes for buses & motorbikes** | Moving traffic showing jammed 2026 vs. smooth blue bus lane, yellow moto lane & green bike track (`drive.mp4` / `builder.mp4` + live moving traffic). |
| **Car parks into places for people** | **Timelapse video** (not static side-by-side) smoothly transforming empty tarmac into cafés, garden, futsal, pasar malam & outdoor cinema (`public/video/carpark-tall.mp4`). |
| **Use the shade we already built** | **Side-by-side IS good here — AND make the images move** (simultaneous smooth opposing camera pans on both `beams-2036` and `under-2036`). |
| **Stack the cars (PPRs & shop lots)** | **Drone-showcase multi-angle pan** smoothly sweeping across angles—not too fast, not too slow—showing stacked garages, roof gardens, courts & walkable shop rows. |
| **Courtyard flats** | **Video showcase preview** (`public/video/courtyard-tall.mp4`) showing blocks, shaded courtyard, kaki lima shops & bus stop coming together. |
| **OKU Accessibility** | Moving raised-crossing transformation (`docs/clips/crossing.mp4`) + multi-angle showcase pan of the 5 zero-step links. |
| **KL–Klang BRT** | Moving Federal Highway BRT video (`public/video/federal-highway-loop.mp4` / `federal-highway-tall.mp4`). |
| **"Trains Lose Money." So Do Roads.** | Moving highway/LRT cover + custom animated 4-car MRT train gliding smoothly over a creeping 800-car jam. |
| **Induced Demand ("One More Lane")** | Multiple animated video pages (`public/video/one-more-lane-loop.mp4` / `one-more-lane-tall.mp4`) showing traffic filling new lanes + dedicated train meme page. |
| **Tolls (MLFF)** | Moving overhead gantry video (`public/video/tolls-loop.mp4`). |

---

## 4. Visual Identity & Typography

- **Exact site tokens** (`app/globals.css`):
  - Road-sign cobalt `#0b55c4` (double white inset border), brand `#0047ab`
  - Moto / route-shield yellow `#ffc02e` / `#f5b518`
  - Asphalt `#2b3138` / `#20252b`, night `#10263f`, paint white `#f7f8f8`
  - Bike green `#11875f`, footpath sand `#d6cbb8`, signal red `#d92332`, sky `#a9d4ee` / `#cfe6f5`
  - **No purple or magenta, ever.**
- **Fonts:** `Overpass` (display/headings, 700–900) + `Atkinson Hyperlegible Next` (body, 400–800).
- **Emojis:** **ALWAYS use Apple emoji graphics** (PNG assets from `emoji-datasource-apple` stored locally in `tools/instagram/emoji/`), NEVER Linux Noto Color Emoji fallback.
- **Zero overflow:** Every rendered `1080 × 1350` slide must pass automated `overflow=0px` and zero broken image checks.
- **Consistency across MP4s & PNGs:** Whenever slide counts change on a post, re-render BOTH PNGs AND MP4/GIFs so the transit progress footer (`01 / 08`, etc.) matches across every file!

---

## 5. Deliverables Per Post

For every post folder `instagram-post-stories/<slug>/`:
- `slides/*.png` — Crisp `1080 × 1350` static PNGs (every slide, ending with `references.png`, `visit-more.png`, and `promo-kakilima.png`)
- `videos/*.mp4` — Instagram-ready `1080 × 1350` H.264 MP4 video slides for animated slides
- `gifs/*.gif` — Lightweight `400 × 500` palette-optimized preview GIFs for GitHub docs
- `contact-sheet.jpg` — Full grid overview of all slides
- `CAPTION.md` — Ready-to-paste Instagram caption, MP4/GIF index, full citations, advocate tags & alt text
- `docs/instagram/<slug>.md` — Plain-Markdown review doc with embedded preview GIFs, MP4 links, word-for-word slide transcripts, website cross-check files, and copy-paste Agent Review Prompt
- Standalone root asset: `instagram-post-stories/kakilima-promo-card.png`
