"""Topic Posts 01–04:
  01: "Trains Lose Money." So Do Roads.
  02: Induced Demand ("One More Lane" + Dedicated Train Meme Page with Apple Emoji)
  03: Own Lanes for Buses & Motorbikes (Moving Traffic)
  04: Bring Back the KL–Klang BRT
"""

from helpers import ae, make_promo_slide, make_reference_slide, make_visit_slide

POSTS_1 = [
    # =========================================================================
    # POST 01: "TRAINS LOSE MONEY." SO DO ROADS.
    # =========================================================================
    {
        "slug": "01-trains-lose-money-so-do-roads",
        "title": "“Trains Lose Money.” So Do Roads.",
        "topic_badge": "Roads vs Trains",
        "url_path": "/why-trains",
        "page_name": "“Trains Lose Money”",
        "summary": "Budget 2027 national road upkeep receipt (RM8.2B, RM0 tickets) vs Rapid Rail 2025 (RM603M), RM592M toll freeze, RM5–6B federal road shortfall, animated 1 MRT = ~800 cars visual, and honest Q&A.",
        "check_files": ["app/why-trains/page.tsx", "src/evidence.js"],
        "caption": """“Trains lose money.” True. Now check Malaysia’s receipt for roads. 🧾🚆

Every time someone asks for better trains or buses, someone else says public transport never makes a profit and costs too much to maintain.

Now ask the exact same questions about roads:
• Budget 2027 allocates RM8.2 BILLION/year to maintain federal (RM2.5B) and state (RM5.7B) roads — and the road outside your house sells RM0 in tickets.
• The Works Ministry says federal roads actually need RM5–6B/year (double their current budget).
• Malaysia pays RM592M/year just to freeze tolls on 10 highways — nearly the entire RM603M net gap of KL’s Rapid Rail (2025).
• Even toll highways lose money: 12 of Malaysia’s 33 highway concessionaires recorded losses in 2024 (The Star).
• Meanwhile, 1 full MRT train moves 1,200 people — about 800 cars bumper-to-bumper (a 5+ km jam, since 87% of Klang Valley cars carry only the driver).

Neither roads nor trains were built to make a profit. They exist to get people to work, school, and the clinic on time.

Visit “Trains Lose Money” at kakilima-my.vercel.app/why-trains for more (full receipts & sources linked).

#KakiLima #JalanKita #WhyTrains #Malaysia #PublicTransportMY #RapidKL #MRT #KlangValley #UrbanismMY""",
        "sources": [
            ("The Star (Budget 2027)", "RM2.5B federal + RM5.7B state road upkeep allocated = RM8.2B/year."),
            ("The Edge (2025 Results)", "Rapid Rail running costs RM1.32B minus RM695M fares & RM27M other income = RM603M net."),
            ("The Star (Oct 2026)", "Works Ministry says federal roads need RM5–6B/yr — roughly double current allocation."),
            ("The Star (Dec 2025)", "RM592M/yr government bill to keep tolls frozen on 10 highways in 2026."),
            ("The Star (Feb & Nov 2025)", "RM100M/yr federal street & traffic lights; RM9.83B road tax (2022–2024); 12 of 33 toll highway firms lost money in 2024."),
            ("MRT Corp & The Star (2019)", "1,200 capacity per full 4-car Kajang Line MRT train; 87% of Klang Valley vehicles carry only the driver."),
            ("NACTO Design Guide", "Standard corridor capacity: ~1,500–2,000 people/hr per car lane vs 10,000–25,000+ on a rail line."),
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-asphalt",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Roads vs Trains",
                "alt": "Animated cover slide reading 'Trains lose money. So do roads.' with moving traffic and elevated LRT video.",
                "video": {"mode": "clip", "src": "public/video/one-more-lane-loop.mp4", "speed": 0.9, "duration": 9.0, "slot": ".vslot"},
                "html": f"""
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 01 · Receipts &amp; Real Bills {ae("1f9fe", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">“Trains lose money.”<br /><span class="accent-yellow">So do roads.</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      Every time Malaysians ask for rail, someone calls it a loss. Let’s put our national road receipt right next to KL’s train receipt.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;">
                    <img src="/public/img/one-more-lane.webp" alt="Elevated train gliding over jammed highway" />
                    <span class="year-pill y36">ANIMATED · ROADS VS TRAINS</span>
                    <div class="img-caption-bar">Neither roads nor trains were built to make a profit — only one gets called a “loss”.</div>
                  </div>
                """,
            },
            {
                "name": "02-the-two-receipts",
                "theme": "t-asphalt",
                "lockup": "The Real Bill",
                "pill": "Budget 2027 vs 2025",
                "alt": "Two serrated paper receipts comparing Budget 2027 national road upkeep (RM8.2B, RM0 ticket revenue) with Rapid Rail 2025 net cost (RM603M after RM695M fares).",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">Have you ever checked the <span class="accent-yellow">price of a road?</span></h2>
                    <p class="copy light-sub" style="margin-top:8px;">Not a race (national public roads vs one city’s trains, excluding construction) — the point is we subsidise both.</p>
                  </div>
                  <div class="grid-2" style="align-items:start;">
                    <div class="receipt">
                      <div class="receipt-title">Looking after roads</div>
                      <div class="receipt-sub">Whole country · Budget 2027</div>
                      <div class="receipt-rows">
                        <div class="receipt-row"><span>Federal roads</span><b>RM2.5B</b></div>
                        <div class="receipt-row"><span>State roads</span><b>RM5.7B</b></div>
                        <div class="receipt-row"><span>Tickets sold by your street</span><b>RM0</b></div>
                      </div>
                      <div class="receipt-total"><span>We pay</span><span class="accent-red">RM8.2B</span></div>
                    </div>
                    <div class="receipt">
                      <div class="receipt-title">Running KL’s trains</div>
                      <div class="receipt-sub">Rapid Rail · 2025 results</div>
                      <div class="receipt-rows">
                        <div class="receipt-row"><span>Running costs</span><b>RM1.32B</b></div>
                        <div class="receipt-row"><span>Fares collected</span><b>− RM695M</b></div>
                        <div class="receipt-row"><span>Other income</span><b>− RM27M</b></div>
                      </div>
                      <div class="receipt-total"><span>We pay</span><span class="accent-blue">RM603M</span></div>
                    </div>
                  </div>
                  <div class="card-yellow" style="padding:26px 28px;flex:1;display:flex;flex-direction:column;justify-content:center;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:29px;">“BUT I PAY ROAD TAX!”</div>
                    <p style="margin-top:8px;font-size:22px;line-height:1.42;font-weight:600;">
                      Road tax collects ~<strong>RM3.3B/year</strong> — less than half of RM8.2B. Car purchase taxes cover the rest, which is fine: that’s tax funding a public service we all need. Trains work the exact same way.
                    </p>
                  </div>
                """,
            },
            {
                "name": "03-hidden-road-bills",
                "theme": "t-yellow",
                "lockup": "Hidden Road Costs",
                "pill": "Maintenance Reality",
                "alt": "Three bold cards showing RM5–6B federal road maintenance need, RM592M annual toll freeze bill, and RM100M federal streetlights budget, plus side-by-side train vs road upkeep table.",
                "html": """
                  <div>
                    <h2 class="h-xl">More bills hiding in our road budget</h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">“Trains are hard to maintain.” True — now compare what someone has to keep fixing on roads:</p>
                  </div>
                  <div class="grid-3">
                    <div class="card-dark" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);line-height:1;">RM5–6B</div>
                      <p style="margin-top:8px;font-size:18px;line-height:1.35;color:#dbe4ee;">What the Works Ministry says federal roads need yearly — <strong>double</strong> current funding.</p>
                    </div>
                    <div class="card-dark" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);line-height:1;">RM592M</div>
                      <p style="margin-top:8px;font-size:18px;line-height:1.35;color:#dbe4ee;">2026 government bill just to freeze tolls on 10 highways — nearly KL rail’s entire gap.</p>
                    </div>
                    <div class="card-dark" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);line-height:1;">RM100M</div>
                      <p style="margin-top:8px;font-size:18px;line-height:1.35;color:#dbe4ee;">Allocated in 2025 just for street lights &amp; traffic lights on federal roads alone.</p>
                    </div>
                  </div>
                  <div class="card-white" style="padding:22px 26px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:26px;color:var(--lane-bus);">SIDE BY SIDE: WHAT SOMEONE MUST KEEP FIXING</div>
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;font-size:20px;margin-top:10px;">
                      <div style="font-weight:900;border-bottom:3px solid #14191f;padding-bottom:6px;">TRAINS</div>
                      <div style="font-weight:900;border-bottom:3px solid #14191f;padding-bottom:6px;">ROADS</div>
                      <div>Tracks &amp; viaducts</div><div>Tarmac, potholes &amp; flyovers</div>
                      <div>Signals &amp; power lines</div><div>Traffic lights, cables &amp; pumps</div>
                      <div>Station lights &amp; lifts</div><div>Street lights &amp; monsoon drains</div>
                      <div><strong>The trains</strong> (public)</div><div><strong>Your car</strong> (you pay yourself)</div>
                    </div>
                    <div style="font-size:17px;color:var(--muted);font-weight:700;margin-top:8px;">
                      Even toll roads lose money: 12 of Malaysia’s 33 highway concessionaires recorded losses in 2024 (The Star).
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-mrt-vs-800-cars-animated",
                "theme": "t-blue",
                "lockup": "Animated Capacity",
                "pill": "1 Train vs 800 Cars",
                "alt": "Animated video slide showing a 4-car MRT train gliding smoothly across the screen above a creeping 800-car mosaic stretching over 5 km (87% solo drivers in Klang Valley).",
                "video": {"mode": "mrt_vs_cars", "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">1 full MRT train =<br /><span class="accent-yellow">~800 cars (5+ km jam)</span></h2>
                    <p class="lead" style="margin-top:8px;color:#e8f1ff;">
                      My sum (1.5 people/car, 7 m/car) is generous: a 2019 survey found <strong>87% of Klang Valley vehicles</strong> carry only the driver!
                    </p>
                  </div>
                  <div class="vslot card-dark" style="flex:1;padding:24px;display:flex;flex-direction:column;justify-content:space-between;border:3px solid rgba(255,255,255,0.22);">
                    <div>
                      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px;">
                        <span style="font-family:var(--font-display);font-weight:900;font-size:26px;color:var(--lane-moto);">1,200 PEOPLE · ONE MRT TRAIN</span>
                        <span style="font-size:18px;color:#cfd8e3;">Full 4-car Kajang Line</span>
                      </div>
                      <svg viewBox="0 0 800 54" style="width:100%;height:48px;display:block;">
                        <g transform="translate(2,0)"><rect y="4" width="194" height="38" rx="10" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(202,0)"><rect y="4" width="194" height="38" rx="4" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(402,0)"><rect y="4" width="194" height="38" rx="4" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(602,0)"><rect y="4" width="194" height="38" rx="10" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                      </svg>
                    </div>
                    <div>
                      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px;">
                        <span style="font-family:var(--font-display);font-weight:900;font-size:26px;color:#fff;">SAME 1,200 PEOPLE IN CARS</span>
                        <span style="font-size:18px;color:var(--lane-moto);font-weight:800;">5+ KM BUMPER-TO-BUMPER</span>
                      </div>
                      <svg viewBox="0 0 800 220" style="width:100%;height:224px;display:block;border-radius:10px;background:rgba(255,255,255,0.06);padding:6px;">
                        <defs><pattern id="car800a" width="20" height="18" patternUnits="userSpaceOnUse"><rect x="2" y="4" width="16" height="9" rx="2.5" fill="#ffc02e"/><rect x="6.5" y="5" width="6.5" height="7" rx="1" fill="#14191f"/></pattern></defs>
                        <rect width="800" height="216" fill="url(#car800a)"/>
                      </svg>
                    </div>
                  </div>
                  <div class="grid-2">
                    <div class="card-dark" style="padding:16px 20px;font-size:20px;"><strong class="accent-yellow">1 car lane:</strong> ~1,500–2,000 people/hr</div>
                    <div class="card-dark" style="padding:16px 20px;font-size:20px;"><strong class="accent-yellow">1 rail line:</strong> 10,000–25,000+ people/hr</div>
                  </div>
                """,
            },
            {
                "name": "05-honest-answers",
                "theme": "t-white",
                "lockup": "Honest Q&A",
                "pill": "“But...”",
                "alt": "Honest answers explaining that trains let you skip the jam rather than emptying roads, and that ambulances, buses, and lorries still need well-maintained roads.",
                "html": """
                  <div>
                    <h2 class="h-xl">Neither one was built to <span class="accent-blue">make a profit.</span></h2>
                    <p class="lead muted" style="margin-top:8px;">They exist so people can get to work, school, and the clinic. Let’s answer the fair pushbacks honestly:</p>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:16px;flex:1;">
                    <div class="card-sunk" style="padding:26px 28px;border-left:8px solid var(--lane-bus);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:30px;">“So trains will empty the highway?”</h3>
                      <p style="margin-top:10px;font-size:22px;line-height:1.42;"><strong>No — and I won’t promise that.</strong> Public transport doesn’t empty roads because new drivers fill space. A train gives <em>you</em> a reliable way to <strong>skip the jam</strong>. The road stays busy, but you’re not stuck on it.</p>
                    </div>
                    <div class="card-sunk" style="padding:26px 28px;border-left:8px solid var(--lane-bike);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:30px;">“So you hate roads?”</h3>
                      <p style="margin-top:10px;font-size:22px;line-height:1.42;"><strong>Not at all.</strong> Buses, ambulances, delivery lorries, and your grandmother’s Grab all need smooth roads. Fix the potholes we already have first — stop pouring billions into extra lanes and calling it a plan.</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Roads vs Trains",
                [
                    ("The Star (Budget 2027)", "RM2.5B federal + RM5.7B state road upkeep = RM8.2B/year (Oct 2026)."),
                    ("The Edge (Rapid Rail)", "2025 results: RM1.32B running cost, RM695M fares, RM27M other = RM603M net gap."),
                    ("The Star (Oct 2026)", "Works Ministry: federal roads need RM5–6B/year for proper maintenance."),
                    ("The Star (Dec 2025)", "RM592M government bill to freeze tolls on 10 highways in 2026."),
                    ("The Star (2025)", "RM100M federal streetlights; RM9.83B road tax (2022–24); 12 of 33 highway firms lost money in 2024."),
                    ("MRT Corp & The Star", "1,200 full Kajang Line capacity; 2019 survey: 87% of Klang Valley vehicles carry 1 person."),
                ],
            ),
            make_visit_slide(
                "“Trains Lose Money”",
                "/why-trains",
                "Stop asking if a train makes money. Ask who gets home on time.",
                "Explore the interactive receipts, 3D One More Lane animation, and every linked primary source on the page.",
                [
                    ("/public/img/one-more-lane.webp", "One More Lane in 3D", "Watch traffic fill every new lane"),
                    ("/public/img/brt.webp", "The Cheaper Fix: BRT", "KL to Klang at 1/7th the cost per km"),
                ],
                flap_text="WHY TRAINS? 3D",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 02: INDUCED DEMAND ("ONE MORE LANE") + DEDICATED MEME PAGE
    # =========================================================================
    {
        "slug": "02-induced-demand-one-more-lane",
        "title": "Induced Demand: Why “One More Lane” Never Fixes the Jam",
        "topic_badge": "Induced Demand",
        "url_path": "/why-trains",
        "page_name": "“Trains Lose Money”",
        "summary": "Video animations showing one more lane filling back up, Duranton & Turner (American Economic Review 2011), Houston's 23-lane Katy Freeway (47→70 min), UKM warning, Malaysia's RM1.7B NPE 2, and a dedicated train meme page with Apple emoji.",
        "check_files": ["app/why-trains/page.tsx", "app/page.tsx", "src/evidence.js"],
        "caption": """Just one more lane, bro. It fills up every single time. 🚗🚗🚗🚆

We’ve tried widening roads for 50 years — and every time, the traffic jam comes right back. Here’s the real research behind why:
• Duranton & Turner (American Economic Review, 2011) measured US cities and proved the “Fundamental Law of Road Congestion”: adding highway kilometres increases driving by almost the exact same proportion.
• Houston spent US$2.8 BILLION widening the Katy Freeway to 23 lanes — and evening commutes STILL jumped from 47 minutes (2011) to 70 minutes (2014) (Streetsblog USA).
• A UKM road researcher has warned that the Klang Valley risks permanent gridlock because new roads bring new traffic (Sinar Daily).
• Right now in Malaysia: NPE 2 (RM1.7B elevated highway, 27-month diversion at Pantai Dalam until 31 March 2029) is going up beside existing KTM & LRT lines — and even the builder’s own forecast expects 40,000 vehicles/day growing +2–3% every year!

Swipe to Slide 05 for the honest reaction 😭😭😭

Visit “Trains Lose Money” at kakilima-my.vercel.app/why-trains for the full 3D One More Lane simulation & sources.

#KakiLima #InducedDemand #OneMoreLane #NPE2 #KlangValley #TrafficJamMY #PublicTransportMY #UrbanismMY #Trains""",
        "sources": [
            ("Duranton & Turner (AER 2011)", "“The Fundamental Law of Road Congestion”, American Economic Review 101(6): 2616–2652."),
            ("Streetsblog USA (2015)", "Houston's 23-lane Katy Freeway (US$2.8B): evening commute rose 47 min (2011) → 70 min (2014)."),
            ("Sinar Daily", "UKM road researcher warns Klang Valley risks permanent traffic gridlock as new roads bring new traffic."),
            ("Malay Mail (Dec 2026)", "NPE 2: 27-month diversion at Pantai Dalam / Pantai Sentral until 31 March 2029."),
            ("The Star & The Edge (2026)", "NPE 2 RM1.7B elevated highway; builder forecasts 40,000 vehicles/day + 2–3% annual growth."),
        ],
        "slides": [
            {
                "name": "01-cover-video",
                "theme": "t-night",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Induced Demand",
                "alt": "Animated cover video showing traffic building up across extra highway lanes while an elevated train glides smoothly overhead.",
                "video": {"mode": "clip", "src": "public/video/one-more-lane-loop.mp4", "speed": 0.9, "duration": 9.0, "slot": ".vslot"},
                "html": """
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 02 · Induced Demand &amp; Peer-Reviewed Studies
                    </div>
                    <h1 class="h-hero" style="color:#fff;">Just one more lane.<br /><span class="accent-yellow">It fills up every time.</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      Why widening highways never beats congestion — from Houston’s 23-lane freeway to Malaysia’s RM1.7B NPE 2 right now.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;">
                    <img src="/public/img/one-more-lane.webp" alt="Wide jammed highway beside smooth train" />
                    <span class="year-pill y36">ANIMATED · WATCH IT FILL UP</span>
                  </div>
                """,
            },
            {
                "name": "02-watch-one-more-lane",
                "theme": "t-asphalt",
                "lockup": "3D Simulation",
                "pill": "Step by Step",
                "alt": "Paced 3D video timelapse from kakilima-my showing a road widened lane by lane until new cars fill every lane into gridlock.",
                "video": {"mode": "clip", "src": "public/video/one-more-lane-tall.mp4", "speed": 2.8, "duration": 12.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-lg" style="color:#fff;">Watch what <span class="accent-yellow">one more lane</span> actually does</h2>
                    <p class="copy light-sub" style="margin-top:6px;">Wider roads feel faster for a few months — then people switch trips, move further out, and fill the extra asphalt right back up.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid var(--lane-moto);">
                    <img src="/public/video/one-more-lane-tall.webp" alt="3D One More Lane step-by-step simulation" />
                    <span class="year-pill y36">TIMELAPSE · ONE MORE LANE</span>
                    <div class="img-caption-bar">Illustrative traffic model (cars react to each other; shows how induced demand works, not a forecast for one road).</div>
                  </div>
                """,
            },
            {
                "name": "03-peer-reviewed-studies",
                "theme": "t-white",
                "lockup": "Real Research",
                "pill": "AER 2011 · Houston · UKM",
                "alt": "Three evidence cards citing Duranton & Turner (AER 2011), Houston's 23-lane US$2.8B Katy Freeway (evening trip jumped 47 to 70 min), and a UKM researcher warning of Klang Valley gridlock.",
                "html": """
                  <div>
                    <div class="study-chip"><b>NOT JUST MY ANIMATION</b> · Peer-Reviewed Economics</div>
                    <h2 class="h-xl" style="margin-top:12px;">City after city <span class="accent-blue">proved the same law</span></h2>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:16px;flex:1;">
                    <div class="card-sunk" style="padding:24px 28px;border-left:8px solid var(--signal);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--signal);">HOUSTON MADE ONE 23 LANES WIDE</div>
                      <p style="margin-top:8px;font-size:22px;line-height:1.4;">They spent <strong>US$2.8 billion</strong> widening the Katy Freeway. Quicker at first — then evening trips went from <strong>47 min (2011) to 70 min (2014)</strong>. (Streetsblog USA)</p>
                    </div>
                    <div class="card-sunk" style="padding:24px 28px;border-left:8px solid var(--lane-bus);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--lane-bus);">THE FUNDAMENTAL LAW OF CONGESTION</div>
                      <p style="margin-top:8px;font-size:22px;line-height:1.4;">Economists Duranton &amp; Turner checked US cities: adding highway kilometres increases driving by <strong>almost the exact same amount</strong>. (American Economic Review, 2011)</p>
                    </div>
                    <div class="card-dark" style="padding:24px 28px;border-left:8px solid var(--lane-moto);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--lane-moto);">EXPERTS WARN ABOUT KLANG VALLEY TOO</div>
                      <p style="margin-top:8px;font-size:22px;line-height:1.4;color:#dbe4ee;">A UKM road researcher warned the Klang Valley faces <strong>permanent gridlock</strong> because every new highway invites new traffic. (Sinar Daily)</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-npe2-right-now",
                "theme": "t-yellow",
                "lockup": "Happening Right Now",
                "pill": "NPE 2 · RM1.7B",
                "alt": "Yellow callout on Malaysia's NPE 2 elevated highway (RM1.7B, 27-month diversion at Pantai Dalam until March 2029) showing both the builder's claims and their own forecast of 40,000 cars/day growing 2–3% annually.",
                "html": """
                  <div>
                    <h2 class="h-xl">And we’re building the next one right now</h2>
                    <p class="lead" style="margin-top:10px;font-weight:600;">
                      Since 18 Dec 2026, Pantai Dalam on the NPE has been on a <strong>27-month diversion</strong> until <strong>31 March 2029</strong> — for <strong>NPE 2</strong>, a RM1.7 billion elevated highway to Jalan Istana.
                    </p>
                  </div>
                  <div class="card-dark" style="padding:28px 30px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:30px;color:var(--lane-moto);">IN AN AREA THAT ALREADY HAS KTM &amp; LRT</div>
                    <div class="grid-2" style="gap:18px;margin-top:16px;flex:1;">
                      <div style="background:rgba(255,255,255,0.08);padding:22px;border-radius:14px;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:#fff;">WHAT THE BUILDER SAYS</div>
                        <p style="margin-top:10px;font-size:21px;line-height:1.42;color:#d5dde5;">Takes ~40% of traffic off Jalan Bangsar and saves up to 25 minutes at rush hour. Privately borrowed and repaid by drivers in tolls (not tax money).</p>
                      </div>
                      <div style="background:rgba(255,192,46,0.16);padding:22px;border-radius:14px;border:2px solid var(--lane-moto);">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-moto);">WHAT MAKES ME NERVOUS</div>
                        <p style="margin-top:10px;font-size:21px;line-height:1.42;color:#fff;">The same company expects <strong>40,000 vehicles/day in Year 1</strong>, then <strong>+2–3% more every year</strong>. Even their own plan has it getting busier.</p>
                      </div>
                    </div>
                    <p style="margin-top:16px;font-size:22px;font-weight:700;color:#fff;">“I hope it works. I’d just like the next RM1.7 billion to move people — not only cars.”</p>
                  </div>
                """,
            },
            {
                "name": "05-just-trains-meme",
                "theme": "t-white",
                "lockup": "Be Real For A Second",
                "pill": "Dedicated Meme Page",
                "alt": "Dedicated meme page featuring the self-driving car roads vs railway tracks eyes meme with the caption 'my brother thats just trains' and three Apple crying emojis.",
                "html": f"""
                  <div style="text-align:center;padding-top:12px;">
                    <p style="font-size:30px;line-height:1.38;font-weight:600;color:var(--muted);max-width:860px;margin:0 auto;">
                      “if only there was a road for self-driving cars that can bring many people at once and doesn’t have to experience traffic jams…”
                    </p>
                  </div>
                  <div class="img-contain" style="flex:1;padding:18px;border:4px solid #14191f;background:#fff;">
                    <img src="/public/img/train-meme.webp" alt="Meme contrasting crying person asking for self-driving car roads with calm man with railway tracks in his eyes" />
                  </div>
                  <div class="card-yellow" style="padding:28px 34px;text-align:center;">
                    <h2 style="font-size:56px;line-height:1.05;color:#14191f;">
                      my brother thats just trains {ae("1f62d", 56, "crying")}{ae("1f62d", 56, "crying")}{ae("1f62d", 56, "crying")}
                    </h2>
                  </div>
                """,
            },
            make_reference_slide(
                "Induced Demand",
                [
                    ("Duranton & Turner (2011)", "“The Fundamental Law of Road Congestion”, American Economic Review, 101(6): 2616–2652."),
                    ("Streetsblog USA (2015)", "Houston’s 23-lane Katy Freeway (US$2.8B): evening commute rose 47 min (2011) → 70 min (2014)."),
                    ("Sinar Daily", "UKM road researcher warns Klang Valley risks permanent traffic gridlock from induced traffic."),
                    ("Malay Mail (Dec 2026)", "NPE 2: 27-month traffic diversion at Pantai Dalam / Pantai Sentral through 31 March 2029."),
                    ("The Star (June 2026)", "NPE 2 RM1.7B elevated highway targeted for Oct 2029; builder’s 40% Jalan Bangsar claim."),
                    ("The Edge (2026)", "Builder traffic forecast: 40,000 vehicles/day in Year 1, growing 2–3% annually."),
                ],
            ),
            make_visit_slide(
                "“Trains Lose Money”",
                "/why-trains",
                "Stop widening the same bottleneck. Build ways to skip it.",
                "Play the interactive 3D One More Lane simulation and check every linked study on the website.",
                [
                    ("/public/img/one-more-lane.webp", "One More Lane in 3D", "Watch extra lanes fill up step by step"),
                    ("/public/img/highway-rule.webp", "Where I’d Put Trains", "Map of Ideas · /ideas#rail"),
                ],
                flap_text="ONE MORE LANE?",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 03: OWN LANES FOR BUSES & MOTORBIKES (MOVING TRAFFIC)
    # =========================================================================
    {
        "slug": "03-own-lanes-for-buses-and-motorbikes",
        "title": "Goal 1: Own Lanes for Buses & Motorbikes",
        "topic_badge": "Own Lanes · Goal 1",
        "url_path": "/jalan-kita#goal-1",
        "page_name": "Jalan Kita & Drive My Bus",
        "summary": "Moving bus & multi-lane traffic videos, Shah Alam to KL commute maths (60–90 min → ~40 min = 270 hours back/yr), PDRM/MIROS >60% motorbike fatality stats, RM16 surge vs My50, and honest trade-offs.",
        "check_files": ["content/plan.ts", "content/ideas.ts", "src/evidence.js"],
        "caption": """A bus stuck behind cars is just a bigger car. 🚌🛣️

Getting to work from Shah Alam to KL takes me 60 to 90 minutes for 18 km (12–18 km/h — literally bicycle speed), because the bus sits in the exact same jam as every car.

Give buses and motorbikes their own protected lanes behind a kerb (leaving every existing highway standing):
• 3.5 m dedicated bus lane behind a low 1.2 m green noise wall with green-light priority → express trips drop from ~75 min to ~40 min, giving commuters ~270 hours (11.2 full days!) back every year (projection using ITDP & NACTO benchmarks).
• 3.3 m motorbike lane capped at 50 km/h — wide, lit, dry tunnels under junctions. Motorcyclists make up OVER 60% (>4,000/yr) of Malaysia’s road deaths (PDRM & MIROS).
• Separate green bike track beside the footpath — bicycles never share the motorbike lane.
• Surge pricing (RM16 outside an LRT) only thrives because KL has ~1,390 Rapid buses across multiple cities when Transport Minister Anthony Loke says KL alone needs 3,000–5,000.

Honest trade-off: cars give up one outer lane each way. Zero highways get torn down.

Visit Drive My Bus at kakilima-my.vercel.app/3d/drive to feel the 2026 jam vs the 2036 bus lane yourself.

#KakiLima #JalanKita #BusLane #MotorbikeSafetyMY #ShahAlam #KualaLumpur #RapidKL #My50 #PublicTransportMY""",
        "sources": [
            ("Personal Audit (18 km)", "Shah Alam to KL by bus: 60–90 min door-to-door (12–18 km/h). Only real-life trip time on site."),
            ("ITDP & NACTO Benchmarks", "Projection: protected express bus lane (42–49 km/h) cuts 75 min → ~40 min (~268 hrs / 11.2 days back/yr)."),
            ("PDRM & MIROS", "Annual crash reports: motorcyclists & pillions represent >60% (>4,000 of ~6,000) of Malaysia’s road deaths."),
            ("Yahoo News MY & Wikipedia", "Transport Minister Anthony Loke: KL alone needs 3,000–5,000 buses vs ~1,390 Rapid Bus total."),
            ("paultan.org & carz.com.my (2026)", "250 EV buses due by Mar 2027 (up to 1,600 by 2031), mostly replacing ageing diesel buses; My50 remains RM50/30 days."),
        ],
        "slides": [
            {
                "name": "01-cover-moving-bus",
                "theme": "t-blue",
                "lockup": "Jalan Kita · Goal 1",
                "pill": "Moving Traffic",
                "alt": "Animated video cover showing a bus overtaking jammed cars in its own blue lane along a Malaysian road.",
                "video": {"mode": "clip", "src": "public/video/drive.mp4", "speed": 1.15, "duration": 10.5, "slot": ".vslot"},
                "html": """
                  <div class="road-sign-yellow">
                    <div class="shield-row">
                      <svg class="shield" viewBox="0 0 48 52"><path d="M24 2 45 13v26L24 50 3 39V13z" fill="#fff" stroke="#14191f" stroke-width="3" stroke-linejoin="round"/><text x="24" y="36" text-anchor="middle" font-size="28" font-weight="900" fill="#14191f" font-family="Overpass, sans-serif">1</text></svg>
                      <h1 class="h-xl" style="font-size:60px;">Own lanes for buses &amp; motorbikes</h1>
                    </div>
                    <p style="margin-top:12px;font-size:24px;font-weight:700;line-height:1.36;">
                      The bus isn’t slow. The queue it sits in is slow. Give buses one lane and motorbikes another, both behind a kerb — leave the highway standing.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #fff;">
                    <img src="/public/img/drive.webp" alt="Bus driving past jammed cars in dedicated blue lane" />
                    <span class="year-pill y36">LIVE MOTION · BLUE BUS LANE</span>
                    <div class="img-caption-bar">“You can add a bus every second, but if it still shares congestion with cars, what’s the point?”</div>
                  </div>
                """,
            },
            {
                "name": "02-commute-math",
                "theme": "t-asphalt",
                "lockup": "Shah Alam to KL",
                "pill": "270 Hours Back/Yr",
                "alt": "Commute maths comparing 18 km Shah Alam to KL in 60–90 minutes today (575 hrs / 24 full days a year) vs projected ~40 min on a dedicated lane (+270 hrs / 11.2 full days back).",
                "html": """
                  <div>
                    <div class="study-chip"><b>MEASURED + PROJECTION</b> · ITDP &amp; NACTO Benchmarks</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">18 km in 75 min = <span class="accent-yellow">bicycle speed.</span></h2>
                    <p class="copy light-sub" style="margin-top:6px;">Shah Alam to KL by bus takes 60–90 min (12–18 km/h). Here’s what a protected express lane gives back:</p>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-glass" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:#ff9a9f;">2026 · MEASURED COMMUTE</div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:74px;color:#fff;line-height:0.95;margin-top:12px;">575 hrs</div>
                        <p style="margin-top:12px;font-size:22px;color:#d5dde5;line-height:1.4;"><strong>24 full days every year</strong> behind brake lights (75 min avg × 2 × 230 workdays).</p>
                      </div>
                      <div style="font-size:17px;color:#9aa4ad;">My real trips, Shah Alam to KL.</div>
                    </div>
                    <div class="card-yellow" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;">2036 · OWN LANE PROJECTION*</div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:74px;line-height:0.95;margin-top:12px;">+270 hrs</div>
                        <p style="margin-top:12px;font-size:22px;font-weight:700;line-height:1.4;"><strong>11.2 full days back every year</strong> (75 → ~40 min door-to-door with express lane &amp; green-light priority).</p>
                      </div>
                      <div style="font-size:17px;font-weight:700;">*Projection (42–49 km/h highway express; frequent-stop buses avg 25–35 km/h).</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "03-moving-street-lanes",
                "theme": "t-white",
                "lockup": "36-Metre Street",
                "pill": "Moving Multi-Lane View",
                "alt": "Animated 3D street video showing moving traffic across separated blue bus lane, yellow 50 km/h motorbike lane, and green bike track, citing PDRM & MIROS >60% motorbike fatality rate.",
                "video": {"mode": "clip", "src": "public/video/builder.mp4", "speed": 1.1, "duration": 10.5, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-lg">Protect buses <span class="accent-red">and</span> motorbikes behind a kerb</h2>
                    <p class="copy muted" style="margin-top:6px;">Motorcyclists are <strong>&gt;60% (&gt;4,000/yr)</strong> of Malaysia’s road deaths (PDRM &amp; MIROS). Separate every speed:</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/lanes-2036.webp" alt="Separated blue bus lane, yellow motorbike lane, green bike track" />
                    <span class="year-pill y36">LIVE TRAFFIC · BUS · MOTO · BIKE</span>
                  </div>
                  <div class="card-sunk" style="padding:20px 26px;">
                    <ul class="bullet-list" style="gap:10px;">
                      <li><span class="dot dot-bus"></span><span><strong>3.5 m bus lane</strong> behind a low green noise wall with junction priority.</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>3.3 m motorbike lane (50 km/h)</strong> — wide, lit, dry underpasses at junctions.</span></li>
                      <li><span class="dot dot-bike"></span><span><strong>Green bike track</strong> beside the footpath — never mixed with motorbikes.</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "04-surge-vs-my50",
                "theme": "t-yellow",
                "lockup": "Fleet Shortage",
                "pill": "RM16 vs RM50",
                "alt": "Yellow slide explaining why surge ride-hailing hits RM16 outside an LRT station while KL has ~1,390 Rapid buses against Anthony Loke's 3,000–5,000 bus requirement, vs the RM50 My50 monthly pass.",
                "html": """
                  <div>
                    <h2 class="h-xl">Enough buses that nobody needs a RM16 ride home</h2>
                    <p class="lead" style="margin-top:8px;font-weight:600;">Surge pricing isn’t the disease — it’s what fills the gap when the next bus is a guess.</p>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-dark" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-moto);">KL’S REAL FLEET GAP</div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:58px;color:#fff;line-height:0.95;margin-top:10px;">3,000–5,000</div>
                        <p style="margin-top:10px;font-size:21px;color:#dbe4ee;line-height:1.4;">buses needed in KL alone (Transport Minister Anthony Loke). Rapid Bus runs only <strong>~1,390</strong> across multiple cities!</p>
                      </div>
                      <p style="font-size:18px;color:#9aa4ad;">250 EV buses arrive by Mar 2027 (up to 1,600 by 2031), mostly replacing old diesel buses.</p>
                    </div>
                    <div class="card-white" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-bus);">10-MIN FEEDERS + MY50</div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:66px;color:var(--lane-bus);line-height:0.95;margin-top:10px;">RM50</div>
                        <p style="margin-top:10px;font-size:21px;line-height:1.4;">30 days unlimited Rapid KL trains, buses &amp; Sunway BRT — vs RM16 for one surge ride home outside Stadium Shah Alam LRT.</p>
                      </div>
                      <p style="font-size:18px;color:var(--muted);font-weight:700;">Bus every 10 min + live times at sheltered stops.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-honest-tradeoff",
                "theme": "t-white",
                "lockup": "No Hidden Downsides",
                "pill": "Honest Trade-Off",
                "alt": "Side-by-side 2026 vs 2036 street render with slow motion pan explaining the honest trade-off: cars give up one outer lane each way, extra buses need drivers/depots, and lanes must come first.",
                "video": {
                    "mode": "dual_pan",
                    "duration": 8.0,
                    "slots": [
                        {"selector": ".vslot-a", "src": "public/img/lanes-2026.webp", "pan": "lr"},
                        {"selector": ".vslot-b", "src": "public/img/lanes-2036.webp", "pan": "rl"},
                    ],
                },
                "html": """
                  <div>
                    <h2 class="h-lg">What it costs you — <span class="accent-blue">honestly</span></h2>
                    <p class="copy muted" style="margin-top:6px;">Every highway stays open, and no building comes down. Here is what actually changes:</p>
                  </div>
                  <div class="ba-pair" style="flex:1;">
                    <div class="ba-card vslot-a"><img src="/public/img/lanes-2026.webp" alt="2026 jammed street" /><span class="year-pill">2026</span></div>
                    <div class="ba-card vslot-b"><img src="/public/img/lanes-2036.webp" alt="2036 protected lanes" /><span class="year-pill y36">2036</span></div>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">1. Road Space</span>
                    <span>Cars give up one outer lane each way so buses &amp; motorbikes never mix with jammed car queues.</span>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">2. Operating Cost</span>
                    <span>More buses need drivers, depots &amp; yearly budgets — and without their own lane first, extra buses just join the same jam.</span>
                  </div>
                """,
            },
            make_reference_slide(
                "Own Lanes · Goal 1",
                [
                    ("Personal Audit (18 km)", "Shah Alam to KL by bus: 60–90 min door-to-door (12–18 km/h). Only measured trip time on site."),
                    ("ITDP & NACTO", "Bus speed benchmarks behind the 75 → ~40 min (~270 hrs/yr saved) express lane projection."),
                    ("PDRM & MIROS", "Annual crash data: motorcyclists & passengers account for >60% (>4,000/yr) of Malaysia’s road deaths."),
                    ("Yahoo News MY / Wiki", "Anthony Loke: KL needs 3,000–5,000 buses vs ~1,390 Rapid Bus fleet across multiple cities."),
                    ("paultan.org (2025–26)", "250 EV buses by Mar 2027 (1,600 by 2031, mostly replacements); My50 pass remains RM50/30 days."),
                ],
            ),
            make_visit_slide(
                "Drive My Bus & Jalan Kita",
                "/3d/drive",
                "Don’t take my word for it. Drive my bus in 3D.",
                "Sit in the 2026 jam, pick commuters up — then switch on the blue bus lane and feel the difference.",
                [
                    ("/public/img/drive.webp", "Drive My Bus (/3d/drive)", "2026 jam vs 2036 blue bus lane"),
                    ("/public/img/play.webp", "Build Your Street (/3d/play)", "Redesign a 36 m Malaysian street"),
                ],
                flap_text="DRIVE MY BUS →",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 04: BRING BACK THE KL–KLANG BRT (SEPARATE POST)
    # =========================================================================
    {
        "slug": "04-bring-back-the-kl-klang-brt",
        "title": "Bring Back the KL–Klang BRT",
        "topic_badge": "KL–Klang BRT",
        "url_path": "/bring-back-brt",
        "page_name": "Bring Back the BRT",
        "summary": "Moving Federal Highway BRT transformation video, 1/7th the cost of LRT3 (~RM59M/km vs ~RM440M/km), 60% of Klang Valley homes 1–3 km from rail, exact route map showing only 4 shared stops with LRT3, and 40 years of bus-lane enforcement history.",
        "check_files": ["app/bring-back-brt/page.tsx", "components/BusRoute.tsx"],
        "caption": """We nearly got a KL–Klang BRT down the Federal Highway — at 1/7th the cost of LRT3. I want it back. 🚌🛣️

About 60% of Klang Valley homes sit 1 to 3 km from a rail station (The Star) — too far to walk in Malaysian heat, so people drive. A Bus Rapid Transit line with its own lane and proper stations reaches everyone the LRT misses:
• 34 km from Pasar Seni to Klang · 25 stations linked to LRT/MRT/KTM · 40 min (down from 70) · 400,000 trips/day forecast (The Edge, Jan 2017).
• ~RM59M/km (2017 RM2B estimate) vs LRT3’s ~RM440M/km (RM16.63B for 37.8 km) — about a seventh of the cost! We want BOTH, and the bus comes faster.
• Why was it scrapped in 2017? Putrajaya said it “overlapped” LRT3 (Malay Mail). Look at the actual map: they only meet at 4 stops! Overlap is redundancy — and cancelling it left commuters with NEITHER for 8.5 years.
• Federal Highway tolls ended on 1 January 2018 — the government owns the whole road again.
• This time, guard the lane with bus-mounted auto-fine cameras: a 2025 camera test spotted 1,300+ encroachers on average while DBKL fined only 23 drivers all year (Berita Harian, 2026)!

Visit Bring Back the BRT at kakilima-my.vercel.app/bring-back-brt and walk inside a 3D BRT stop at /3d/brt!

#KakiLima #BringBackBRT #FederalHighway #KLKlangBRT #ShahAlam #Klang #RapidKL #My50 #PublicTransportMY""",
        "sources": [
            ("The Star (Sept 2022)", "~60% of Klang Valley homes are 1–3 km from a rail station (last-mile gap)."),
            ("The Edge (2017)", "KL–Klang BRT: 34 km, 25 stops, RM2B est. (~RM59M/km), 40 min, 400k trips/day; Sunway BRT RM117M/km."),
            ("The Star (June 2026)", "LRT3 Shah Alam Line: RM16.63B for 37.8 km (~RM440M/km)."),
            ("Malay Mail (2017 & 2018)", "BRT dropped for LRT3 overlap (28 Nov 2017); Federal Highway toll-free & back under gov (Jan 2018)."),
            ("Wikipedia & FMT (2017)", "BRT Federal Line stops (only 4 overlap with LRT3); Transport Minister noted space in highway median."),
            ("Paul Barter (2004) & Meliti/Hamsa (2011)", "1980s Jalan Ipoh & 1997 KL bus lanes faded primarily due to weak enforcement."),
            ("Berita Harian (Feb 2026) & The Star (May 2026)", "2025 bus-camera test caught 1,300+ encroachers vs 23 DBKL fines; guarded lanes doubled speeds (10→20 km/h)."),
        ],
        "slides": [
            {
                "name": "01-cover-brt-video",
                "theme": "t-blue",
                "lockup": "KakiLima · Deep Dive",
                "pill": "KL–Klang BRT",
                "alt": "Animated cover video of Federal Highway buses gliding past traffic jams in a dedicated median BRT lane.",
                "video": {"mode": "clip", "src": "public/video/federal-highway-loop.mp4", "speed": 1.0, "duration": 10.0, "slot": ".vslot"},
                "html": """
                  <div class="road-sign-yellow">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:20px;text-transform:uppercase;letter-spacing:0.06em;">Post 04 · Federal Highway Corridor</div>
                    <h1 class="h-hero" style="margin-top:8px;">Bring back the<br />KL–Klang BRT.</h1>
                    <p style="margin-top:12px;font-size:24px;font-weight:700;line-height:1.36;">
                      60% of Klang Valley homes sit 1–3 km from rail (The Star). A bus in its own highway lane is the fastest, cheapest way to reach them.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #fff;">
                    <img src="/public/img/brt.webp" alt="Median BRT station with blue bus lane beside jammed cars" />
                    <span class="year-pill y36">MOVING 3D · FEDERAL HIGHWAY BRT</span>
                  </div>
                """,
            },
            {
                "name": "02-seventh-of-the-price",
                "theme": "t-yellow",
                "lockup": "Cost Per Kilometre",
                "pill": "~1/7th The Price",
                "alt": "Cost comparison bar showing KL–Klang BRT (~RM59M/km) vs LRT3 Shah Alam Line (~RM440M/km), plus 34 km, 25 stops, 40 min, and 400k trips/day headline stats.",
                "html": """
                  <div>
                    <h2 class="h-xl">Same trip west — about <span class="accent-blue">1/7th the price</span></h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">I’m not saying skip trains. I want BOTH — and the bus can arrive first.</p>
                  </div>
                  <div class="grid-4" style="text-align:center;">
                    <div class="card-dark" style="padding:18px 10px;"><div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);">34 km</div><div style="font-size:17px;margin-top:4px;">Pasar Seni–Klang</div></div>
                    <div class="card-dark" style="padding:18px 10px;"><div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);">25</div><div style="font-size:17px;margin-top:4px;">Rail-linked stops</div></div>
                    <div class="card-dark" style="padding:18px 10px;"><div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);">40 min</div><div style="font-size:17px;margin-top:4px;">Down from 70</div></div>
                    <div class="card-dark" style="padding:18px 10px;"><div style="font-family:var(--font-display);font-weight:900;font-size:40px;color:var(--lane-moto);">400k</div><div style="font-size:17px;margin-top:4px;">Trips/day forecast</div></div>
                  </div>
                  <div class="card-white" style="padding:26px 28px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;">
                    <div>
                      <div style="display:flex;justify-content:space-between;font-size:23px;font-weight:800;margin-bottom:8px;"><span>KL–Klang BRT (2017 RM2B est.)</span><span class="accent-blue">~RM59M / km</span></div>
                      <div class="bar-track" style="height:36px;"><div class="bar-fill" style="width:13.4%;background:var(--lane-bus);"></div></div>
                      <p style="font-size:18px;color:var(--muted);margin-top:6px;">Road is already built — stops are platforms, roofs &amp; gates. (Elevated Sunway BRT was RM117M/km.)</p>
                    </div>
                    <div>
                      <div style="display:flex;justify-content:space-between;font-size:23px;font-weight:800;margin-bottom:8px;"><span>Shah Alam Line / LRT3 (RM16.63B)</span><span class="accent-red">~RM440M / km</span></div>
                      <div class="bar-track" style="height:36px;"><div class="bar-fill" style="width:100%;background:var(--signal);"></div></div>
                      <p style="font-size:18px;color:var(--muted);margin-top:6px;">High-capacity rail opened June 2026 — works even better with BRT feeding stations!</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "03-federal-highway-timelapse",
                "theme": "t-sky",
                "lockup": "Federal Highway",
                "pill": "Toll-Free Since 2018",
                "alt": "Paced 3D timelapse video showing the Federal Highway transformed with a protected median BRT lane, motorbike lane, and bike track without demolishing a single building.",
                "video": {"mode": "clip", "src": "public/video/federal-highway-tall.mp4", "speed": 2.8, "duration": 12.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-lg">The Federal Highway is ours again. Let’s use it.</h2>
                    <p class="copy" style="margin-top:6px;">Tolls ended <strong>1 Jan 2018</strong> — no concessionaire to fight, and zero buildings knocked down.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/federal-highway.webp" alt="3D concept of Federal Highway with BRT" />
                    <span class="year-pill y36">TIMELAPSE · NO BUILDINGS DEMOLISHED</span>
                    <div class="img-caption-bar">My 3D concept (tight stretches need proper survey). Works Ministry already said buying new land costs too much (Dec 2025).</div>
                  </div>
                """,
            },
            {
                "name": "04-only-4-shared-stops",
                "theme": "t-white",
                "lockup": "Why Was It Cancelled?",
                "pill": "Only 4 Shared Stops",
                "alt": "Route diagram of the cancelled BRT Federal Line showing it met LRT3 at only 4 stops (Stadium Shah Alam, SIRIM, UiTM, Klang), rebutting the 2017 overlap excuse.",
                "html": """
                  <div>
                    <h2 class="h-lg">Scrapped for “overlapping” LRT3.<br /><span class="accent-blue">They only met at 4 stops.</span></h2>
                    <p class="copy muted" style="margin-top:6px;">Cancelling it in 2017 left commuters with <strong>neither for 8.5 years</strong>. Two routes = redundancy when one breaks down.</p>
                  </div>
                  <div class="grid-3" style="flex:1;">
                    <div class="card-sunk" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-bus);margin-bottom:12px;">CITY LOOP</div>
                      <ul class="brt-stops"><li>Pasar Seni</li><li>Dayabumi</li><li>Sultan Sulaiman</li><li>Jalan Travers</li><li>KL Sentral</li><li>Bangsar</li><li>Mid Valley</li></ul>
                    </div>
                    <div class="card-sunk" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-bus);margin-bottom:12px;">HIGHWAY MEDIAN</div>
                      <ul class="brt-stops"><li>Universiti (LRT)</li><li>Jalan Gasing</li><li>Taman Jaya</li><li>Asia Jaya (LRT)</li><li>Seksyen 51</li><li>Seri Setia (KTM)</li><li>Setia Jaya (Sunway BRT)</li><li>Subang Jaya (LRT/KTM)</li></ul>
                    </div>
                    <div class="card-sunk" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--signal);margin-bottom:12px;">SHAH ALAM–KLANG</div>
                      <ul class="brt-stops mixed"><li>Batu Tiga (KTM)</li><li class="shared">Stadium Shah Alam<span class="shared-pill">LRT3</span></li><li>Shah Alam</li><li class="shared">SIRIM<span class="shared-pill">LRT3</span></li><li class="shared">UiTM<span class="shared-pill">LRT3</span></li><li>Seksyen 7</li><li>Berkeley</li><li class="shared">Klang<span class="shared-pill">LRT3</span></li></ul>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-guard-the-lane",
                "theme": "t-asphalt",
                "lockup": "40 Years of Lessons",
                "pill": "Bus-Mounted Cameras",
                "alt": "Timeline from 1980s to 2026 proving KL bus lanes fade without enforcement, highlighting the 2025 camera test catching 1,300+ encroachers while DBKL fined only 23 drivers.",
                "html": """
                  <div>
                    <div class="study-chip"><b>HISTORY &amp; DATA</b> · 1980s to 2026</div>
                    <h2 class="h-lg" style="color:#fff;margin-top:12px;">This time, <span class="accent-yellow">guard the lane</span> with cameras on buses</h2>
                  </div>
                  <div style="background:#14191f;border-radius:18px;padding:14px 28px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div class="tl-row"><div class="tl-when">1980s</div><div style="font-size:20px;line-height:1.36;">Jalan Ipoh bus lane fades away because nobody enforces it. (Paul Barter, NUS 2004)</div></div>
                    <div class="tl-row"><div class="tl-when">1997–2011</div><div style="font-size:20px;line-height:1.36;">Main-road bus lanes almost vanish; weak enforcement listed #1 reason. (Meliti &amp; Hamsa 2011)</div></div>
                    <div class="tl-row"><div class="tl-when">2023</div><div style="font-size:20px;line-height:1.36;">Rapid Bus CEO: without clear lanes, they need <strong>41 extra buses</strong>. (Malay Mail)</div></div>
                    <div class="tl-row"><div class="tl-when" style="color:#ff9a9f;">2025</div><div style="font-size:20px;line-height:1.36;">Test cameras on 3 buses spot <strong>1,300+ encroachers</strong> — yet DBKL fines only <strong>23 all year</strong> (3 paid). (Berita Harian)</div></div>
                    <div class="tl-row"><div class="tl-when" style="color:#5fcfa5;">2026–2027</div><div style="font-size:20px;line-height:1.36;">Guarded KL lanes doubled rush-hour speeds (<strong>10 → 20 km/h</strong>), saving 5–20 min! 47 km more planned. (The Star)</div></div>
                  </div>
                  <div class="card-yellow" style="padding:18px 24px;font-size:20px;font-weight:800;">
                    Include KL–Klang BRT in the RM50 My50 pass — and let bus-mounted cameras auto-fine encroachers!
                  </div>
                """,
            },
            make_reference_slide(
                "KL–Klang BRT",
                [
                    ("The Star (Sept 2022)", "~60% of Klang Valley homes are 1–3 km from rail stations."),
                    ("The Edge (2017)", "RM2B KL–Klang BRT estimate (~RM59M/km), 34 km, 25 stops, 40 min, 400k trips/day; Sunway BRT RM117M/km."),
                    ("The Star (June 2026)", "LRT3 Shah Alam Line RM16.63B for 37.8 km (~RM440M/km)."),
                    ("Malay Mail (2017–18)", "Parliament reply cancelling BRT for LRT3 overlap; Federal Highway toll-free 1 Jan 2018."),
                    ("Barter (2004) / Meliti (2011)", "NUS & EASTS papers documenting KL’s unenforced 1980s & 1997 bus lanes."),
                    ("Berita Harian & The Star (2026)", "1,300+ encroachers caught on camera test vs 23 DBKL fines; guarded bus lanes doubled speeds 10→20 km/h."),
                    ("The Star (2025–26)", "1970s Federal Highway bike/moto strip; RM20M + 800 solar lights; no land-buy widening planned."),
                ],
            ),
            make_visit_slide(
                "Bring Back the BRT",
                "/bring-back-brt",
                "Walk inside a median highway BRT stop in 3D.",
                "Compare entering by flyover, raised crossing, or underpass — and explore the full Federal Highway route.",
                [
                    ("/public/img/brt.webp", "Inside a BRT Stop (/3d/brt)", "Flyover, crossing, or underground in 3D"),
                    ("/public/img/federal-highway.webp", "Federal Highway Film", "See the full corridor transformation"),
                ],
                flap_text="BRING BACK BRT",
            ),
            make_promo_slide(),
        ],
    },
]
