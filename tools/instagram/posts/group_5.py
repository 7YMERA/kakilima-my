"""Topic Post 14: They Said It “Overlaps”. The Hansard on why the KL–Klang BRT was cancelled, and the ask."""

from helpers import make_promo_slide, make_reference_slide, make_visit_slide


def _stops(title: str, names: list[str], start: int, mixed: bool = False) -> str:
    """One column of the route. A name ending in * is shared with LRT3 and turns yellow once the line is drawn."""
    items = ""
    for i, n in enumerate(names, start=start):
        shared = n.endswith("*")
        pill = '<span class="shared-pill">LRT3</span>' if shared else ""
        items += f'<li class="rise{" late" if shared else ""}" style="--d:{0.3 + i * 0.14:.2f}s">{n.rstrip("*")}{pill}</li>'
    return f"""<div class="card-sunk" style="padding:24px 20px;">
      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-bus);margin-bottom:18px;">{title}</div>
      <ul class="brt-stops big{' mixed' if mixed else ''}">{items}</ul></div>"""


def _road(name: str, date: str, i: int) -> str:
    last = i == 3
    chip = "background:var(--lane-moto);color:#14191f;" if last else "background:#fff;color:var(--lane-bus);"
    return f"""<div class="rise" style="--d:{0.4 + i * 0.3:.1f}s;flex:1;display:flex;align-items:center;justify-content:space-between;border-top:3px solid rgba(255,255,255,0.35);">
      <span style="font-family:var(--font-display);font-weight:900;font-size:50px;">{name}</span>
      <span class="pop" style="--d:{2.2 + i * 0.5 + (1.0 if last else 0):.1f}s;{chip}font-weight:800;font-size:32px;padding:12px 22px;border-radius:12px;">{date}</span></div>"""


def _quote(malay: str, english: str, where: str, d: float, size: int = 46) -> str:
    return f"""<div class="card-dark rise" style="--d:{d}s;flex:1;display:flex;flex-direction:column;justify-content:center;gap:22px;padding:34px 38px;border-left:10px solid var(--lane-moto);">
      <p style="font-family:var(--font-display);font-weight:800;font-size:{size}px;line-height:1.24;">“{malay}”</p>
      <p style="font-size:32px;line-height:1.38;color:#d5dde5;">{english}</p>
      <p style="font-size:24px;font-weight:700;color:var(--lane-moto);">{where}</p></div>"""


LIVE = {"mode": "live", "duration": 9.0}

