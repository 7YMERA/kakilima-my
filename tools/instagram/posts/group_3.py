"""Topic Posts 08–10:
  08: Stack the Cars (PPRs & Shop Lots) — Multi-Angle Drone Showcase Pan
  09: Courtyard Flats — Showcase Video Preview + Malaysian Studies
  10: Land Use & Shade — Side-by-Side Moving "Use the Shade We Already Built" + Station Cities + Highway Rule
"""

from helpers import ae, make_promo_slide, make_reference_slide, make_visit_slide

POSTS_3 = [
    # =========================================================================
    # POST 08: STACK THE CARS (PPRs & SHOP LOTS — DRONE SHOWCASE)
    # =========================================================================
    {
        "slug": "08-stack-the-cars-ppr-and-shoplots",
        "title": "Stack the Cars: Giving PPR & Shop Lot Ground Back to People",
        "topic_badge": "Stack the Cars",
        "url_path": "/jalan-kita#flats",
        "page_name": "Jalan Kita — Flats & Shop Lots",
        "summary": "Multi-angle drone showcase panning across PPRs & Malaysian shop lots (2026 vs 2036), why DBKL's RM30M garages sit half-empty (RM60/mo vs RM124 rent — The Star May 2026 & KPKT), Singapore HDB roof gardens (Eco-Business), 6 Fair Rules, and a 4-step weekend shop-lot trial.",
        "check_files": ["content/plan.ts", "app/worth-it/page.tsx"],
        "caption": """Same flats. Same shops. Same cars — just stacked off the ground where kids play and people eat. 🏢🌳⚽

Sweep across Malaysian PPRs and shop lots from above and almost every inch of ground is swallowed by double-parked cars.

Why do DBKL’s RM30 million stacked PPR car parks still sit half-empty?
• PPR rent starts at RM124/month (KPKT). Charging RM60/month for the first parking bay feels like paying HALF your rent again (The Star, May 2026) — and anyone behind on rent or missing one document gets blocked!
• At one PPR, dropping the fee to RM45 immediately boosted demand enough to open another floor.
• Fix the rules FIRST: include 1 bay in the rent, plate-linked barrier (no forms), keep your bay on small rent-arrears instalments, and THEN close the ground with bollards, playgrounds, futsal, wakafs & a clear bomba/OKU lane. Top the garage with a roof garden (like Singapore HDB car parks since 2009 — Eco-Business).

And for Malaysian shop lots (like Seri Iskandar):
• Build one solar-roofed stacked car park at the edge FIRST.
• Trial closing ONE street on weekends with movable planters & outdoor dining tables, count the customers honestly, and only THEN make it permanent (back lanes stay open for vans; OKU bays stay right beside shops).

Visit Jalan Kita at kakilima-my.vercel.app/jalan-kita#flats for more.

#KakiLima #JalanKita #PPR #ShopLotsMY #StackTheCars #MalaysianHousing #WalkableMalaysia #UrbanismMY #SeriIskandar""",
        "sources": [
            ("The Star (May 2026)", "RM60/mo PPR bays skipped; drop to RM45 boosted demand; ~RM30M DBKL stacked car parks."),
            ("KPKT (Housing Ministry)", "PPR monthly public housing rent starts at RM124/month."),
            ("Eco-Business", "Singapore HDB public housing car parks designed with rooftop gardens since 2009."),
            ("EdgeProp Malaysia", "2 bays per 1,000 sq ft makes surface parking nearly 70% as big as usable shop floor."),
            ("Yoshimura et al. (Cities 2022)", "Spanish bank-card study: walkable streets lift café & restaurant sales."),
        ],
        "slides": [
            {
                "name": "01-drone-showcase-cover",
                "theme": "t-asphalt",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Drone Showcase",
                "alt": "Multi-angle drone-style showcase video panning smoothly across 2026 and 2036 PPR flats and Malaysian shop lots, showing stacked parking with roof gardens and walkable plazas.",
                "video": {
                    "mode": "drone_showcase",
                    "images": [
                        "public/img/flats-2026.webp",
                        "public/img/flats-2036.webp",
                        "public/img/shops-2026.webp",
                        "public/img/shops-2036.webp",
                    ],
                    "duration": 12.0,
                    "slot": ".vslot",
                },
                "html": f"""
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 08 · Multi-Angle Drone Showcase {ae("1f3e2", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">Stack the cars.<br /><span class="accent-yellow">Give the ground back.</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      Same PPRs, same shop lots, same cars — swept from above to show what happens when parking goes into one building instead of every courtyard.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid var(--lane-moto);">
                    <img src="/public/img/flats-2036.webp" alt="Aerial view of PPR flats with stacked parking roof garden and futsal" />
                    <span class="year-pill y36">DRONE SHOWCASE · PPRS &amp; SHOP LOTS</span>
                    <div class="img-caption-bar">Zero homes or shops knocked down. Reclaim the gravel lot &amp; double-parked rows.</div>
                  </div>
                """,
            },
            {
                "name": "02-ppr-flats-moving",
                "theme": "t-white",
                "lockup": "PPRs & Condos",
                "pill": "2026 → 2036 Motion",
                "alt": "Side-by-side moving showcase of 2026 gravel car lot outside Malaysian flats vs 2036 stacked parking building with rooftop garden, futsal court, playground, and shaded paths.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 8.5,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/flats-2026.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/flats-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div>
                    <h2 class="h-lg">PPR flats: <span class="accent-blue">one building + roof garden</span></h2>
                    <p class="copy muted" style="margin-top:6px;">Singapore HDB car parks have put green gardens on the roof since 2009 (Eco-Business) — same tropical climate, zero wasted tarmac.</p>
                  </div>
                  <div class="ba-pair" style="flex:1;">
                    <div class="ba-card vslot-a"><img src="/public/img/flats-2026.webp" alt="2026 gravel parking lot outside PPR blocks" /><span class="year-pill">2026 · GRAVEL LOT</span></div>
                    <div class="ba-card vslot-b"><img src="/public/img/flats-2036.webp" alt="2036 stacked garage with rooftop park and futsal" /><span class="year-pill y36">2036 · PARK + ROOF</span></div>
                  </div>
                  <div class="card-sunk" style="padding:20px 26px;">
                    <ul class="bullet-list" style="gap:10px;">
                      <li><span class="dot dot-bus"></span><span><strong>One stacked garage</strong> with lifts, enough bays for real car counts, and a green roof park on top.</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>Playground, futsal, wakafs &amp; shaded walks</strong> straight to the bus stop — plus a clear bomba &amp; OKU lane.</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "03-why-ppr-garages-empty",
                "theme": "t-asphalt",
                "lockup": "Real Reporting",
                "pill": "The Star (May 2026)",
                "alt": "Data slide explaining why DBKL's RM30M PPR car parks sit half-empty: RM60/mo fee vs RM124/mo rent (KPKT), RM45 trial boosting demand, plus 6 fair rules to fix it.",
                "html": """
                  <div>
                    <div class="study-chip"><b>REAL REPORTING</b> · The Star (May 2026) &amp; KPKT</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Why DBKL’s RM30M garages <span class="accent-yellow">sit half-empty</span></h2>
                  </div>
                  <div class="grid-3">
                    <div class="card-white" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:44px;color:var(--lane-bus);line-height:1;">RM124</div>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Monthly PPR rent starts at RM124 (KPKT).</p>
                    </div>
                    <div class="card-yellow" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:44px;line-height:1;">RM60</div>
                      <p style="margin-top:6px;font-size:18px;font-weight:700;line-height:1.35;">First bay fee = <strong>half your rent again!</strong> Missing 1 doc resets forms.</p>
                    </div>
                    <div class="card-green" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:44px;line-height:1;">RM45</div>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Dropping to RM45 at 1 PPR raised demand enough to open a floor.</p>
                    </div>
                  </div>
                  <div class="road-sign" style="flex:1;padding:24px 30px;display:flex;flex-direction:column;justify-content:center;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:26px;color:var(--lane-moto);">MAKE THE RULES FAIR FIRST — THEN CLOSE THE GROUND</div>
                    <ul class="bullet-list" style="margin-top:12px;gap:10px;">
                      <li style="font-size:20px;"><span class="dot dot-moto"></span><span><strong>Include 1 bay in rent</strong> for every car-owning unit; plate-linked barrier, zero forms.</span></li>
                      <li style="font-size:20px;"><span class="dot dot-moto"></span><span><strong>Behind on rent?</strong> Keep your bay while repaying in small instalments.</span></li>
                      <li style="font-size:20px;"><span class="dot dot-moto"></span><span><strong>Day 1 it opens, plant the ground:</strong> kerbs &amp; bollards replace gravel; tow abandoned wrecks first; 2nd/3rd cars pay full rate.</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "04-shoplots-moving",
                "theme": "t-sky-pale",
                "lockup": "Malaysian Shop Lots",
                "pill": "Seri Iskandar View",
                "alt": "Side-by-side moving showcase of Malaysian shop lots choked with double-parked cars vs edge solar parking garage and shaded walkable dining rows.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 8.5,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/shops-2026.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/shops-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div>
                    <h2 class="h-lg">Shop lots: practical below, <span class="accent-blue">all tar from above</span></h2>
                    <p class="copy" style="margin-top:6px;">Current rules require 2 bays per 1,000 sq ft (~70% as big as the shop — EdgeProp). Move cars to one solar-roofed edge building:</p>
                  </div>
                  <div class="ba-pair" style="flex:1;">
                    <div class="ba-card vslot-a"><img src="/public/img/shops-2026.webp" alt="2026 double-parked shop lots" /><span class="year-pill">2026 · DOUBLE-PARKED</span></div>
                    <div class="ba-card vslot-b"><img src="/public/img/shops-2036.webp" alt="2036 walkable shaded shop lots" /><span class="year-pill y36">2036 · WALKABLE ROWS</span></div>
                  </div>
                  <div class="card-white" style="padding:20px 26px;">
                    <ul class="bullet-list" style="gap:10px;">
                      <li><span class="dot dot-bus"></span><span><strong>One stacked car park at the edge</strong> topped with solar panels — keep every shop lot intact.</span></li>
                      <li><span class="dot dot-bike"></span><span><strong>Back lanes stay open for delivery vans</strong>; OKU bays stay right beside shops; bus stop &amp; raised crossing out front.</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "05-weekend-trial-rollout",
                "theme": "t-yellow",
                "lockup": "Zero-Shock Rollout",
                "pill": "4-Step Trial",
                "alt": "Four-step rollout plan for shop owners: build stacked edge parking first, close one street on weekends, count real customers, then make it permanent.",
                "html": """
                  <div>
                    <h2 class="h-xl">Don’t shock shop owners.<br />Prove it on weekends first.</h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">Tenants have rent to pay — earn trust with real receipts before pouring concrete:</p>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:14px;flex:1;">
                    <div class="card-white" style="padding:18px 24px;border-left:8px solid var(--lane-bus);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:26px;">1. Build the stacked edge car park FIRST</h3>
                      <p style="font-size:20px;margin-top:4px;">Never remove street bays before drivers have a clean, shaded 2-minute walk with clear signage.</p>
                    </div>
                    <div class="card-white" style="padding:18px 24px;border-left:8px solid var(--lane-bike);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:26px;">2. Close ONE street on weekends only</h3>
                      <p style="font-size:20px;margin-top:4px;">Use movable planters, tables, umbrellas &amp; lights. Keep OKU bays &amp; back-lane deliveries open.</p>
                    </div>
                    <div class="card-white" style="padding:18px 24px;border-left:8px solid #14191f;flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:26px;">3. Count footfall &amp; ask every tenant</h3>
                      <p style="font-size:20px;margin-top:4px;">A Spanish card study (Yoshimura et al., 2022) found walkable streets boost café &amp; restaurant sales.</p>
                    </div>
                    <div class="card-dark" style="padding:18px 24px;border-left:8px solid var(--lane-moto);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:26px;color:var(--lane-moto);">4. Only THEN plant mature trees &amp; make permanent</h3>
                      <p style="font-size:20px;margin-top:4px;color:#dbe4ee;">Add playgrounds, stalls &amp; a raised zebra straight to the bus stop.</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Stack the Cars",
                [
                    ("The Star (May 2026)", "DBKL ~RM30M PPR car parks half-empty at RM60/mo; dropping to RM45 boosted uptake."),
                    ("KPKT (Housing Ministry)", "PPR public housing monthly rent starts at RM124/month."),
                    ("Eco-Business", "Singapore HDB public housing car parks built with green rooftop gardens since 2009."),
                    ("EdgeProp Malaysia", "2 parking bays per 1,000 sq ft rule makes parking ~70% as big as usable shop floor."),
                    ("Yoshimura et al. (Cities 2022)", "Spain bank-card data study: pedestrianised streets tend to lift café & restaurant sales."),
                ],
            ),
            make_visit_slide(
                "Jalan Kita — Flats & Shop Lots",
                "/jalan-kita#flats",
                "Same homes, same shops — better ground.",
                "Toggle 2026 vs 2036 across PPR flats and Malaysian shop lots, and read the full fair-parking rules on the site.",
                [
                    ("/public/img/flats-2036.webp", "PPRs & Condos", "Stacked garage + roof garden"),
                    ("/public/img/shops-2036.webp", "Malaysian Shop Lots", "Solar edge garage + dining rows"),
                ],
                flap_text="STACK THE CARS",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 09: COURTYARD FLATS (SHOWCASE VIDEO PREVIEW)
    # =========================================================================
    {
        "slug": "09-courtyard-flats",
        "title": "Courtyard Flats: Every Kitchen Should Look Onto a Garden",
        "topic_badge": "Courtyard Flats",
        "url_path": "/courtyard-flats",
        "page_name": "Courtyard Flats",
        "summary": "Smooth showcase video preview of a 5-storey Malaysian courtyard block rising around a playground, Taylor's Univ. (2022) KL PPR play study, Archnet-IJAR tropical thermal study, Sarawak Building By-Laws Sec. 182 (12 m), 4 Honest Catches, and credit to @mossfieldnotes & Alicia Pederson.",
        "check_files": ["app/courtyard-flats/page.tsx", "content/plan.ts"],
        "caption": """Every kitchen should look onto a garden — not a gravel car park. 🏢🌳⚽

No existing home gets knocked down — this is an idea for the NEW affordable flats and PPRs Malaysia hasn’t built yet near transit stations.

Watch the 3D showcase video on Slide 01, then swipe for the Malaysian research behind it:
• Taylor’s University (2022, JESTEC) studied children living in an 18-storey KL PPR: kids played significantly more actively in shared outdoor spaces close to home where adults could keep an eye on them.
• Archnet-IJAR simulated Malaysian courtyards for tropical heat: a partly enclosed, shaded courtyard performed best for daylight and cross-ventilation.
• Sarawak Building By-Laws (Section 182) allow a single staircase up to 12 m top-floor height (~5 storeys) — unlocking bright dual-aspect family flats wrapped around a garden, with kaki lima ground shops, a raised crossing & bus stop out front, and lifts at every entry!

Honest catches included on Slide 04: fewer homes than an 18-storey tower, extra lift costs per entry, courtyard acoustics, and bomba/parking must open day one.

Inspired by @mossfieldnotes & Alicia Pederson’s Courtyard Urbanist — adapted here for Malaysian heat, monsoon rain, kaki lima & lifts.

Visit Courtyard Flats at kakilima-my.vercel.app/courtyard-flats to scrub the full 3D showcase!

#KakiLima #CourtyardFlats #MalaysianHousing #AffordableHousingMY #PPR #ArchitectureMY #UrbanDesign #FamilyFriendlyCities""",
        "sources": [
            ("Taylor's Univ. (2022, JESTEC)", "KL 18-storey PPR study: children play more actively in shared spaces visible to nearby adults."),
            ("Archnet-IJAR (Emerald)", "Malaysian thermal simulation: partly enclosed shaded courtyards perform best for airflow & light."),
            ("Sarawak Building By-Laws Sec. 182", "Permits single-staircase residential buildings up to 12 m top-floor height (~5 storeys)."),
            ("@mossfieldnotes & Alicia Pederson", "Original Courtyard Urbanist concept adapted here for Malaysian rain, heat, kaki lima & lifts."),
        ],
        "slides": [
            {
                "name": "01-courtyard-showcase-video",
                "theme": "t-sky",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Showcase Video",
                "alt": "Smooth 3D showcase preview video of a five-storey Malaysian courtyard flat block rising around a central playground, with kaki lima ground shops, bus stop, and stacked parking beside it.",
                "video": {"mode": "clip", "src": "public/video/courtyard-tall.mp4", "speed": 2.1, "duration": 12.5, "slot": ".vslot"},
                "html": """
                  <div class="road-sign" style="padding:26px 32px;">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:8px;">
                      Post 09 · Future Malaysian Housing · Video Preview
                    </div>
                    <h1 class="h-lg" style="color:#fff;font-size:52px;">Every kitchen should <span class="accent-yellow">look onto a garden.</span></h1>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/courtyard.webp" alt="Five-storey Malaysian courtyard flats wrapped around a central garden" />
                    <span class="year-pill y36">3D SHOWCASE · NEW AFFORDABLE FLATS</span>
                    <div class="img-caption-bar">No home knocked down — designed for new PPRs &amp; family flats near stations.</div>
                  </div>
                """,
            },
            {
                "name": "02-malaysian-studies",
                "theme": "t-sky-pale",
                "lockup": "Malaysian Research",
                "pill": "2 Local Studies",
                "alt": "Two Malaysian studies backing courtyard flats: Taylor's University (2022) KL 18-storey PPR play study and Archnet-IJAR tropical courtyard light and airflow simulation.",
                "html": """
                  <div>
                    <div class="study-chip"><b>MALAYSIAN STUDIES</b> · Taylor’s Univ. (2022) &amp; Archnet-IJAR</div>
                    <h2 class="h-xl" style="margin-top:12px;">Why wrapping flats around a garden <span class="accent-blue">works here</span></h2>
                  </div>
                  <div class="card-white" style="padding:26px 28px;border:3px solid #14191f;flex:1;display:flex;flex-direction:column;justify-content:center;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-bus);">STUDY 1 · TAYLOR’S UNIVERSITY (2022, JESTEC)</div>
                    <h3 style="font-size:33px;margin-top:8px;">Kids play more where adults can see them</h3>
                    <p style="margin-top:10px;font-size:22px;line-height:1.42;">
                      Observing children at an <strong>18-storey PPR in Kuala Lumpur</strong>, researchers found kids were far more active in shared outdoor spaces close to home with adults nearby. A garden outside the kitchen window means parents don’t have to lock kids indoors.
                    </p>
                  </div>
                  <div class="card-white" style="padding:26px 28px;border:3px solid #14191f;flex:1;display:flex;flex-direction:column;justify-content:center;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-bike);">STUDY 2 · ARCHNET-IJAR (TROPICAL HEAT STUDY)</div>
                    <h3 style="font-size:33px;margin-top:8px;">Shaded courtyards beat Malaysian heat</h3>
                    <p style="margin-top:10px;font-size:22px;line-height:1.42;">
                      In Malaysian thermal simulations, a <strong>partly enclosed courtyard with shading</strong> did best for natural cross-ventilation and daylight. (Honest note: nobody has built &amp; tested a full 5-storey pilot block yet — let’s try one!)
                    </p>
                  </div>
                """,
            },
            {
                "name": "03-malaysian-by-laws",
                "theme": "t-white",
                "lockup": "Building Code",
                "pill": "Sarawak Sec. 182",
                "alt": "Animated slow-pan render of courtyard flats explaining Sarawak Building By-Laws Section 182 permitting single-staircase blocks up to 12 m (~5 storeys), adapted with kaki lima shops, lifts, and bomba gap.",
                "video": {"mode": "pan", "src": "public/img/courtyard.webp", "pan": "zoom_lr", "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <div class="study-chip"><b>BUILDING CODE</b> · Sarawak Building By-Laws, Sec. 182</div>
                    <h2 class="h-lg" style="margin-top:12px;">Can we legally build <span class="accent-blue">5-storey courtyards</span> here?</h2>
                  </div>
                  <div class="img-frame vslot" style="height:385px;border:4px solid #14191f;">
                    <img src="/public/img/courtyard.webp" alt="5-storey courtyard block with kaki lima shops and bus stop" />
                    <span class="year-pill y36">≤ 12 M (~5 STOREYS) · SINGLE STAIR + LIFT</span>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-sunk" style="padding:20px 22px;">
                      <h3 style="font-size:25px;color:var(--lane-bus);">What Sec. 182 allows</h3>
                      <p style="margin-top:6px;font-size:19px;line-height:1.38;">Single staircase up to <strong>12 m top-floor height (~5 storeys)</strong> with fire rules on top — giving bright cross-ventilated units without dark corridors. (Check each state’s UBBL!)</p>
                    </div>
                    <div class="card-sunk" style="padding:20px 22px;">
                      <h3 style="font-size:25px;color:var(--lane-bike);">Adapted for Malaysia</h3>
                      <p style="margin-top:6px;font-size:19px;line-height:1.38;">Ground <strong>kaki lima</strong> shops block 4:30 p.m. rain, a raised zebra leads to the bus stop, lifts serve every entry, and an archway fits a <strong>bomba fire engine</strong>.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-four-honest-catches",
                "theme": "t-yellow",
                "lockup": "No Hidden Downsides",
                "pill": "4 Honest Catches",
                "alt": "Four honest catches of courtyard flats: fewer homes than 18-storey towers, lift maintenance cost per entry, courtyard acoustics, and opening bomba/parking on day one.",
                "html": """
                  <div>
                    <h2 class="h-xl">Every good design has catches. Here are four.</h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">A plan that promises zero downsides is hiding them:</p>
                  </div>
                  <div class="grid-2" style="flex:1;gap:16px;">
                    <div class="card-dark" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:25px;color:var(--lane-moto);">1. FEWER HOMES THAN TOWERS</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.4;color:#dbe4ee;">5 storeys hold fewer units than an 18-storey tower. Where land is scarce, build courtyards <em>beside</em> towers — not instead of them.</p>
                    </div>
                    <div class="card-dark" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:25px;color:var(--lane-moto);">2. LIFT COSTS ADD UP</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.4;color:#dbe4ee;">A lift at every small staircase costs more to install &amp; maintain than two big central lifts. Needs honest costing first.</p>
                    </div>
                    <div class="card-dark" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:25px;color:var(--lane-moto);">3. SOUND BOUNCES INSIDE</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.4;color:#dbe4ee;">Bare concrete courtyards echo. They need mature trees, soft grass/mulch ground, and agreed quiet hours.</p>
                    </div>
                    <div class="card-dark" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:25px;color:var(--lane-moto);">4. BOMBA &amp; PARKING DAY 1</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.4;color:#dbe4ee;">One archway must fit a fire engine — and stacked parking MUST open day one or cars swallow the grass in a week.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-credit-where-due",
                "theme": "t-asphalt",
                "lockup": "Credit Where Due",
                "pill": "Original Spark",
                "alt": "Dark credit slide thanking @mossfieldnotes and Alicia Pederson's Courtyard Urbanist for the original courtyard housing spark, adapted for Malaysian heat, rain, kaki lima, and lifts.",
                "html": """
                  <div class="road-sign-yellow" style="padding:32px 36px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:20px;text-transform:uppercase;">I DIDN’T INVENT THIS</div>
                    <h2 class="h-xl" style="margin-top:8px;">Inspired by @mossfieldnotes &amp; Alicia Pederson.</h2>
                    <p style="margin-top:12px;font-size:24px;font-weight:700;line-height:1.38;">
                      They explained family courtyard flats with a mum, a football, and a kitchen window. I adapted it for Malaysian rain, heat, kaki lima shops, lifts, and a bus stop out front.
                    </p>
                  </div>
                  <div class="card-glass" style="padding:26px 30px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--lane-moto);">PILOT ONE BLOCK FIRST</div>
                    <p style="font-size:22px;line-height:1.42;color:#e6eef7;">
                      Before changing national housing policy, build <strong>one real Malaysian courtyard pilot</strong> near a station, measure indoor temperatures, lift upkeep &amp; resident happiness — then publish the results openly!
                    </p>
                  </div>
                """,
            },
            make_reference_slide(
                "Courtyard Flats",
                [
                    ("Taylor's Univ. (2022, JESTEC)", "THINK SPACE study of an 18-storey KL PPR: children play more actively in visible shared spaces."),
                    ("Archnet-IJAR (Emerald)", "DOI 10.1108/ARCH-12-2021-0354: Malaysian thermal study of partly enclosed shaded courtyards."),
                    ("Sarawak Building By-Laws", "Section 182: single-staircase residential buildings permitted up to 12 m (~5 storeys)."),
                    ("Credit & Inspiration", "@mossfieldnotes & Alicia Pederson (Courtyard Urbanist)."),
                ],
            ),
            make_visit_slide(
                "Courtyard Flats",
                "/courtyard-flats",
                "Watch the 3D Malaysian courtyard block go up step by step.",
                "Scrub the full architectural walkthrough, read every study, and inspect all four honest catches on the site.",
                [
                    ("/public/img/courtyard.webp", "Courtyard Walkthrough", "5 storeys around a shared garden"),
                    ("/public/img/flats-2036.webp", "Existing PPRs", "Stack cars & reclaim grounds"),
                ],
                flap_text="COURTYARD  3D ",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 10: LAND USE — USE THE SHADE WE ALREADY BUILT (SIDE-BY-SIDE MOVING!)
    # =========================================================================
    {
        "slug": "10-land-use-shade-and-station-cities",
        "title": "Use the Shade We Already Built: Station Cities, Under-LRT & Highways",
        "topic_badge": "Land Use & Shade",
        "url_path": "/jalan-kita#beams",
        "page_name": "Jalan Kita — Wasted Shade",
        "summary": "Side-by-side MOVING showcase of 'Use the shade we already built' (under-LRT walkway + under-DASH river park), Goal 2 Station Cities (800 m shaded walk), 4 real cities (Xiamen 7.6 km, KLCC–BB 1.17 km, Miami The Underline, Penang Jelutong), Toronto The Bentway, and the Highway Transit Rule (Perth Mandurah Line + Ng Sze Han).",
        "check_files": ["content/plan.ts", "content/ideas.ts"],
        "caption": """Malaysia already built hundreds of kilometres of shade — then parked gravel cars underneath it. 🚆🚲🌳

Slide 01 puts BOTH ideas side by side in motion:
1️⃣ Hang a covered walkway & green bike lane UNDER the LRT beam — zero sun, zero rain, zero red lights (like Xiamen’s 7.6 km sky bikeway under its BRT viaduct, KL’s own 1.17 km KLCC–Bukit Bintang walk, Miami’s 10-mile The Underline, and Penang’s Jelutong LRT corridor).
2️⃣ Turn dead gravel parking UNDER elevated highways (like DASH by the Klang River) into futsal courts, seats, bike trails & stepped flood banks — just like Toronto’s The Bentway under the Gardiner Expressway.

Plus:
• Goal 2 (Station Cities): People walk up to 800 m (10 min) if it’s shaded and alive — put homes, clinics & plazas around platforms instead of baking car parks.
• The Highway Transit Rule: No new highway or toll concession without a bus lane or median railway (like Perth’s Mandurah Line down Kwinana Freeway — backing Selangor Exco Ng Sze Han’s stand against new Federal Highway tolled roads, FMT Nov 2026).

Visit Jalan Kita at kakilima-my.vercel.app/jalan-kita#beams for more!

#KakiLima #JalanKita #LandUse #UnderTheLRT #StationCity #TOD #KlangRiver #PenangLRT #CyclingMY #UrbanismMY""",
        "sources": [
            ("World Economic Forum (2017)", "Xiamen built a 7.6 km elevated cycle path directly beneath its elevated BRT viaduct."),
            ("Discover ASR", "KLCC to Pavilion Bukit Bintang 1.17 km covered elevated pedestrian walkway."),
            ("designboom (2021)", "Miami’s 10-mile The Underline linear park and trail under its elevated Metrorail."),
            ("Bernama", "Penang Jelutong coastal cycling path closed until Oct 2029 for Mutiara LRT pillars."),
            ("Wikipedia", "Toronto’s The Bentway trail under Gardiner Expressway; Perth’s Mandurah Line in Kwinana Freeway median."),
            ("FMT & CJ.my (Nov 2026)", "Selangor Exco Ng Sze Han opposed new Federal Highway tolled roads, backing BRT instead."),
        ],
        "slides": [
            {
                "name": "01-use-shade-moving-side-by-side",
                "theme": "t-asphalt",
                "lockup": "Jalan Kita · Wasted Shade",
                "pill": "Moving Side-by-Side",
                "alt": "Side-by-side moving showcase titled 'Use the shade we already built', featuring animated slow-panning views of a walkway/bikeway hung under an LRT beam and a futsal/river park under an elevated highway.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 9.0,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/beams-2036.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/under-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div>
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.06em;">Post 10 · Zero New Land Needed</div>
                    <h1 class="h-xl" style="color:#fff;margin-top:6px;">Use the shade we <span class="accent-yellow">already built</span></h1>
                    <p class="copy light-sub" style="margin-top:6px;">LRT beams &amp; elevated highways already block Malaysian sun and rain — stop wasting underneath on bare concrete &amp; gravel parking.</p>
                  </div>
                  <div class="card-white" style="padding:18px;display:grid;grid-template-columns:1.18fr 1fr;gap:18px;align-items:stretch;flex:1;">
                    <div class="ba-card vslot-a" style="border:none;">
                      <img src="/public/img/beams-2036.webp" alt="Covered walkway and green bike lane hung beneath LRT beam" />
                      <span class="year-pill y36">UNDER THE LRT</span>
                    </div>
                    <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
                      <h3 style="font-size:31px;color:var(--lane-bus);">Hang a sky walk &amp; bikeway</h3>
                      <p style="font-size:20px;line-height:1.36;">Link stations, malls &amp; offices out of heat, rain &amp; red lights — with spiral ramps &amp; wheelchair lifts.</p>
                      <div style="background:var(--sunk);padding:12px 14px;border-radius:10px;font-size:18px;font-weight:700;">Proof: Xiamen 7.6 km sky bikeway; KLCC–Bukit Bintang 1.17 km walk.</div>
                    </div>
                  </div>
                  <div class="card-white" style="padding:18px;display:grid;grid-template-columns:1.18fr 1fr;gap:18px;align-items:stretch;flex:1;">
                    <div class="ba-card vslot-b" style="border:none;">
                      <img src="/public/img/under-2036.webp" alt="Futsal courts, playground and Klang River trail under elevated highway" />
                      <span class="year-pill y36">UNDER THE HIGHWAY</span>
                    </div>
                    <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
                      <h3 style="font-size:31px;color:var(--lane-bike);">Parks &amp; river trail under DASH</h3>
                      <p style="font-size:20px;line-height:1.36;">Keep the highway standing with a bus lane on top; put futsal, seats &amp; stepped flood-safe Klang River paths below.</p>
                      <div style="background:var(--sunk);padding:12px 14px;border-radius:10px;font-size:18px;font-weight:700;">Proof: Toronto turned Gardiner parking into The Bentway.</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "02-station-cities-moving",
                "theme": "t-sky-pale",
                "lockup": "Goal 2 · Land Use",
                "pill": "800 m Walk Radius",
                "alt": "Side-by-side moving 2026 vs 2036 showcase of an elevated station surrounded by surface tarmac vs a 2036 transit-oriented neighbourhood with homes, plaza, trees, and bus bays.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 8.5,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/station-2026.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/station-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div class="shield-row">
                    <svg class="shield" viewBox="0 0 48 52"><path d="M24 2 45 13v26L24 50 3 39V13z" fill="#ffc20e" stroke="#14191f" stroke-width="3" stroke-linejoin="round"/><text x="24" y="36" text-anchor="middle" font-size="28" font-weight="900" fill="#14191f" font-family="Overpass, sans-serif">2</text></svg>
                    <h2 class="h-lg">A city around every station</h2>
                  </div>
                  <p class="lead">People ride what they can comfortably walk to. If the last <strong>800 m (10 min)</strong> is bare tarmac in 34°C heat, they’ll drive.</p>
                  <div class="ba-pair" style="flex:1;">
                    <div class="ba-card vslot-a"><img src="/public/img/station-2026.webp" alt="2026 station surrounded by hot car park" /><span class="year-pill">2026 · PARK &amp; BAKE</span></div>
                    <div class="ba-card vslot-b"><img src="/public/img/station-2036.webp" alt="2036 station surrounded by homes, shops, and bus lane" /><span class="year-pill y36">2036 · STATION CITY</span></div>
                  </div>
                  <div class="card-white" style="padding:18px 24px;">
                    <ul class="bullet-list" style="gap:8px;">
                      <li><span class="dot dot-bus"></span><span><strong>Homes, clinics &amp; shops within 800 m</strong> — build up around stations instead of paving car parks.</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>Grand tropical stations:</strong> shade roofs, heritage arches, plazas &amp; step-free bus/bike hubs at the door.</span></li>
                    </ul>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Honest Trade-Off</span>
                    <span>Station car parks shrink — more people arrive by feeder bus, bicycle, or shaded walk.</span>
                  </div>
                """,
            },
            {
                "name": "03-four-real-cities",
                "theme": "t-blue",
                "lockup": "Global & Local Proofs",
                "pill": "4 Real Cities",
                "alt": "Four real-world examples of using elevated transit shade: Xiamen 7.6 km sky bikeway (WEF), KLCC–Bukit Bintang 1.17 km walk, Miami 10-mile The Underline (designboom), and Penang Jelutong LRT pillars (Bernama).",
                "html": """
                  <div>
                    <div class="study-chip"><b>ALREADY BUILT</b> · 4 Real Cities Using Elevated Shade</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Not sci-fi. <span class="accent-yellow">It’s already working.</span></h2>
                  </div>
                  <div class="grid-2" style="flex:1;gap:16px;">
                    <div class="card-white" style="padding:22px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:44px;color:var(--lane-bike);line-height:1;">7.6 km</div>
                        <h3 style="font-size:26px;margin-top:6px;">Xiamen, China</h3>
                        <p style="margin-top:8px;font-size:19px;line-height:1.38;">Built a 7.6 km elevated cycling highway five metres up — hung directly beneath its elevated BRT line.</p>
                      </div>
                      <div style="font-size:16px;color:var(--muted);font-weight:700;">World Economic Forum (2017)</div>
                    </div>
                    <div class="card-white" style="padding:22px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:44px;color:var(--lane-bus);line-height:1;">1.17 km</div>
                        <h3 style="font-size:26px;margin-top:6px;">KLCC → Bukit Bintang</h3>
                        <p style="margin-top:8px;font-size:19px;line-height:1.38;">KL already knows how well shaded elevated walks pull people out of short car trips.</p>
                      </div>
                      <div style="font-size:16px;color:var(--muted);font-weight:700;">Discover ASR</div>
                    </div>
                    <div class="card-white" style="padding:22px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:44px;color:#14191f;line-height:1;">10 miles</div>
                        <h3 style="font-size:26px;margin-top:6px;">Miami’s The Underline</h3>
                        <p style="margin-top:8px;font-size:19px;line-height:1.38;">Turning dead concrete under Miami’s Metrorail into a 10-mile linear park, bikeway &amp; urban trail.</p>
                      </div>
                      <div style="font-size:16px;color:var(--muted);font-weight:700;">designboom (2021)</div>
                    </div>
                    <div class="card-yellow" style="padding:22px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:38px;line-height:1;">PENANG FIRST!</div>
                        <h3 style="font-size:26px;margin-top:6px;">Jelutong LRT Pillars</h3>
                        <p style="margin-top:8px;font-size:19px;font-weight:700;line-height:1.38;">Jelutong’s bike path is shut till Oct 2029 for Mutiara LRT pillars — reopen it right underneath the shaded track!</p>
                      </div>
                      <div style="font-size:16px;font-weight:800;">Bernama</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-under-highway-before-after",
                "theme": "t-white",
                "lockup": "Under The Highway",
                "pill": "DASH · Klang River",
                "alt": "Side-by-side moving showcase comparing 2026 gravel parking under DASH by the Klang River with 2036 futsal courts, playground, bike trail, and stepped flood-safe banks, plus honest engineering catches.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 8.5,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/under-2026.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/under-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div>
                    <h2 class="h-lg">Under DASH: <span class="accent-blue">gravel parking → river park</span></h2>
                    <p class="copy muted" style="margin-top:6px;">Shaded, dry, right by the Klang River in Shah Alam — and wasted on gravel cars today.</p>
                  </div>
                  <div class="ba-pair" style="flex:1;">
                    <div class="ba-card vslot-a"><img src="/public/img/under-2026.webp" alt="2026 gravel parking under highway" /><span class="year-pill">2026 · GRAVEL</span></div>
                    <div class="ba-card vslot-b"><img src="/public/img/under-2036.webp" alt="2036 futsal and Klang River park under highway" /><span class="year-pill y36">2036 · RIVER PARK</span></div>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Engineering &amp; Upkeep</span>
                    <span>Old LRT beams need load checks (some need own columns); under-highway parks need real lighting, flood drainage &amp; yearly cleaning budgets — and ground zebras stay open!</span>
                  </div>
                """,
            },
            {
                "name": "05-highway-transit-rule",
                "theme": "t-yellow",
                "lockup": "The Highway Rule",
                "pill": "No Transit, No Approval",
                "alt": "Animated pan of a highway with protected blue bus lanes and a median railway station, citing Perth's Mandurah Line and Selangor Exco Ng Sze Han opposing new tolled Federal Highway bids.",
                "video": {"mode": "pan", "src": "public/img/highway-rule.webp", "pan": "zoom_lr", "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-xl">No new highway without a bus lane or a railway.</h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">Want approval for a new highway or toll extension? Carry people on it too — or don’t get approved.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;background:#fff;">
                    <img src="/public/img/highway-rule.webp" alt="Highway with blue bus lanes and median railway station" />
                    <span class="year-pill y36">MOTION · MEDIAN RAIL + BUS LANES</span>
                  </div>
                  <div class="grid-2">
                    <div class="card-dark" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-moto);">PERTH PROVED IT</div>
                      <p style="margin-top:6px;font-size:19px;line-height:1.36;color:#dbe4ee;">Australia’s <strong>Mandurah Line</strong> runs straight down the centre median of Kwinana Freeway.</p>
                    </div>
                    <div class="card-blue" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-moto);">MATTERS RIGHT NOW</div>
                      <p style="margin-top:6px;font-size:19px;line-height:1.36;">Nov 2026: Selangor Exco <strong>Ng Sze Han</strong> opposed new Federal Highway toll bids, backing BRT instead (FMT).</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Land Use & Shade",
                [
                    ("World Economic Forum (2017)", "Xiamen 7.6 km elevated sky bikeway hung directly beneath its elevated BRT line."),
                    ("Discover ASR", "KLCC to Pavilion Bukit Bintang 1.17 km covered elevated walkway."),
                    ("designboom (2021)", "Miami’s 10-mile The Underline linear park and trail underneath elevated Metrorail."),
                    ("Bernama", "Penang Jelutong coastal cycling path closed until Oct 2029 for Mutiara LRT pillars."),
                    ("Wikipedia", "Toronto’s The Bentway under Gardiner Expressway; Perth’s Mandurah Line on Kwinana Freeway."),
                    ("FMT & CJ.my (Nov 2026)", "Selangor Exco Ng Sze Han opposed new Federal Highway tolled roads, backing BRT."),
                ],
            ),
            make_visit_slide(
                "Jalan Kita — Wasted Shade",
                "/jalan-kita#beams",
                "Stop baking in car parks. Use the shade overhead.",
                "Toggle 2026 vs 2036 under LRT beams and DASH, or build your own 36 m Malaysian street in 3D.",
                [
                    ("/public/img/beams-2036.webp", "Under the LRT", "Sky walk & green bike lane"),
                    ("/public/img/play.webp", "Build a Street (/3d/play)", "Test your 36 m street in 3D"),
                ],
                flap_text="USE THE SHADE!",
            ),
            make_promo_slide(),
        ],
    },
]
