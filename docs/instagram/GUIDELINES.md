# KakiLima — Instagram Posts & Video Carousel Guideline

> **Mandatory reading for any agent or contributor making/reviewing Instagram posts.**
> Also read [`OWNER-PROMPTS-VERBATIM.md`](OWNER-PROMPTS-VERBATIM.md) (Alif's exact words) and [`AGENTS.md`](../../AGENTS.md) (privacy guardrails).

---

## 1. Non-Negotiable Privacy & Honesty Rules

1. **NEVER mention `"Section 13"` or `"Seksyen 13"`** anywhere—copy, slides, captions, video frames, alt text, 3D signs, or metadata. Always use **`"Shah Alam"`** or **`"Shah Alam to KL"`** only.
2. **NEVER mention the author's age** (calendar years only), **employers/clients/colleagues**, **bus route numbers tied to home**, or the **Goal 3 hypermarket brand**.
3. **Every claim needs a real source** from the website (`content/`, `app/`, `src/evidence.js`). Projections, rough sums, and examples must explicitly say they are projections or examples.
4. **Keep honest trade-offs & catches visible** — never hype, never hide costs or downsides.

---

## 2. Post Structure & Mandatory Closing Pages

Every topic gets its **own dedicated post** (one post = one deep-dive topic):

1. **Cover slide (`01/N`):** Strong visual hook in KakiLima's Malaysian road-sign / asphalt / sky aesthetic.
2. **Body slides (`02` .. `N-2`):** Informative video-bundle slides pairing crisp headlines, concise stats/studies, and moving 3D visuals (or animated charts/traffic).
   - **Memes get their own dedicated page** (e.g., the *"my brother that's just trains 😭"* meme sits on its own slide in the Induced Demand post, not cramped onto a data slide).
   - **Three Street Habits** gets its own separate post with an overview slide covering all 3 habits together + individual evidence slides.
   - **OKU Accessibility**, **KL–Klang BRT**, **"Trains Lose Money"**, and **Induced Demand** each get their own separate post.
3. **Mandatory Reference Page (`N-1 / N`):** Every post MUST end with a dedicated **"References & Sources"** page right before the final slide (*"so ppl know im not a bullshitter"*), citing the real studies, reports, government budgets, and news articles used.
4. **Mandatory Visit CTA Page (`N / N`):** The final slide MUST match the **color palette and visual style of the website itself** (road-sign plate, lane ribbon, split-flap board, `Overpass` + `Atkinson Hyperlegible Next`) and clearly direct viewers to the exact page:
   - e.g., **`Visit [Page Name] · kakilima-my.vercel.app/[path] for more`**

---

## 3. Video-Bundle & Motion Rules

Instagram carousels natively support **video slides (`.mp4`)** mixed with or replacing static images. Build posts as an **informative bundle of moving videos** (`1080 × 1350 px`, 4:5 portrait, 30 fps H.264 `yuv420p`) while keeping **preview `.gif`s** embedded inside `docs/instagram/*.md` so humans and reviewers see motion right inside GitHub docs!

### Pacing Rule
- **Not too fast, not too slow** — calm, legible, deliberate motion (`6–12 seconds` per looping slide or smooth timelapse) so viewers can read the text while watching the 3D world move.

### Motion Style by Topic
| Topic | Required Motion Style |
|---|---|
| **Own lanes for buses & motorbikes** | Moving traffic showing jammed 2026 vs. smooth blue bus lane, yellow moto lane & green bike track (`drive.mp4` / `builder.mp4` + live moving traffic). |
| **Car parks into places for people** | **Timelapse video** (not static side-by-side) smoothly transforming empty tarmac into cafés, garden, futsal, pasar malam & outdoor cinema (`public/video/carpark-tall.mp4` / `docs/clips/car-park.mp4`). |
| **Use the shade we already built** | **Side-by-side IS good here — AND make the images move** (gentle camera pans / looping motion on both `beams` and `under` panels). |
| **Stack the cars (PPRs & shop lots)** | **Drone-showcase multi-angle pan** smoothly sweeping across angles—not too fast, not too slow—showing stacked parking, roof gardens, courts & walkable shop rows. |
| **Courtyard flats** | **Video showcase preview** (`public/video/courtyard-tall.mp4` / `docs/clips/courtyard.mp4`) showing blocks, shaded courtyard, kaki lima shops & bus stop coming together. |
| **OKU Accessibility** | Moving raised-crossing transformation (`docs/clips/crossing.mp4`) + smooth showcase pans of the 5 zero-step links. |
| **KL–Klang BRT** | Moving Federal Highway BRT video (`public/video/federal-highway-loop.mp4` / `federal-highway-tall.mp4`) + animated cost comparison. |
| **"Trains Lose Money." So Do Roads.** | Animated receipts / moving 4-car MRT train gliding past 800 cars. |
| **Induced Demand ("One More Lane")** | Multiple animated video pages (`public/video/one-more-lane-loop.mp4` / `one-more-lane-tall.mp4`) showing traffic filling new lanes + dedicated meme slide. |
| **Tolls (MLFF)** | Barrier-to-camera transformation video (`public/video/tolls-loop.mp4` / `tolls-tall.mp4`). |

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

---

## 5. Deliverables Per Post

For every post folder `instagram-post-stories/<slug>/`:
- `slides/*.png` — Crisp `1080 × 1350` static PNGs (every slide)
- `videos/*.mp4` — Instagram-ready `1080 × 1350` H.264 MP4 video slides for animated slides
- `gifs/*.gif` — Lightweight palette-optimized preview GIFs for GitHub docs
- `contact-sheet.jpg` — Full grid overview of all slides
- `CAPTION.md` — Ready-to-paste Instagram caption, full citations, advocate tags & alt text
- `docs/instagram/<slug>.md` — Plain-Markdown review doc with embedded preview GIFs, MP4 links, word-for-word slide transcripts, website cross-check files, and copy-paste Agent Review Prompt