POSTS_5 = [
    {
        "slug": "14-they-said-it-overlaps",
        "title": "They Said It “Overlaps”",
        "topic_badge": "KL–Klang BRT",
        "url_path": "/bring-back-brt",
        "page_name": "Bring Back the BRT",
        "summary": "What the federal government told Parliament on 28 November 2017 when it cancelled the KL–Klang BRT, in the Hansard’s own words, the 4 of 23 stops that “overlap”, and the ask: put the Federal Highway back on the bus lane list.",
        "check_files": ["app/bring-back-brt/page.tsx", "components/Pilot.tsx", "components/BusRoute.tsx"],
        "caption": """The federal government cancelled our bus lane because it “overlaps” with the LRT.

28 November 2017, Dewan Rakyat. A minister in the Prime Minister’s Department explains why the KL–Klang BRT is gone: it “akan bertindih” with LRT3.

So I read the Hansard. In the same answer:
• It doesn’t mean the BRT had no benefit.
• The two weren’t viable to build at the same time, “pada masa ini”. At that time.

I traced 23 of the BRT’s stops. It “overlaps” with LRT3 at 4 of them, and one of those four isn’t built yet.

LRT3 opened in June 2026. I’m glad it did. It carries a lot of people, and it goes through other neighbourhoods. But the buses on the Federal Highway are still in the same jam.

Rapid Bus already named this road. In October 2024 it planned bus lane trials on Jalan Ipoh, Jalan Cheras, Jalan Gombak and the Federal Highway. By May 2026 the first three had dates. I couldn’t find one for the Federal Highway in the articles I read on 2 January 2027. That doesn’t mean it was dropped. It means somebody should ask.

So I’m asking. One lane, rush hour, six months. Cars do lose a lane, so time both sides. If it doesn’t work, take it out.

Put the Federal Highway back on the list.

Film, Hansard and every source: kakilima-my.vercel.app/bring-back-brt
3D scenes are my concept, not an official plan. English translations of the Hansard are mine.

#KakiLima #FederalHighway #BRT #KLKlangBRT #ShahAlam #Klang #RapidKL #LRT3 #PublicTransportMY""",
        "linkedin": """In 2017, the federal government cancelled a bus lane for the Federal Highway because it “overlaps” with a train line.

I went and read the Hansard.

On 28 November 2017, a minister in the Prime Minister’s Department told the Dewan Rakyat that the KL to Klang BRT would overlap (“akan bertindih”) with LRT3. The same answer also said:

→ This didn’t mean the BRT had no benefit.
→ The two projects weren’t viable to build together “pada masa ini”, at that time.

I traced 23 of the planned stops. Four of them are shared with LRT3, and one of those isn’t built yet.

To be fair, the government’s case was that LRT3 would have the bigger impact. It opened in June 2026, and I’m glad it’s here. But it serves other neighbourhoods, and the buses on the Federal Highway still sit in the same traffic as everyone else.

There’s a smaller step available. In October 2024, Rapid Bus said it planned bus lane trials on four roads: Jalan Ipoh, Jalan Cheras, Jalan Gombak and the Federal Highway. By May 2026, the first three had dates. I found no date for the fourth in the articles I read on 2 January 2027. That doesn’t mean it was dropped, only that I couldn’t find one.

So here’s what I’d ask for: one lane, rush hour only, for six months. Time the buses and time the cars, because drivers do give something up. If it doesn’t work, take it out.

Put the Federal Highway back on the list.

If you work in transport or planning: what would have to be true for this trial to happen?

The film, the Hansard and every source are here: https://kakilima-my.vercel.app/bring-back-brt

A personal project. The 3D scenes are my own concept, not an official plan, and the Hansard translations are mine.

#PublicTransport #UrbanPlanning #Malaysia #KlangValley""",
        "sources": [
            ("Hansard, Dewan Rakyat, 28 November 2017, pages 5–7", "The federal government’s full answer on the KL–Klang BRT, in Malay (unrevised copy). https://cljlaw.com/files/hansard/DR/pdf/DR-28112017.pdf"),
            ("Wikipedia, BRT Federal Line", "The stops, traced by me. 23 found; the transport minister said 25. https://en.wikipedia.org/wiki/BRT_Federal_Line"),
            ("The Star, 22 October 2024", "Rapid Bus plans bus lane trials on four more roads. https://www.thestar.com.my/metro/metro-news/2024/10/22/kuala-lumpur-bus-lanes-a-success-to-be-expanded"),
            ("The Star, 22 May 2026", "Dates for Jalan Ipoh, Jalan Cheras and Jalan Gombak. https://www.thestar.com.my/metro/metro-news/2026/05/22/three-new-bus-lanes-for-kl-city"),
            ("The Star, 28 June 2026", "LRT3 opens as the Shah Alam Line. https://www.thestar.com.my/news/nation/2026/06/28/anwar-launches-rm1663bil-lrt3-shah-alam-line"),
        ],
        "slides": [
            {
                "name": "01-cover-overlaps",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "KL–Klang BRT",
                "alt": "Cover: the federal government cancelled our bus lane because it “overlaps” with the LRT. Below, a moving 3D scene of the Federal Highway jammed in both directions.",
                "video": {"mode": "clip", "src": "public/video/federal-highway-wide.mp4", "speed": 0.8, "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div class="road-sign-yellow">
                    <h1 class="h-hero">The federal gov cancelled our bus lane because it “overlaps”.</h1>
                    <p style="margin-top:16px;font-size:27px;font-weight:700;line-height:1.35;">Their word, not mine. I read the Hansard.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #fff;">
                    <img src="/public/video/federal-highway-wide.webp" alt="" />
                    <div class="img-caption-bar">The Federal Highway today, in 3D. My own model, not official.</div>
                  </div>
                """,
            },
            {
                "name": "02-the-hansard",
                "theme": "t-asphalt",
                "lockup": "Parliament, 28 Nov 2017",
                "pill": "From the Hansard",
                "alt": "Hansard quote from a minister in the Prime Minister’s Department: “cadangan projek BRT ini akan bertindih dengan cadangan projek LRT 3.” In English: this proposed BRT will overlap with the proposed LRT3.",
                "video": LIVE,
                "html": f"""
                  <h2 class="h-xl">What the federal government told Parliament</h2>
                  {_quote('cadangan projek BRT ini akan <mark class="sweep" style="--d:2.2s">bertindih</mark> dengan cadangan projek LRT 3.', "“This proposed BRT will <strong>overlap</strong> with the proposed LRT3.”", "Minister in the Prime Minister’s Department · Hansard, page 6", 0.5, 64)}
                  <p class="lead rise" style="--d:4s;">So the KL–Klang BRT was gone. 34 km, its own lane, KL to Klang in 40 minutes. That was the plan.</p>
                """,
            },
            {
                "name": "03-the-same-answer",
                "theme": "t-asphalt",
                "lockup": "Same Answer, Next Lines",
                "pill": "From the Hansard",
                "alt": "Two more Hansard quotes. One says the cancellation does not mean the KL–Klang BRT had no benefit. The other says: at first we felt we wanted to build this BRT.",
                "video": {"mode": "live", "duration": 10.0},
                "html": f"""
                  <h2 class="h-xl">Then they said it <span class="accent-yellow">wasn’t useless</span></h2>
                  {_quote('ini <mark class="sweep" style="--d:2s">tidak bermakna</mark> cadangan projek BRT Kuala Lumpur-Klang tidak memberi manfaat.', "“This <strong>doesn’t mean</strong> the proposed KL–Klang BRT has no benefit.”", "Hansard, page 6", 0.4)}
                  {_quote('Mula-mula kita merasa <mark class="sweep" style="--d:5s">hendak membina</mark> BRT ini.', "“At first we felt we <strong>wanted to build</strong> this BRT.”", "Hansard, page 7", 3.4)}
                """,
            },
            {
                "name": "04-four-of-23",
                "theme": "t-white",
                "lockup": "The “Overlap”",
                "pill": "4 of 23 stops",
                "alt": "The cancelled BRT’s 23 traced stops appear one by one. Four turn yellow because LRT3 shares them: Stadium Shah Alam, SIRIM, UiTM and Klang.",
                "video": {"mode": "live", "duration": 10.0},
                "html": f"""
                  <div>
                    <h2 class="h-xl">It “overlaps” at <span class="accent-blue">4 of 23 stops</span></h2>
                    <p class="copy muted" style="margin-top:10px;">I traced 23 stops. The transport minister said 25, so a couple may be missing. SIRIM on LRT3 isn’t built yet.</p>
                  </div>
                  <div class="grid-3" style="flex:1;">
                    {_stops("CITY LOOP", ["Pasar Seni", "Dayabumi", "Sultan Sulaiman", "Jalan Travers", "KL Sentral", "Bangsar", "Mid Valley"], 0)}
                    {_stops("DOWN THE HIGHWAY", ["Universiti", "Jalan Gasing", "Taman Jaya", "Asia Jaya", "Seksyen 51", "Seri Setia", "Setia Jaya", "Subang Jaya"], 7)}
                    {_stops("SHAH ALAM, KLANG", ["Batu Tiga", "Stadium*", "Shah Alam", "SIRIM*", "UiTM*", "Seksyen 7", "Berkeley", "Klang*"], 15, True)}
                  </div>
                """,
            },
            {
                "name": "05-at-that-time",
                "theme": "t-yellow",
                "lockup": "Read The Small Print",
                "pill": "“Pada masa ini”",
                "alt": "Hansard quote: the two projects were not viable to build at the same time, “pada masa ini”, meaning at that time. Below: 2017, LRT3 being built. June 2026, LRT3 open.",
                "video": LIVE,
                "html": f"""
                  <h2 class="h-xl">The reason had an expiry date</h2>
                  {_quote('tidak viable untuk dibangunkan serentak <mark class="sweep" style="--d:2s">pada masa ini</mark>', "“Not viable to be developed at the same time, <strong>at this time</strong>.”", "Hansard, page 6", 0.4, 60)}
                  <div class="grid-2" style="gap:18px;">
                    <div class="card-white rise" style="--d:3.6s;padding:28px;"><div style="font-family:var(--font-display);font-weight:900;font-size:60px;">2017</div><p class="lead">Can’t build both at once.</p></div>
                    <div class="card-blue rise" style="--d:4.6s;padding:28px;"><div style="font-family:var(--font-display);font-weight:900;font-size:60px;">June 2026</div><p class="lead">LRT3 is open. That’s done.</p></div>
                  </div>
                """,
            },
            {
                "name": "06-to-be-fair",
                "theme": "t-green",
                "lockup": "To Be Fair",
                "pill": "The Other Side",
                "alt": "Three fair points: the government said LRT3 would have the bigger impact; LRT3 is open and serves other neighbourhoods; and a bus lane takes a lane from cars at rush hour.",
                "video": LIVE,
                "html": """
                  <h2 class="h-xl">To be fair to them</h2>
                  <div class="card-white rise" style="--d:.4s;flex:1;display:flex;flex-direction:column;justify-content:center;padding:28px 36px;"><h3 class="h-lg">Their case was the bigger impact</h3><p style="margin-top:14px;font-size:32px;line-height:1.35;font-weight:500;">They said LRT3 would do more than the BRT, so they picked the train.</p></div>
                  <div class="card-white rise" style="--d:1.9s;flex:1;display:flex;flex-direction:column;justify-content:center;padding:28px 36px;"><h3 class="h-lg">I’m glad LRT3 is here</h3><p style="margin-top:14px;font-size:32px;line-height:1.35;font-weight:500;">It goes through other neighbourhoods. The buses on this highway are still in the jam.</p></div>
                  <div class="card-white rise" style="--d:3.4s;flex:1;display:flex;flex-direction:column;justify-content:center;padding:28px 36px;"><h3 class="h-lg">Cars lose a lane at rush hour</h3><p style="margin-top:14px;font-size:32px;line-height:1.35;font-weight:500;">That’s real. So time the buses and the cars, and publish both.</p></div>
                """,
            },
            {
                "name": "07-the-list",
                "theme": "t-blue",
                "lockup": "Bus Lane Plans",
                "pill": "As of May 2026",
                "alt": "Four roads Rapid Bus named in October 2024. Jalan Ipoh and Jalan Cheras due late 2026, Jalan Gombak due late 2027, Federal Highway no date found.",
                "video": LIVE,
                "html": f"""
                  <div><h2 class="h-xl">Rapid Bus named four roads. Guess which one has no date.</h2></div>
                  <div style="flex:1;display:flex;flex-direction:column;">
                    {_road("Jalan Ipoh", "due late 2026", 0)}{_road("Jalan Cheras", "due late 2026", 1)}{_road("Jalan Gombak", "due late 2027", 2)}{_road("Federal Highway", "no date found", 3)}
                  </div>
                  <div class="source-box" style="margin-top:0;font-size:21px;">The Star, 22 October 2024 and 22 May 2026. “No date found” means the articles read on 2 January 2027 gave none. It doesn’t mean the lane was dropped.</div>
                """,
            },
            {
                "name": "08-the-ask",
                "theme": "t-yellow",
                "lockup": "The Ask",
                "pill": "One Lane, Six Months",
                "alt": "Put the Federal Highway back on the list. One lane, rush hour, six months. Below, a 3D concept film of buses passing the jam in their own blue lane. My concept, not an official plan.",
                "video": {"mode": "clip", "src": "public/video/federal-highway-loop.mp4", "speed": 0.8, "duration": 10.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-hero">Put the Federal Highway back on the list.</h2>
                    <p style="margin-top:16px;font-size:30px;font-weight:700;line-height:1.35;">One lane. Rush hour. Six months. If it doesn’t work, take it out.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/federal-highway.webp" alt="" />
                    <span class="year-pill y-blue">My concept, not an official plan</span>
                  </div>
                """,
            },
            {
                **make_reference_slide(
                    "KL–Klang BRT",
                    [
                        ("Hansard, Dewan Rakyat, 28 November 2017", "Pages 5–7, the full answer in Malay, unrevised copy. English translations are mine."),
                        ("Wikipedia, BRT Federal Line", "The 23 stops I traced, and the LRT3 stops they share."),
                        ("The Edge, January 2017", "34 km, and 40 minutes from KL to Klang, in the original plan."),
                        ("The Star, 22 October 2024", "Rapid Bus plans bus lane trials on four more roads."),
                        ("The Star, 22 May 2026", "Dates for Jalan Ipoh, Jalan Cheras and Jalan Gombak."),
                        ("The Star, 28 June 2026", "LRT3 opens as the Shah Alam Line."),
                    ],
                    "Every link is on kakilima-my.vercel.app/bring-back-brt. The 3D scenes are my concept, not an official plan.",
                ),
                "video": LIVE,
            },
            {
                **make_visit_slide(
                    "Bring Back the BRT",
                    "/bring-back-brt",
                    "Watch the 77-second film. Read the Hansard.",
                    "Then walk through a bus stop in the middle of the highway, in 3D. My concept, not an official plan.",
                    [
                        ("/public/img/federal-highway.webp", "The Film", "77 seconds, with music"),
                        ("/public/img/brt.webp", "Inside a BRT Stop", "Three ways in, in 3D"),
                    ],
                    flap_text="BACK ON LIST",
                ),
                "video": {"mode": "live", "duration": 7.0},
            },
            make_promo_slide(),
        ],
    },
]
