# 02 · Induced Demand: Why “One More Lane” Never Fixes the Jam

> **Back to index:** [`docs/INSTAGRAM-POSTS.md`](../INSTAGRAM-POSTS.md) · **Owner prompts:** [`OWNER-PROMPTS-VERBATIM.md`](OWNER-PROMPTS-VERBATIM.md) · **Guidelines:** [`GUIDELINES.md`](GUIDELINES.md) · **Slide assets:** [`instagram-post-stories/02-induced-demand-one-more-lane/`](../../instagram-post-stories/02-induced-demand-one-more-lane/) · **Live site page:** https://kakilima-my.vercel.app/why-trains

![Contact sheet for Induced Demand: Why “One More Lane” Never Fixes the Jam](../../instagram-post-stories/02-induced-demand-one-more-lane/contact-sheet.jpg)

## Metadata & Review Controls

| Field | Value |
|---|---|
| **Post ID** | `02-induced-demand-one-more-lane` |
| **Slides** | 8 (`1080 × 1350 px` PNG · 2 animated MP4 + preview GIF) |
| **Topic** | Induced Demand |
| **Closing Visit Page** | `“Trains Lose Money”` (`https://kakilima-my.vercel.app/why-trains`) |
| **Generator source** | [`tools/instagram/posts/group_1.py`](../../tools/instagram/posts/group_1.py) |
| **Caption & alt-text file** | [`instagram-post-stories/02-induced-demand-one-more-lane/CAPTION.md`](../../instagram-post-stories/02-induced-demand-one-more-lane/CAPTION.md) |
| **Re-render after edits** | `python3 tools/instagram/build_series.py --only 02 && python3 tools/instagram/build_docs.py` |

### Agent Review Prompt (Copy/Paste to Any Reviewer Agent)

```text
Read docs/instagram/OWNER-PROMPTS-VERBATIM.md, docs/instagram/GUIDELINES.md, AGENTS.md, and docs/instagram/02-induced-demand-one-more-lane.md.
Cross-check every slide against the site source files listed below:
(1) Zero "Section 13" / "Seksyen 13" or other privacy leaks (use "Shah Alam" / "Shah Alam to KL" only),
(2) Every statistic, date, and source matches the site files accurately,
(3) Projections & examples are clearly labelled as such,
(4) Closing 3 slides follow the exact structure: N-2 = References & Sources (individual boxes: yellow title on top, newline, details below), N-1 = Visit [Page] [Link] for more in site styling, N = Full-bleed KakiLima promotional end-card (logo, wordmark, URL badge, tagline, disclaimer in 4:5),
(5) Any emojis use Apple emoji PNGs (not Noto), and motion pacing is calm (not too fast, not too slow).
If edits are needed, update tools/instagram/posts/group_1.py and re-run `python3 tools/instagram/build_series.py --only 02 && python3 tools/instagram/build_docs.py`.
```

### Website Source Files to Cross-Check Against

- [`app/why-trains/page.tsx`](../../app/why-trains/page.tsx)
- [`app/page.tsx`](../../app/page.tsx)
- [`src/evidence.js`](../../src/evidence.js)

---

## Slide-by-Slide Copy Transcript & Animated Previews

### Slide 01/08 — `01-cover-video`

- **Header:** `KakiLima · Deep Dive` · Pill: `Induced Demand` · Theme: `t-night`
- **Static PNG:** [01-cover-video.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/01-cover-video.png)
- **Motion video (`clip`, ~9.0s):** [Download `1080×1350` MP4](../../instagram-post-stories/02-induced-demand-one-more-lane/videos/01-cover-video.mp4) · [GIF file](../../instagram-post-stories/02-induced-demand-one-more-lane/gifs/01-cover-video.gif)

![Animated preview of 01-cover-video](../../instagram-post-stories/02-induced-demand-one-more-lane/gifs/01-cover-video.gif)

- **3D / visual assets:** `public/img/one-more-lane.webp`
- **Alt text:** Animated cover video showing traffic building up across extra highway lanes while an elevated train glides smoothly overhead.

**On-slide text:**
> Post 02 · Induced Demand & Peer-Reviewed Studies
> Just one more lane. It fills up every time.
> Why widening highways never beats congestion — from Houston’s 23-lane freeway to Malaysia’s RM1.7B NPE 2 right now.
> ANIMATED · WATCH IT FILL UP

### Slide 02/08 — `02-watch-one-more-lane`

- **Header:** `3D Simulation` · Pill: `Step by Step` · Theme: `t-asphalt`
- **Static PNG:** [02-watch-one-more-lane.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/02-watch-one-more-lane.png)
- **Motion video (`clip`, ~12.0s):** [Download `1080×1350` MP4](../../instagram-post-stories/02-induced-demand-one-more-lane/videos/02-watch-one-more-lane.mp4) · [GIF file](../../instagram-post-stories/02-induced-demand-one-more-lane/gifs/02-watch-one-more-lane.gif)

