# 01 · “Trains Lose Money.” So Do Roads. (+ Why One More Lane Fails)

> **Back to index:** [`docs/INSTAGRAM-POSTS.md`](../INSTAGRAM-POSTS.md) · **Slide assets:** [`instagram-post-stories/01-roads-and-one-more-lane/`](../../instagram-post-stories/01-roads-and-one-more-lane/) · **Live site page:** https://kakilima-my.vercel.app/why-trains

![Contact sheet for “Trains Lose Money.” So Do Roads. (+ Why One More Lane Fails)](../../instagram-post-stories/01-roads-and-one-more-lane/contact-sheet.jpg)

## Metadata & Review Controls

| Field | Value |
|---|---|
| **Post ID** | `01-roads-and-one-more-lane` |
| **Slides** | 8 (`1080 × 1350 px`, 4:5 portrait PNG) |
| **Topic** | Roads & Transit Maths |
| **Generator source** | [`tools/instagram/posts/batch_a.py`](../../tools/instagram/posts/batch_a.py) |
| **Caption & alt-text file** | [`instagram-post-stories/01-roads-and-one-more-lane/CAPTION.md`](../../instagram-post-stories/01-roads-and-one-more-lane/CAPTION.md) |
| **Re-render after edits** | `python3 tools/instagram/build_series.py && python3 tools/instagram/build_docs.py` |

### Agent Review Prompt (Copy/Paste to Any Reviewer Agent)

```text
Review docs/instagram/01-roads-and-one-more-lane.md against the site source files listed below and AGENTS.md.
Check: (1) zero "Section 13" / "Seksyen 13" or other privacy leaks (must only use "Shah Alam" / "Shah Alam to KL"),
(2) every statistic, date, and source matches the site files accurately,
(3) projections/estimates are clearly labelled as such, and
(4) tone stays plain, honest, and faithful to KakiLima.
If edits are needed, update tools/instagram/posts/batch_a.py and re-run `python3 tools/instagram/build_series.py && python3 tools/instagram/build_docs.py`.
```

### Website Source Files to Cross-Check Against

- [`app/why-trains/page.tsx`](../../app/why-trains/page.tsx)
- [`src/evidence.js`](../../src/evidence.js)

---

## Slide-by-Slide Copy Transcript

### Slide 01/08 — `01-cover.png`

- **Header:** `KakiLima · Deep Dive` · Pill: `Roads vs Trains` · Theme: `t-asphalt`
- **Rendered PNG:** [01-cover.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/01-cover.png)
- **3D / visual assets:** `public/img/one-more-lane.webp`
- **Alt text:** Title slide reading 'Trains lose money. So do roads.' above a 3D render of a wide jammed highway next to a smooth elevated train.

**On-slide text:**
> Deep Dive 01 · Real Bills & Peer-Reviewed Studies
> “Trains lose money.” So do roads.
> Every time someone asks for a train, someone else calls it a money pit. Let’s put Malaysia’s road receipt right next to KL’s train receipt — and check what “one more lane” really does.
> Neither roads nor trains were built to make a profit. Both are paid by the public — only one gets called a “loss”.

### Slide 02/08 — `02-the-two-receipts.png`