![Animated preview of 02-watch-one-more-lane](../../instagram-post-stories/02-induced-demand-one-more-lane/gifs/02-watch-one-more-lane.gif)

- **3D / visual assets:** `public/video/one-more-lane-tall.webp`
- **Alt text:** Paced 3D video timelapse from kakilima-my showing a road widened lane by lane until new cars fill every lane into gridlock.

**On-slide text:**
> Watch what one more lane actually does
> Wider roads feel faster for a few months — then people switch trips, move further out, and fill the extra asphalt right back up.
> TIMELAPSE · ONE MORE LANE
> Illustrative traffic model (cars react to each other; shows how induced demand works, not a forecast for one road).

### Slide 03/08 — `03-peer-reviewed-studies`

- **Header:** `Real Research` · Pill: `AER 2011 · Houston · UKM` · Theme: `t-white`
- **Static PNG:** [03-peer-reviewed-studies.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/03-peer-reviewed-studies.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Three evidence cards citing Duranton & Turner (AER 2011), Houston's 23-lane US$2.8B Katy Freeway (evening trip jumped 47 to 70 min), and a UKM researcher warning of Klang Valley gridlock.

**On-slide text:**
> NOT JUST MY ANIMATION · Peer-Reviewed Economics
> City after city proved the same law
> HOUSTON MADE ONE 23 LANES WIDE
> They spent US$2.8 billion widening the Katy Freeway. Quicker at first — then evening trips went from 47 min (2011) to 70 min (2014). (Streetsblog USA)
> THE FUNDAMENTAL LAW OF CONGESTION
> Economists Duranton & Turner checked US cities: adding highway kilometres increases driving by almost the exact same amount. (American Economic Review, 2011)
> EXPERTS WARN ABOUT KLANG VALLEY TOO
> A UKM road researcher warned the Klang Valley faces permanent gridlock because every new highway invites new traffic. (Sinar Daily)

### Slide 04/08 — `04-npe2-right-now`

- **Header:** `Happening Right Now` · Pill: `NPE 2 · RM1.7B` · Theme: `t-yellow`
- **Static PNG:** [04-npe2-right-now.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/04-npe2-right-now.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Yellow callout on Malaysia's NPE 2 elevated highway (RM1.7B, 27-month diversion at Pantai Dalam until March 2029) showing both the builder's claims and their own forecast of 40,000 cars/day growing 2–3% annually.

**On-slide text:**
> And we’re building the next one right now
> Since 18 Dec 2026, Pantai Dalam on the NPE has been on a 27-month diversion until 31 March 2029 — for NPE 2, a RM1.7 billion elevated highway to Jalan Istana.
> IN AN AREA THAT ALREADY HAS KTM & LRT
> WHAT THE BUILDER SAYS
> Takes ~40% of traffic off Jalan Bangsar and saves up to 25 minutes at rush hour. Privately borrowed and repaid by drivers in tolls (not tax money).
> WHAT MAKES ME NERVOUS
> The same company expects 40,000 vehicles/day in Year 1, then +2–3% more every year. Even their own plan has it getting busier.
> “I hope it works. I’d just like the next RM1.7 billion to move people — not only cars.”

### Slide 05/08 — `05-just-trains-meme`

- **Header:** `Be Real For A Second` · Pill: `Dedicated Meme Page` · Theme: `t-white`
- **Static PNG:** [05-just-trains-meme.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/05-just-trains-meme.png)
- **3D / visual assets:** `public/img/train-meme.webp`
- **Alt text:** Dedicated meme page featuring the self-driving car roads vs railway tracks eyes meme with the caption 'my brother thats just trains' and three Apple crying emojis.

**On-slide text:**
> “if only there was a road for self-driving cars that can bring many people at once and doesn’t have to experience traffic jams…”
> my brother thats just trains

### Slide 06/08 — `references`

- **Header:** `References & Sources` · Pill: `Induced Demand` · Theme: `t-asphalt`
- **Static PNG:** [references.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/references.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Reference page with individually boxed sources (yellow title on top, details below) listing all primary studies, government figures, and news articles cited in this Induced Demand post.

**On-slide text:**
> CHECK THE RECEIPTS · Public Sources & Peer-Reviewed Studies
> References & primary sources
> Don’t take my word for it — every number in this post comes from public data or published research:
> Duranton & Turner (2011)
> “The Fundamental Law of Road Congestion”, American Economic Review, 101(6): 2616–2652.
> Streetsblog USA (2015)
> Houston’s 23-lane Katy Freeway (US$2.8B): evening commute rose 47 min (2011) → 70 min (2014).
> Sinar Daily
> UKM road researcher warns Klang Valley risks permanent traffic gridlock from induced traffic.
> Malay Mail (Dec 2026)
> NPE 2: 27-month traffic diversion at Pantai Dalam / Pantai Sentral through 31 March 2029.
> The Star (June 2026)
> NPE 2 RM1.7B elevated highway targeted for Oct 2029; builder’s 40% Jalan Bangsar claim.
> The Edge (2026)
> Builder traffic forecast: 40,000 vehicles/day in Year 1, growing 2–3% annually.
> Every clickable URL & full calculation is linked live on kakilima-my.vercel.app. Projections & examples are labelled as such.

### Slide 07/08 — `visit-more`

- **Header:** `KakiLima` · Pill: `Visit For More` · Theme: `t-blue`
- **Static PNG:** [visit-more.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/visit-more.png)
- **3D / visual assets:** `public/img/highway-rule.webp`, `public/img/one-more-lane.webp`
- **Alt text:** Closing CTA slide in KakiLima's highway-blue and yellow site theme reading 'Visit “Trains Lose Money” at kakilima-my.vercel.app/why-trains for more' with 3D previews.

**On-slide text:**
> VISIT “TRAINS LOSE MONEY” FOR MORE
> Stop widening the same bottleneck. Build ways to skip it.
> Play the interactive 3D One More Lane simulation and check every linked study on the website.
> [Split-flap board: ONE MORE LANE?]
> One More Lane in 3D
> Watch extra lanes fill up step by step
> Where I’d Put Trains
> Map of Ideas · /ideas#rail
> Visit “Trains Lose Money” for more →
> kakilima-my.vercel.app/why-trains
> SAVE & SHARE ★

### Slide 08/08 — `promo-kakilima`

- **Header:** `KakiLima` · Pill: `Promotional End-Card` · Theme: `t-yellow`
- **Static PNG:** [promo-kakilima.png](../../instagram-post-stories/02-induced-demand-one-more-lane/slides/promo-kakilima.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Full-bleed KakiLima yellow promotional poster in 4:5 Instagram ratio featuring the centered KakiLima lane logo, bold KakiLima wordmark, cobalt road-sign badge reading kakilima-my.vercel.app, tagline 'Streets Malaysia could have. Dreamed up by Alif Najmi.', and independent concepts disclaimer.

**On-slide text:**
> KakiLima
> kakilima-my.vercel.app
> Streets Malaysia could have. Dreamed up by Alif Najmi.
> Lintas dengan selamat dan tak harapkan nasib.
> Independent concepts, not Prasarana, MRT Corp, KTMB, DBKL or government projects. Personal manifesto with public sources & 3D scenes · Nothing gets torn down.

---

## Ready-to-Paste Instagram Caption

```text
Just one more lane, bro. It fills up every single time. 🚗🚗🚗🚆

We’ve tried widening roads for 50 years — and every time, the traffic jam comes right back. Here’s the real research behind why:
• Duranton & Turner (American Economic Review, 2011) measured US cities and proved the “Fundamental Law of Road Congestion”: adding highway kilometres increases driving by almost the exact same proportion.
• Houston spent US$2.8 BILLION widening the Katy Freeway to 23 lanes — and evening commutes STILL jumped from 47 minutes (2011) to 70 minutes (2014) (Streetsblog USA).
• A UKM road researcher has warned that the Klang Valley risks permanent gridlock because new roads bring new traffic (Sinar Daily).
• Right now in Malaysia: NPE 2 (RM1.7B elevated highway, 27-month diversion at Pantai Dalam until 31 March 2029) is going up beside existing KTM & LRT lines — and even the builder’s own forecast expects 40,000 vehicles/day growing +2–3% every year!

Swipe to Slide 05 for the honest reaction 😭😭😭

Visit “Trains Lose Money” at kakilima-my.vercel.app/why-trains for the full 3D One More Lane simulation & sources.

#KakiLima #InducedDemand #OneMoreLane #NPE2 #KlangValley #TrafficJamMY #PublicTransportMY #UrbanismMY #Trains
```

---

## Cited Studies & Articles

- **Duranton & Turner (AER 2011)** — “The Fundamental Law of Road Congestion”, American Economic Review 101(6): 2616–2652.
- **Streetsblog USA (2015)** — Houston's 23-lane Katy Freeway (US$2.8B): evening commute rose 47 min (2011) → 70 min (2014).
- **Sinar Daily** — UKM road researcher warns Klang Valley risks permanent traffic gridlock as new roads bring new traffic.
- **Malay Mail (Dec 2026)** — NPE 2: 27-month diversion at Pantai Dalam / Pantai Sentral until 31 March 2029.
- **The Star & The Edge (2026)** — NPE 2 RM1.7B elevated highway; builder forecasts 40,000 vehicles/day + 2–3% annual growth.