- **Header:** `The Real Bill` · Pill: `Budget 2027 vs 2025` · Theme: `t-asphalt`
- **Rendered PNG:** [02-the-two-receipts.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/02-the-two-receipts.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Two torn paper receipts comparing Budget 2027 national road upkeep (RM8.2B, RM0 tickets) with Rapid Rail 2025 net cost (RM603M after RM695M fares).

**On-slide text:**
> Have you ever checked the price of a road?
> Not a race (national roads vs one city’s rail, excluding build costs) — the point is we subsidise both.
> Looking after roads
> Whole country · Budget 2027
> Federal roadsRM2.5B
> State roadsRM5.7B
> Tickets sold on your streetRM0
> We payRM8.2B
> Running KL’s trains
> Rapid Rail · 2025 results
> Running costsRM1.32B
> Fares collected− RM695M
> Other income− RM27M
> We payRM603M
> “BUT I PAY ROAD TAX!”
> Road tax brings in ~RM3.3B/year across all of Malaysia — less than half of RM8.2B. Car purchase taxes bridge the gap, which is fine: that’s tax paying for public infrastructure everyone needs. Trains work the exact same way.
> Sources: The Star (Budget 2027 & 2022–2024 road tax RM9.83B) · The Edge (Rapid Rail 2025 results)

### Slide 03/08 — `03-hidden-road-bills.png`

- **Header:** `Hidden Road Costs` · Pill: `Public Budget` · Theme: `t-yellow`
- **Rendered PNG:** [03-hidden-road-bills.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/03-hidden-road-bills.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Three bold cost cards showing RM5–6B federal road maintenance need, RM592M annual toll freeze bill, and RM100M federal streetlights budget, plus a maintenance table.

**On-slide text:**
> More bills hiding in our road budget
> People say “trains are hard to maintain.” Roads have an identical maintenance list — plus you pay for the car yourself.
> RM5–6B
> What the Works Ministry says federal roads need yearly — double what they get. Potholes aren’t your imagination.
> RM592M
> 2026 government bill just to keep tolls from rising on 10 highways — nearly KL rail’s entire annual gap.
> RM100M
> Allocated in 2025 just for street lights and traffic lights on federal roads alone.
> SIDE BY SIDE: WHAT SOMEONE MUST KEEP FIXING
> TRAINS
> ROADS
> Tracks & viaducts
> Tarmac, potholes & flyovers
> Signals & power lines
> Traffic lights, cables & pumps
> Station lights & lifts
> Street lights & drains
> The trains (public)
> Your car (you pay out of pocket)
> Even toll highways lose money: in 2024, 12 of Malaysia’s 33 highway concessionaires recorded losses (The Star, Nov 2025).

### Slide 04/08 — `04-one-train-800-cars.png`

- **Header:** `Space & Capacity` · Pill: `Geometry Problem` · Theme: `t-blue`
- **Rendered PNG:** [04-one-train-800-cars.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/04-one-train-800-cars.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Visual showing 1 full 4-car MRT train carrying 1,200 people compared to a mosaic of 800 cars stretching over 5 km, citing MRT Corp and The Star 2019 solo-driver survey.

**On-slide text:**
> 1 full MRT train = ~800 cars (5+ km jam)
> Cars are a geometry problem. Even generously assuming 1.5 people per car at 7 m each, moving one trainload of commuters clogs over 5 kilometres of road.
> 1,200 PEOPLE · ONE TRAIN 4-car Kajang Line MRT
> THE SAME 1,200 PEOPLE IN CARS 87% of KV cars have 1 person!
> 1 car lane: ~1,500–2,000 people/hr
> 1 rail line: 10,000–25,000+ people/hr
> Sources: MRT Corp (Kajang Line trains) · The Star (2019 Klang Valley carpooling survey: 87% solo drivers) · NACTO Transit Street Design Guide

### Slide 05/08 — `05-induced-demand-study.png`

- **Header:** `Peer-Reviewed Evidence` · Pill: `Induced Demand` · Theme: `t-night`
- **Rendered PNG:** [05-induced-demand-study.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/05-induced-demand-study.png)
- **3D / visual assets:** `public/img/one-more-lane.webp`
- **Alt text:** Slide citing Duranton & Turner (American Economic Review 2011), Houston's 23-lane Katy Freeway (US$2.8B, evening commute rose from 47 to 70 min), and UKM Klang Valley gridlock warning.

**On-slide text:**
> PEER-REVIEWED · American Economic Review (2011)
> Why “one more lane” always fills back up
> THE FUNDAMENTAL LAW OF ROAD CONGESTION
> HOUSTON: 23 LANES
> US$2.8B spent widening the Katy Freeway. Quicker at first — then evening trips jumped from 47 min (2011) to 70 min (2014).
> Streetsblog USA, 2015
> 1-FOR-1 TRAFFIC
> Economists Duranton & Turner checked US cities: adding highway km increases driving by roughly the exact same proportion.
> Duranton & Turner, AER 2011
> KLANG VALLEY
> A UKM road researcher warned the Klang Valley risks permanent gridlock because every new road invites new traffic.
> Sinar Daily

### Slide 06/08 — `06-npe2-right-now.png`

- **Header:** `Happening Right Now` · Pill: `NPE 2 · RM1.7B` · Theme: `t-yellow`
- **Rendered PNG:** [06-npe2-right-now.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/06-npe2-right-now.png)
- **3D / visual assets:** _Typography / vector SVG only_
- **Alt text:** Yellow callout slide about Malaysia's NPE 2 elevated highway (RM1.7B, 27-month diversion at Pantai Dalam until March 2029) showing builder's own forecast of 40,000 vehicles/day growing 2–3% per year.

**On-slide text:**
> And we’re building the next one right now
> Since 18 Dec 2026, Pantai Dalam on the New Pantai Expressway is on a 27-month traffic diversion until 31 March 2029 — for NPE 2, a RM1.7 billion elevated highway to Jalan Istana.
> IN AN AREA THAT ALREADY HAS KTM & LRT
> WHAT THE BUILDER SAYS
> Takes ~40% of traffic off Jalan Bangsar and saves up to 25 minutes at rush hour. Privately financed and repaid by drivers in tolls (not tax money).
> WHAT MAKES ME NERVOUS
> The same company forecasts 40,000 vehicles/day in Year 1, then +2–3% more every single year. Even their own plan gets busier.
> “I hope it works. I’d just like the next RM1.7 billion to move people — not only cars.”
> Sources: Malay Mail (Dec 2026 diversion) · The Star (June 2026 NPE 2 target) · The Edge (traffic forecast)

### Slide 07/08 — `07-honest-buts.png`

- **Header:** `Honest Q&A` · Pill: `“But...”` · Theme: `t-white`
- **Rendered PNG:** [07-honest-buts.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/07-honest-buts.png)
- **3D / visual assets:** `public/img/train-meme.webp`
- **Alt text:** Honest answers to common objections: trains won't empty the highway (they let you skip the jam), we don't hate roads (ambulances, buses and lorries need them), and the 'my brother that's just trains' meme.

**On-slide text:**
> Let’s answer the two biggest “But...”s honestly
> “So trains will fix the jam?”
> No — and I won’t lie and promise that. Duranton & Turner found transit doesn’t empty highways either, because new drivers fill space. A train gives you a reliable way to skip the jam. The road stays busy, but you aren’t stuck on it.
> “So you hate roads?”
> Not at all. Buses, ambulances, delivery lorries, and your grandmother’s Grab all need smooth roads. Fix the potholes we already have first — just stop treating “one more lane” as a national transport plan.
> “If only there was a road for self-driving vehicles that carries 1,200 people at once with zero traffic jams…”
> my brother that’s just trains 😭

### Slide 08/08 — `08-cta.png`

- **Header:** `KakiLima` · Pill: `Save & Explore` · Theme: `t-blue`
- **Rendered PNG:** [08-cta.png](../../instagram-post-stories/01-roads-and-one-more-lane/slides/08-cta.png)
- **3D / visual assets:** `public/img/brt.webp`, `public/img/one-more-lane.webp`
- **Alt text:** Closing slide reading 'Stop asking whether a train makes money. Ask how many people it gets home on time.' with link to kakilima-my.vercel.app/why-trains.

**On-slide text:**
> THE BOTTOM LINE
> Stop asking whether a train makes money.
> Ask how many Malaysians it gets home to dinner on time.
> [Split-flap board: WHY TRAINS? 3D]
> Watch One More Lane in 3D
> See traffic expand step by step
> Next Post: Bring Back the BRT
> The cheaper, faster fix on Federal Highway
> kakilima-my.vercel.app/why-trains
> SAVE & SHARE ★

---

## Ready-to-Paste Instagram Caption

```text
“Trains lose money.” True. Now check the receipt for our roads. 🧾🚗🚆

Every time Malaysians ask for better rail or buses, someone says public transport is expensive, hard to maintain, and never breaks even.

Fair. Now ask the exact same questions about roads:
• Budget 2027 sets aside RM8.2 BILLION/year for federal (RM2.5B) and state (RM5.7B) road upkeep — and the street outside your house sells RM0 in tickets.
• The Works Ministry says federal roads actually need RM5–6B/year (double what they get).
• Malaysia spends RM592M/year just freezing tolls on 10 highways — nearly the entire RM603M net gap of KL’s Rapid Rail (2025).
• Meanwhile, 1 full MRT train carries 1,200 people — about 800 cars bumper-to-bumper (a 5+ km jam, since 87% of Klang Valley cars carry only the driver).

And “just one more lane” never fixes the jam:
• Duranton & Turner (American Economic Review, 2011) proved the Fundamental Law of Road Congestion — new highway capacity fills right back up.
• Houston spent US$2.8B widening the Katy Freeway to 23 lanes; evening trips still jumped from 47 to 70 minutes in 3 years.
• Right now Malaysia is building NPE 2 (RM1.7B, 27-month diversion till March 2029) — and even the builder expects 40,000 cars/day growing 2–3% every year.

Neither roads nor trains were built to make a profit. They exist to get people to work, school, and the clinic on time.

Read all sources & play the 3D One More Lane simulation at kakilima-my.vercel.app/why-trains (link in bio).

#KakiLima #JalanKita #Malaysia #WhyTrains #OneMoreLane #InducedDemand #KlangValley #PublicTransportMY #RapidKL #MRT #NPE2 #UrbanismMY
```

---

## Cited Studies & Articles

- The Star (Budget 2027): RM2.5B federal + RM5.7B state road upkeep
- The Edge: Rapid Rail 2025 results (RM1.32B costs, RM695M fares, RM603M net)
- The Star (Oct 2026): Works Ministry needs RM5–6B/yr for federal roads
- The Star (Dec 2025): RM592M/yr to freeze tolls on 10 highways
- The Star (Feb 2025): RM100M/yr federal street & traffic light upkeep
- MRT Corp & The Star (2019): 1,200 capacity per train; 87% solo drivers in Klang Valley
- G. Duranton & M. A. Turner (2011), American Economic Review, 101(6): 2616–2652
- Streetsblog USA (2015): 23-lane Houston Katy Freeway (US$2.8B, 47 → 70 min)
- Sinar Daily: UKM road researcher warning on Klang Valley gridlock
- Malay Mail / The Star / The Edge (2026): NPE 2 RM1.7B, 27-month diversion & forecast
