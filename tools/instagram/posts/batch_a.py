"""Topic Posts 01–03: Roads & One More Lane, Bus Lanes & BRT, Sidewalk Curbs & OKU Safety."""

POSTS_A = [
    # =========================================================================
    # POST 01: ROADS, RECEIPTS & ONE MORE LANE
    # =========================================================================
    {
        "slug": "01-roads-and-one-more-lane",
        "title": "“Trains Lose Money.” So Do Roads. (+ Why One More Lane Fails)",
        "topic_badge": "Roads & Transit Maths",
        "url_path": "/why-trains",
        "summary": "Budget 2027 road upkeep receipts (RM8.2B) vs Rapid Rail (RM603M), 1 MRT = 800 cars, Duranton & Turner's Fundamental Law of Road Congestion, Houston's 23-lane Katy Freeway, and NPE 2.",
        "caption": """“Trains lose money.” True. Now check the receipt for our roads. 🧾🚗🚆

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

#KakiLima #JalanKita #Malaysia #WhyTrains #OneMoreLane #InducedDemand #KlangValley #PublicTransportMY #RapidKL #MRT #NPE2 #UrbanismMY""",
        "sources": [
            "The Star (Budget 2027): RM2.5B federal + RM5.7B state road upkeep",
            "The Edge: Rapid Rail 2025 results (RM1.32B costs, RM695M fares, RM603M net)",
            "The Star (Oct 2026): Works Ministry needs RM5–6B/yr for federal roads",
            "The Star (Dec 2025): RM592M/yr to freeze tolls on 10 highways",
            "The Star (Feb 2025): RM100M/yr federal street & traffic light upkeep",
            "MRT Corp & The Star (2019): 1,200 capacity per train; 87% solo drivers in Klang Valley",
            "G. Duranton & M. A. Turner (2011), American Economic Review, 101(6): 2616–2652",
            "Streetsblog USA (2015): 23-lane Houston Katy Freeway (US$2.8B, 47 → 70 min)",
            "Sinar Daily: UKM road researcher warning on Klang Valley gridlock",
            "Malay Mail / The Star / The Edge (2026): NPE 2 RM1.7B, 27-month diversion & forecast",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-asphalt",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Roads vs Trains",
                "alt": "Title slide reading 'Trains lose money. So do roads.' above a 3D render of a wide jammed highway next to a smooth elevated train.",
                "html": """
                  <div class="road-sign">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 21px; color: var(--lane-moto); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px;">
                      Deep Dive 01 · Real Bills &amp; Peer-Reviewed Studies
                    </div>
                    <h1 class="h-hero" style="color: #fff;">“Trains lose money.”<br /><span class="accent-yellow">So do roads.</span></h1>
                    <p style="margin-top: 16px; font-size: 25px; line-height: 1.38; color: #e9f2ff; font-weight: 600;">
                      Every time someone asks for a train, someone else calls it a money pit. Let’s put Malaysia’s road receipt right next to KL’s train receipt — and check what “one more lane” really does.
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1;">
                    <img src="/public/img/one-more-lane.webp" alt="Wide jammed highway beside elevated train" />
                    <div class="img-caption-bar">Neither roads nor trains were built to make a profit. Both are paid by the public — only one gets called a “loss”.</div>
                  </div>
                """,
            },
            {
                "name": "02-the-two-receipts",
                "theme": "t-asphalt",
                "lockup": "The Real Bill",
                "pill": "Budget 2027 vs 2025",
                "alt": "Two torn paper receipts comparing Budget 2027 national road upkeep (RM8.2B, RM0 tickets) with Rapid Rail 2025 net cost (RM603M after RM695M fares).",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">Have you ever checked the <span class="accent-yellow">price of a road?</span></h2>
                    <p class="copy light-sub" style="margin-top: 8px;">Not a race (national roads vs one city’s rail, excluding build costs) — the point is we subsidise both.</p>
                  </div>
                  <div class="grid-2" style="align-items: start;">
                    <div class="receipt">
                      <div class="receipt-title">Looking after roads</div>
                      <div class="receipt-sub">Whole country · Budget 2027</div>
                      <div class="receipt-rows">
                        <div class="receipt-row"><span>Federal roads</span><b>RM2.5B</b></div>
                        <div class="receipt-row"><span>State roads</span><b>RM5.7B</b></div>
                        <div class="receipt-row"><span>Tickets sold on your street</span><b>RM0</b></div>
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
                  <div class="card-yellow" style="padding: 28px 30px; flex: 1; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 30px;">“BUT I PAY ROAD TAX!”</div>
                    <p style="margin-top: 10px; font-size: 23px; line-height: 1.42; font-weight: 600;">
                      Road tax brings in ~<strong>RM3.3B/year</strong> across all of Malaysia — less than half of RM8.2B. Car purchase taxes bridge the gap, which is fine: that’s tax paying for public infrastructure everyone needs. Trains work the exact same way.
                    </p>
                  </div>
                  <div class="source-box">
                    Sources: The Star (Budget 2027 &amp; 2022–2024 road tax RM9.83B) · The Edge (Rapid Rail 2025 results)
                  </div>
                """,
            },
            {
                "name": "03-hidden-road-bills",
                "theme": "t-yellow",
                "lockup": "Hidden Road Costs",
                "pill": "Public Budget",
                "alt": "Three bold cost cards showing RM5–6B federal road maintenance need, RM592M annual toll freeze bill, and RM100M federal streetlights budget, plus a maintenance table.",
                "html": """
                  <div>
                    <h2 class="h-xl">More bills hiding in our road budget</h2>
                    <p class="lead" style="margin-top: 6px; font-weight: 600;">People say “trains are hard to maintain.” Roads have an identical maintenance list — plus you pay for the car yourself.</p>
                  </div>
                  <div class="grid-3">
                    <div class="card-dark" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto); line-height: 1;">RM5–6B</div>
                      <p style="margin-top: 8px; font-size: 18px; line-height: 1.35; color: #dbe4ee;">What the Works Ministry says federal roads need yearly — <strong>double</strong> what they get. Potholes aren’t your imagination.</p>
                    </div>
                    <div class="card-dark" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto); line-height: 1;">RM592M</div>
                      <p style="margin-top: 8px; font-size: 18px; line-height: 1.35; color: #dbe4ee;">2026 government bill just to keep tolls from rising on 10 highways — nearly KL rail’s entire annual gap.</p>
                    </div>
                    <div class="card-dark" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto); line-height: 1;">RM100M</div>
                      <p style="margin-top: 8px; font-size: 18px; line-height: 1.35; color: #dbe4ee;">Allocated in 2025 just for street lights and traffic lights on federal roads alone.</p>
                    </div>
                  </div>
                  <div class="card-white" style="padding: 22px 26px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 26px; color: var(--lane-bus);">SIDE BY SIDE: WHAT SOMEONE MUST KEEP FIXING</div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px 24px; font-size: 20px; margin-top: 10px;">
                      <div style="font-weight: 900; border-bottom: 3px solid #14191f; padding-bottom: 6px;">TRAINS</div>
                      <div style="font-weight: 900; border-bottom: 3px solid #14191f; padding-bottom: 6px;">ROADS</div>
                      <div>Tracks &amp; viaducts</div><div>Tarmac, potholes &amp; flyovers</div>
                      <div>Signals &amp; power lines</div><div>Traffic lights, cables &amp; pumps</div>
                      <div>Station lights &amp; lifts</div><div>Street lights &amp; drains</div>
                      <div><strong>The trains</strong> (public)</div><div><strong>Your car</strong> (you pay out of pocket)</div>
                    </div>
                    <div style="font-size: 17px; color: var(--muted); font-weight: 700; margin-top: 8px;">
                      Even toll highways lose money: in 2024, 12 of Malaysia’s 33 highway concessionaires recorded losses (The Star, Nov 2025).
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-one-train-800-cars",
                "theme": "t-blue",
                "lockup": "Space & Capacity",
                "pill": "Geometry Problem",
                "alt": "Visual showing 1 full 4-car MRT train carrying 1,200 people compared to a mosaic of 800 cars stretching over 5 km, citing MRT Corp and The Star 2019 solo-driver survey.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">1 full MRT train =<br /><span class="accent-yellow">~800 cars (5+ km jam)</span></h2>
                    <p class="lead" style="margin-top: 8px; color: #e8f1ff;">
                      Cars are a geometry problem. Even generously assuming 1.5 people per car at 7 m each, moving one trainload of commuters clogs over 5 kilometres of road.
                    </p>
                  </div>
                  <div class="card-dark" style="padding: 26px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;">
                        <span style="font-family: var(--font-display); font-weight: 900; font-size: 28px; color: var(--lane-moto);">1,200 PEOPLE · ONE TRAIN</span>
                        <span style="font-size: 19px; color: #cfd8e3;">4-car Kajang Line MRT</span>
                      </div>
                      <svg viewBox="0 0 800 54" style="width: 100%; height: 48px; display: block;">
                        <g transform="translate(2,0)"><rect y="4" width="194" height="38" rx="10" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(202,0)"><rect y="4" width="194" height="38" rx="4" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(402,0)"><rect y="4" width="194" height="38" rx="4" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                        <g transform="translate(602,0)"><rect y="4" width="194" height="38" rx="10" fill="#f4f5f5"/><rect y="28" width="194" height="7" fill="#ffc02e"/><rect x="14" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="62" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="110" y="10" width="28" height="14" rx="2" fill="#14191f"/><rect x="154" y="10" width="28" height="14" rx="2" fill="#14191f"/></g>
                      </svg>
                    </div>
                    <div>
                      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;">
                        <span style="font-family: var(--font-display); font-weight: 900; font-size: 28px; color: #fff;">THE SAME 1,200 PEOPLE IN CARS</span>
                        <span style="font-size: 19px; color: var(--lane-moto); font-weight: 800;">87% of KV cars have 1 person!</span>
                      </div>
                      <svg viewBox="0 0 800 220" style="width: 100%; height: 224px; display: block; border-radius: 10px; background: rgba(255,255,255,0.06); padding: 6px;">
                        <defs><pattern id="car800" width="20" height="18" patternUnits="userSpaceOnUse"><rect x="2" y="4" width="16" height="9" rx="2.5" fill="#ffc02e"/><rect x="6.5" y="5" width="6.5" height="7" rx="1" fill="#14191f"/></pattern></defs>
                        <rect width="800" height="216" fill="url(#car800)"/>
                      </svg>
                    </div>
                    <div class="grid-2" style="gap: 14px;">
                      <div style="background: rgba(255,255,255,0.1); padding: 14px 16px; border-radius: 12px; font-size: 19px;">
                        <strong class="accent-yellow">1 car lane:</strong> ~1,500–2,000 people/hr
                      </div>
                      <div style="background: rgba(255,255,255,0.1); padding: 14px 16px; border-radius: 12px; font-size: 19px;">
                        <strong class="accent-yellow">1 rail line:</strong> 10,000–25,000+ people/hr
                      </div>
                    </div>
                  </div>
                  <div class="source-box">
                    Sources: MRT Corp (Kajang Line trains) · The Star (2019 Klang Valley carpooling survey: 87% solo drivers) · NACTO Transit Street Design Guide
                  </div>
                """,
            },
            {
                "name": "05-induced-demand-study",
                "theme": "t-night",
                "lockup": "Peer-Reviewed Evidence",
                "pill": "Induced Demand",
                "alt": "Slide citing Duranton & Turner (American Economic Review 2011), Houston's 23-lane Katy Freeway (US$2.8B, evening commute rose from 47 to 70 min), and UKM Klang Valley gridlock warning.",
                "html": """
                  <div>
                    <div class="study-chip"><b>PEER-REVIEWED</b> · American Economic Review (2011)</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 14px;">Why “one more lane” <span class="accent-yellow">always fills back up</span></h2>
                  </div>
                  <div class="img-frame" style="height: 360px;">
                    <img src="/public/img/one-more-lane.webp" alt="23-lane jammed highway illustration" />
                    <span class="year-pill y36">THE FUNDAMENTAL LAW OF ROAD CONGESTION</span>
                  </div>
                  <div class="grid-3" style="flex: 1;">
                    <div class="card-white" style="padding: 20px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 26px; color: var(--signal);">HOUSTON: 23 LANES</div>
                        <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">US$2.8B spent widening the Katy Freeway. Quicker at first — then evening trips jumped from <strong>47 min (2011) to 70 min (2014)</strong>.</p>
                      </div>
                      <div style="font-size: 16px; color: var(--muted); font-weight: 700;">Streetsblog USA, 2015</div>
                    </div>
                    <div class="card-white" style="padding: 20px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 26px; color: var(--lane-bus);">1-FOR-1 TRAFFIC</div>
                        <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">Economists Duranton &amp; Turner checked US cities: adding highway km increases driving by <strong>roughly the exact same proportion</strong>.</p>
                      </div>
                      <div style="font-size: 16px; color: var(--muted); font-weight: 700;">Duranton &amp; Turner, AER 2011</div>
                    </div>
                    <div class="card-white" style="padding: 20px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 26px; color: #14191f;">KLANG VALLEY</div>
                        <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">A UKM road researcher warned the Klang Valley risks <strong>permanent gridlock</strong> because every new road invites new traffic.</p>
                      </div>
                      <div style="font-size: 16px; color: var(--muted); font-weight: 700;">Sinar Daily</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "06-npe2-right-now",
                "theme": "t-yellow",
                "lockup": "Happening Right Now",
                "pill": "NPE 2 · RM1.7B",
                "alt": "Yellow callout slide about Malaysia's NPE 2 elevated highway (RM1.7B, 27-month diversion at Pantai Dalam until March 2029) showing builder's own forecast of 40,000 vehicles/day growing 2–3% per year.",
                "html": """
                  <div>
                    <h2 class="h-xl">And we’re building the next one right now</h2>
                    <p class="lead" style="margin-top: 10px; font-weight: 600;">
                      Since 18 Dec 2026, Pantai Dalam on the New Pantai Expressway is on a <strong>27-month traffic diversion</strong> until <strong>31 March 2029</strong> — for NPE 2, a <strong>RM1.7 billion</strong> elevated highway to Jalan Istana.
                    </p>
                  </div>
                  <div class="card-dark" style="padding: 28px 30px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 32px; color: var(--lane-moto);">IN AN AREA THAT ALREADY HAS KTM &amp; LRT</div>
                    <div class="grid-2" style="margin-top: 18px; gap: 20px;">
                      <div style="background: rgba(255,255,255,0.08); padding: 20px; border-radius: 14px;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 22px; color: #fff;">WHAT THE BUILDER SAYS</div>
                        <p style="margin-top: 8px; font-size: 20px; line-height: 1.4; color: #d5dde5;">
                          Takes ~40% of traffic off Jalan Bangsar and saves up to 25 minutes at rush hour. Privately financed and repaid by drivers in tolls (not tax money).
                        </p>
                      </div>
                      <div style="background: rgba(255,192,46,0.16); padding: 20px; border-radius: 14px; border: 2px solid var(--lane-moto);">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 22px; color: var(--lane-moto);">WHAT MAKES ME NERVOUS</div>
                        <p style="margin-top: 8px; font-size: 20px; line-height: 1.4; color: #fff;">
                          The same company forecasts <strong>40,000 vehicles/day in Year 1</strong>, then <strong>+2–3% more every single year</strong>. Even their own plan gets busier.
                        </p>
                      </div>
                    </div>
                  </div>
                  <div class="quote-strip" style="border-left-color: #14191f;">
                    “I hope it works. I’d just like the next RM1.7 billion to move people — not only cars.”
                  </div>
                  <div class="source-box" style="margin-top: auto; background: rgba(20,25,31,0.1); border-left-color: #14191f;">
                    Sources: Malay Mail (Dec 2026 diversion) · The Star (June 2026 NPE 2 target) · The Edge (traffic forecast)
                  </div>
                """,
            },
            {
                "name": "07-honest-buts",
                "theme": "t-white",
                "lockup": "Honest Q&A",
                "pill": "“But...”",
                "alt": "Honest answers to common objections: trains won't empty the highway (they let you skip the jam), we don't hate roads (ambulances, buses and lorries need them), and the 'my brother that's just trains' meme.",
                "html": """
                  <div>
                    <h2 class="h-xl">Let’s answer the two biggest <span class="accent-blue">“But...”</span>s honestly</h2>
                  </div>
                  <div class="grid-2" style="gap: 18px;">
                    <div class="card-sunk" style="padding: 26px; border-top: 7px solid var(--lane-bus);">
                      <h3 style="font-size: 29px;">“So trains will fix the jam?”</h3>
                      <p style="margin-top: 12px; font-size: 21px; line-height: 1.42;">
                        <strong>No — and I won’t lie and promise that.</strong> Duranton &amp; Turner found transit doesn’t empty highways either, because new drivers fill space. A train gives <em>you</em> a reliable way to <strong>skip the jam</strong>. The road stays busy, but you aren’t stuck on it.
                      </p>
                    </div>
                    <div class="card-sunk" style="padding: 26px; border-top: 7px solid var(--lane-bike);">
                      <h3 style="font-size: 29px;">“So you hate roads?”</h3>
                      <p style="margin-top: 12px; font-size: 21px; line-height: 1.42;">
                        <strong>Not at all.</strong> Buses, ambulances, delivery lorries, and your grandmother’s Grab all need smooth roads. Fix the potholes we already have first — just stop treating “one more lane” as a national transport plan.
                      </p>
                    </div>
                  </div>
                  <div class="card-dark" style="padding: 24px 28px; display: grid; grid-template-columns: 380px 1fr; gap: 24px; align-items: center; flex: 1;">
                    <img src="/public/img/train-meme.webp" alt="Self-driving car roads meme — that's just trains" style="width: 100%; border-radius: 12px; display: block;" />
                    <div>
                      <p style="font-size: 22px; color: #cfd8e3; line-height: 1.4;">“If only there was a road for self-driving vehicles that carries 1,200 people at once with zero traffic jams…”</p>
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 42px; color: var(--lane-moto); margin-top: 12px; line-height: 1.02;">
                        my brother that’s just trains 😭
                      </div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "08-cta",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Save & Explore",
                "alt": "Closing slide reading 'Stop asking whether a train makes money. Ask how many people it gets home on time.' with link to kakilima-my.vercel.app/why-trains.",
                "html": """
                  <div class="road-sign-yellow" style="padding: 34px 38px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; text-transform: uppercase; letter-spacing: 0.06em;">THE BOTTOM LINE</div>
                    <h2 class="h-xl" style="margin-top: 10px;">Stop asking whether a train makes money.</h2>
                    <p style="margin-top: 14px; font-size: 27px; font-weight: 700; line-height: 1.35;">
                      Ask how many Malaysians it gets home to dinner on time.
                    </p>
                  </div>
                  <div class="card-dark" style="padding: 26px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="flaps"><span>W</span><span>H</span><span>Y</span><span>&nbsp;</span><span>T</span><span>R</span><span>A</span><span>I</span><span>N</span><span>S</span><span>?</span><span>&nbsp;</span><span>3</span><span>D</span></div>
                    <div class="grid-2" style="gap: 16px; flex: 1; margin-top: 16px;">
                      <div style="background: #20252b; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/one-more-lane.webp" alt="One more lane 3D film" style="width: 100%; height: 220px; object-fit: cover;" />
                        <div style="padding: 14px 16px;">
                          <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">Watch One More Lane in 3D</div>
                          <div style="font-size: 18px; color: #cfd8e3; margin-top: 4px;">See traffic expand step by step</div>
                        </div>
                      </div>
                      <div style="background: #20252b; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/brt.webp" alt="KL to Klang BRT in 3D" style="width: 100%; height: 220px; object-fit: cover;" />
                        <div style="padding: 14px 16px;">
                          <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">Next Post: Bring Back the BRT</div>
                          <div style="font-size: 18px; color: #cfd8e3; margin-top: 4px;">The cheaper, faster fix on Federal Highway</div>
                        </div>
                      </div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 16px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 32px;">kakilima-my.vercel.app/why-trains</div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 10px; font-family: var(--font-display); font-weight: 900; font-size: 21px;">SAVE &amp; SHARE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },

    # =========================================================================
    # POST 02: BUS LANES, MOTORBIKE SAFETY & BRING BACK THE KL-KLANG BRT
    # =========================================================================
    {
        "slug": "02-bus-lanes-and-brt",
        "title": "Give the Bus Its Own Lane + Bring Back the KL–Klang BRT",
        "topic_badge": "Bus Lanes & BRT",
        "url_path": "/bring-back-brt",
        "summary": "60–90 min commute maths (270 hours back/year), RM16 Grab surge vs My50, KL's bus fleet shortage, motorbike lane safety (>60% of road deaths), the cancelled RM2B KL–Klang BRT, and 40 years of unenforced bus lanes.",
        "caption": """A bus stuck behind cars is just a bigger car. 🚌🛣️

My 18 km commute from Section 13, Shah Alam takes 60 to 90 minutes by bus (12–18 km/h — literally bicycle speed). Give that same express bus its own protected lane + signal priority (ITDP & NACTO benchmarks), and it drops to ~40 minutes — giving commuters ~270 hours (11.2 full days!) back every year.

Swipe for the full breakdown & real articles behind it:
• About 60% of Klang Valley homes sit 1–3 km from a rail station (The Star, 2022). Too hot to walk, so people drive.
• Transport Minister Anthony Loke says KL alone needs 3,000–5,000 buses — Rapid Bus runs ~1,390 across multiple cities.
• Motorcyclists make up >60% of Malaysia’s road deaths (PDRM & MIROS). Separate a 3.5 m bus lane + 3.3 m lit, dry 50 km/h motorbike lane behind a kerb.
• We NEARLY had a 34 km, 25-stop KL–Klang BRT (~RM59M/km vs LRT3’s ~RM440M/km — about 1/7th the cost!) cutting trips from 70 to 40 min. It was scrapped in 2017 for “overlapping” LRT3 — even though they only meet at 4 stops!
• Federal Highway tolls ended in 2018. The road is ours again. And this time, guard the lane with bus-mounted cameras (a 2025 camera test spotted 1,300+ encroachers on average while DBKL fined only 23 drivers all year!).

Try driving my bus in 2026 vs 2036 in 3D at kakilima-my.vercel.app/3d/drive and walk inside a BRT stop at /3d/brt (link in bio).

#KakiLima #JalanKita #BringBackBRT #BusLane #FederalHighway #RapidKL #My50 #ShahAlam #Klang #PublicTransportMY #Malaysia""",
        "sources": [
            "ITDP & NACTO bus speed benchmarks (75 → 40 min = ~268 hrs / 11.2 full days saved/year)",
            "PDRM & MIROS annual crash stats: motorcyclists >60% of Malaysia's road deaths",
            "Yahoo News Malaysia & Wikipedia: Anthony Loke says KL needs 3,000–5,000 buses vs ~1,390 Rapid Bus",
            "The Star (Sept 2022): ~60% of Klang Valley homes are 1–3 km from a rail station",
            "The Edge (Jan 2017 & shelved report): KL–Klang BRT 34 km, 25 stops, RM2B (~RM59M/km), 400k trips/day",
            "The Star (June 2026): LRT3 Shah Alam Line RM16.63B for 37.8 km (~RM440M/km)",
            "Malay Mail (Nov 2017 & Feb 2018): BRT scrapped for LRT3 overlap; Federal Highway toll-free Jan 2018",
            "Paul Barter (2004, NUS) & Meliti & Hamsa (2011): KL's 1980s & 1997 bus lanes faded due to weak enforcement",
            "Berita Harian (Feb 2026): 2025 test caught 1,300+ encroachers vs 23 DBKL fines (3 paid)",
            "The Star (May 2026): Newer KL bus lanes doubled rush-hour speeds (10 → 20 km/h), saving 5–20 min",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-blue",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Bus Lanes & BRT",
                "alt": "Title slide reading 'A bus stuck behind cars is just a bigger car' above a 3D render of a median BRT station on the Federal Highway.",
                "html": """
                  <div class="road-sign-yellow">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px; text-transform: uppercase; letter-spacing: 0.06em;">Deep Dive 02 · Goal 1 &amp; Federal Highway</div>
                    <h1 class="h-hero" style="margin-top: 8px;">A bus stuck behind cars is just a bigger car.</h1>
                    <p style="margin-top: 14px; font-size: 25px; font-weight: 700; line-height: 1.36;">
                      Why dedicated lanes for buses &amp; motorbikes — plus bringing back the cancelled KL–Klang BRT — is Malaysia’s fastest, cheapest way out of gridlock.
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #fff;">
                    <img src="/public/img/brt.webp" alt="BRT bus station in middle of highway with blue bus lane" />
                    <span class="year-pill y36">KL → SHAH ALAM → KLANG</span>
                    <div class="img-caption-bar">60% of Klang Valley homes sit 1–3 km from rail (The Star). Give them a bus that skips the jam.</div>
                  </div>
                """,
            },
            {
                "name": "02-commute-math",
                "theme": "t-asphalt",
                "lockup": "The Commute Maths",
                "pill": "270 Hours Back",
                "alt": "Slide showing 18 km in 60–90 minutes equals 12–18 km/h bicycle speed, and with a dedicated lane drops to ~40 min, recovering ~270 hours (11.2 full days) per year, plus RM16 Grab surge vs My50.",
                "html": """
                  <div>
                    <div class="study-chip"><b>BENCHMARKS</b> · ITDP &amp; NACTO Bus Speed Data</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">18 km in 75 min = <span class="accent-yellow">bicycle speed.</span></h2>
                  </div>
                  <div class="grid-2">
                    <div class="card-glass" style="padding: 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px; color: #ff9a9f;">2026 · STUCK IN TRAFFIC</div>
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 64px; color: #fff; line-height: 1; margin-top: 8px;">575 hrs</div>
                      <p style="margin-top: 8px; font-size: 20px; color: #d5dde5; line-height: 1.38;"><strong>24 full days/year</strong> sitting behind brake lights (75 min avg × 2 × 230 workdays = 12–18 km/h door-to-door).</p>
                    </div>
                    <div class="card-yellow" style="padding: 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px;">2036 · PROTECTED BUS LANE</div>
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 64px; line-height: 1; margin-top: 8px;">+270 hrs</div>
                      <p style="margin-top: 8px; font-size: 20px; font-weight: 700; line-height: 1.38;"><strong>11.2 full days back every year</strong> (75 → ~40 min door-to-door with express highway bus lane &amp; green-light priority).</p>
                    </div>
                  </div>
                  <div class="card-white" style="padding: 24px 26px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                      <h3 style="font-size: 30px; color: var(--lane-bus);">Why surge pricing hits RM16 outside an LRT</h3>
                      <p style="margin-top: 8px; font-size: 21px; line-height: 1.38;">
                        Surge pricing isn’t the disease — it’s what fills the gap when the next bus is a gamble. Transport Minister Anthony Loke says <strong>KL alone needs 3,000–5,000 buses</strong>, while Rapid Bus runs only <strong>~1,390</strong> across multiple cities.
                      </p>
                    </div>
                    <div style="background: var(--sunk); padding: 16px 20px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center; gap: 16px;">
                      <span style="font-size: 20px; font-weight: 700;">1 surge ride home: <strong class="accent-red">RM16</strong> vs 30 days unlimited My50 pass:</span>
                      <span style="font-family: var(--font-display); font-weight: 900; font-size: 36px; color: var(--lane-bus); white-space: nowrap;">RM50</span>
                    </div>
                  </div>
                  <div class="source-box">Sources: ITDP &amp; NACTO · Yahoo News Malaysia (Anthony Loke) · paultan.org (250 EV buses by Mar 2027, mostly replacements)</div>
                """,
            },
            {
                "name": "03-own-lanes-moto-safety",
                "theme": "t-white",
                "lockup": "Goal 1 · Street Layout",
                "pill": "PDRM & MIROS Data",
                "alt": "Before and after 2026 vs 2036 street showing 3.5 m blue bus lane, 3.3 m yellow motorbike lane capped at 50 km/h, and green bike track, citing PDRM & MIROS over 60% motorbike fatality share.",
                "html": """
                  <div class="shield-row">
                    <svg class="shield" viewBox="0 0 48 52"><path d="M24 2 45 13v26L24 50 3 39V13z" fill="#ffc20e" stroke="#14191f" stroke-width="3" stroke-linejoin="round"/><text x="24" y="36" text-anchor="middle" font-size="28" font-weight="900" fill="#14191f" font-family="Overpass, sans-serif">1</text></svg>
                    <h2 class="h-lg">Protect buses <span class="accent-red">and</span><br />motorcyclists behind a kerb</h2>
                  </div>
                  <div class="ba-pair" style="flex: 1;">
                    <div class="ba-card"><img src="/public/img/lanes-2026.webp" alt="2026 jammed street" /><span class="year-pill">2026 · MIXED JAM</span></div>
                    <div class="ba-card"><img src="/public/img/lanes-2036.webp" alt="2036 separated bus, moto, and bike lanes" /><span class="year-pill y36">2036 · PROTECTED</span></div>
                  </div>
                  <div class="card-sunk" style="padding: 22px 26px;">
                    <ul class="bullet-list">
                      <li><span class="dot dot-bus"></span><span><strong>3.5 m bus lane</strong> behind a low 1.2 m green noise wall — never stuck behind cars.</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>3.3 m motorbike lane (50 km/h)</strong> — wide, lit, dry underpasses. PDRM/MIROS: riders are <strong>&gt;60% (&gt;4,000/yr)</strong> of road deaths!</span></li>
                      <li><span class="dot dot-bike"></span><span><strong>Separate green bike track</strong> beside the footpath — cyclists never share lanes with motorbikes.</span></li>
                    </ul>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Honest Trade-Off</span>
                    <span>Cars give up one outer lane each way. Zero existing highways get torn down.</span>
                  </div>
                """,
            },
            {
                "name": "04-brt-vs-lrt-cost",
                "theme": "t-yellow",
                "lockup": "Bring Back the BRT",
                "pill": "1/7th the Cost",
                "alt": "Cost comparison showing KL-Klang BRT at ~RM59M/km (RM2B est. for 34 km) vs LRT3 Shah Alam Line at ~RM440M/km (RM16.63B for 37.8 km), plus 4 headline BRT metrics.",
                "html": """
                  <div>
                    <h2 class="h-xl">Same trip west — about <span class="accent-blue">1/7th the price</span></h2>
                    <p class="lead" style="margin-top: 8px; font-weight: 600;">We don’t have to skip trains. Build both — and let the cheap, fast BRT arrive first.</p>
                  </div>
                  <div class="grid-4" style="text-align: center;">
                    <div class="card-dark" style="padding: 18px 10px;"><div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto);">34 km</div><div style="font-size: 17px; margin-top: 4px;">Pasar Seni → Klang</div></div>
                    <div class="card-dark" style="padding: 18px 10px;"><div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto);">25</div><div style="font-size: 17px; margin-top: 4px;">Rail-linked stops</div></div>
                    <div class="card-dark" style="padding: 18px 10px;"><div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto);">40 min</div><div style="font-size: 17px; margin-top: 4px;">Down from 70</div></div>
                    <div class="card-dark" style="padding: 18px 10px;"><div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-moto);">400k</div><div style="font-size: 17px; margin-top: 4px;">Trips/day forecast</div></div>
                  </div>
                  <div class="card-white" style="padding: 26px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div style="display: flex; flex-direction: column; gap: 22px;">
                      <div>
                        <div style="display: flex; justify-content: space-between; font-size: 23px; font-weight: 800; margin-bottom: 8px;">
                          <span>KL–Klang BRT (2017 RM2B estimate)</span>
                          <span class="accent-blue">~RM59M / km</span>
                        </div>
                        <div class="bar-track" style="height: 36px;"><div class="bar-fill" style="width: 13.4%; background: var(--lane-bus);"></div></div>
                        <p style="font-size: 18px; color: var(--muted); margin-top: 6px;">Uses the existing Federal Highway — stops are platforms, roofs &amp; gates, not tunnels. (Elevated Sunway BRT was RM117M/km.)</p>
                      </div>
                      <div>
                        <div style="display: flex; justify-content: space-between; font-size: 23px; font-weight: 800; margin-bottom: 8px;">
                          <span>Shah Alam Line / LRT3 (RM16.63B for 37.8 km)</span>
                          <span class="accent-red">~RM440M / km</span>
                        </div>
                        <div class="bar-track" style="height: 36px;"><div class="bar-fill" style="width: 100%; background: var(--signal);"></div></div>
                        <p style="font-size: 18px; color: var(--muted); margin-top: 6px;">Opened June 2026 (RM21.93B with the 5 restored stations). Carries massive volume — and needs feeder BRT!</p>
                      </div>
                    </div>
                    <div class="source-box" style="margin-top: 14px;">Sources: The Edge (RM2B KL–Klang busway &amp; Sunway BRT) · The Star (June 2026 LRT3 launch)</div>
                  </div>
                """,
            },
            {
                "name": "05-why-cancelled-overlap",
                "theme": "t-white",
                "lockup": "The Cancelled Route",
                "pill": "Only 4 Shared Stops",
                "alt": "The cancelled BRT Federal Line route map split into three sections showing it only overlaps LRT3 at 4 stops (Stadium Shah Alam, SIRIM, UiTM, Klang), rebutting the 2017 cancellation excuse.",
                "html": """
                  <div>
                    <h2 class="h-lg">Scrapped for “overlapping” LRT3.<br /><span class="accent-blue">They only met at 4 stops.</span></h2>
                    <p class="copy muted" style="margin-top: 6px;">In 2017 Putrajaya dropped it so it wouldn’t clash with LRT3 — leaving commuters with <strong>neither for 8.5 years</strong>. Overlap is redundancy: when one breaks, you still get home.</p>
                  </div>
                  <div class="grid-3" style="flex: 1;">
                    <div class="card-sunk" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; color: var(--lane-bus); margin-bottom: 12px;">CITY LOOP</div>
                      <ul class="brt-stops">
                        <li>Pasar Seni</li>
                        <li>Dayabumi</li>
                        <li>Sultan Sulaiman</li>
                        <li>Jalan Travers</li>
                        <li>KL Sentral</li>
                        <li>Bangsar</li>
                        <li>Mid Valley</li>
                      </ul>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; color: var(--lane-bus); margin-bottom: 12px;">HIGHWAY MEDIAN</div>
                      <ul class="brt-stops">
                        <li>Universiti (LRT)</li>
                        <li>Jalan Gasing</li>
                        <li>Taman Jaya</li>
                        <li>Asia Jaya (LRT)</li>
                        <li>Seksyen 51</li>
                        <li>Seri Setia (KTM)</li>
                        <li>Setia Jaya (Sunway BRT)</li>
                        <li>Subang Jaya (LRT/KTM)</li>
                      </ul>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; color: var(--signal); margin-bottom: 12px;">SHAH ALAM–KLANG</div>
                      <ul class="brt-stops mixed">
                        <li>Batu Tiga (KTM)</li>
                        <li class="shared">Stadium Shah Alam<span class="shared-pill">LRT3</span></li>
                        <li>Shah Alam</li>
                        <li class="shared">SIRIM<span class="shared-pill">LRT3</span></li>
                        <li class="shared">UiTM<span class="shared-pill">LRT3</span></li>
                        <li>Seksyen 7</li>
                        <li>Berkeley</li>
                        <li class="shared">Klang<span class="shared-pill">LRT3</span></li>
                      </ul>
                    </div>
                  </div>
                  <div class="source-box">Sources: Malay Mail (28 Nov 2017 Parliament reply) · Wikipedia (BRT Federal Line route map) · FMT (2017 median space)</div>
                """,
            },
            {
                "name": "06-federal-highway-ours",
                "theme": "t-sky",
                "lockup": "Federal Highway",
                "pill": "Toll-Free Since 2018",
                "alt": "3D render of the upgraded Federal Highway with dedicated median bus lanes, motorbike lanes, and green bike paths, noting the government owns the whole road since tolls ended 1 Jan 2018.",
                "html": """
                  <div>
                    <h2 class="h-xl">The Federal Highway is ours again. Let’s use it.</h2>
                    <p class="lead" style="margin-top: 8px;">
                      Tolls ended <strong>1 January 2018</strong> and the government got the entire road back. No concessionaire to fight — and LRT3 is already running.
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #14191f;">
                    <img src="/public/img/federal-highway.webp" alt="3D concept of Federal Highway with BRT and bike lanes" />
                    <span class="year-pill y36">ZERO BUILDINGS KNOCKED DOWN</span>
                  </div>
                  <div class="grid-2">
                    <div class="card-white" style="padding: 20px 22px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 24px; color: var(--lane-bus);">CYCLISTS WERE THERE FIRST</div>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">The side strip was built in the 1970s for <strong>bicycles and motorbikes</strong>. RM20M + 800 solar lights is upgrading it for motorbikes — cyclists deserve their own track back too.</p>
                    </div>
                    <div class="card-dark" style="padding: 20px 22px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 24px; color: var(--lane-moto);">NO NEW LAND NEEDED</div>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38; color: #d5dde5;">Works Ministry said in Dec 2025 buying land to widen Federal Highway costs too much. Repurposing space we already own starts tomorrow.</p>
                    </div>
                  </div>
                  <div class="source-box" style="background: rgba(255,255,255,0.75);">Sources: Malay Mail (Feb 2018) · The Star (Oct 2025 bike lane; Dec 2025 no upgrade; May 2026 RM20M solar lights)</div>
                """,
            },
            {
                "name": "07-guard-the-lane-history",
                "theme": "t-asphalt",
                "lockup": "40 Years of Lessons",
                "pill": "Enforcement Matters",
                "alt": "Timeline from early 1980s to 2026 showing KL bus lanes fail without enforcement, citing Paul Barter (2004), Meliti & Hamsa (2011), and Berita Harian (2026) reporting 1,300+ encroachers vs 23 DBKL fines.",
                "html": """
                  <div>
                    <div class="study-chip"><b>HISTORY &amp; DATA</b> · 1980s to 2026</div>
                    <h2 class="h-lg" style="color: #fff; margin-top: 12px;">This time, <span class="accent-yellow">guard the lane</span> with cameras on buses</h2>
                  </div>
                  <div style="background: #14191f; border-radius: 18px; padding: 14px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="tl-row">
                      <div class="tl-when">1980s</div>
                      <div style="font-size: 20px; line-height: 1.36;">KL tries a bus lane on Jalan Ipoh. Fades away because nobody enforces it. <span style="opacity:0.7;">(Paul Barter, NUS, 2004)</span></div>
                    </div>
                    <div class="tl-row">
                      <div class="tl-when">1997–2011</div>
                      <div style="font-size: 20px; line-height: 1.36;">Main-road bus lanes added; by 2011 researchers call them “almost non-existent” — weak enforcement listed #1. <span style="opacity:0.7;">(Meliti &amp; Hamsa, 2011)</span></div>
                    </div>
                    <div class="tl-row">
                      <div class="tl-when">2023</div>
                      <div style="font-size: 20px; line-height: 1.36;">Rapid Bus CEO: without clear lanes, they’d need <strong>41 extra buses</strong> just to maintain frequency. <span style="opacity:0.7;">(Malay Mail)</span></div>
                    </div>
                    <div class="tl-row">
                      <div class="tl-when" style="color: #ff9a9f;">2025</div>
                      <div style="font-size: 20px; line-height: 1.36;">Test cameras on 3 buses spot <strong>1,300+ encroachers</strong> on average — yet DBKL fines only <strong>23 drivers all year</strong> (3 paid). <span style="opacity:0.7;">(Berita Harian, 2026)</span></div>
                    </div>
                    <div class="tl-row">
                      <div class="tl-when" style="color: #5fcfa5;">2026–2027</div>
                      <div style="font-size: 20px; line-height: 1.36;">Newer guarded lanes doubled rush-hour bus speeds (<strong>10 → 20 km/h</strong>), saving 5–20 min. 47 km more planned. <span style="opacity:0.7;">(The Star, May 2026)</span></div>
                    </div>
                  </div>
                  <div class="card-yellow" style="padding: 18px 24px; font-size: 21px; font-weight: 800;">
                    FIX: Mount automated enforcement cameras on the buses themselves — fine encroachers automatically, delete all other photos the same day.
                  </div>
                """,
            },
            {
                "name": "08-cta",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Play in 3D",
                "alt": "Closing slide inviting readers to drive the bus in 3D (2026 jam vs 2036 bus lane) and walk through a median BRT stop at kakilima-my.vercel.app.",
                "html": """
                  <div class="road-sign-yellow" style="padding: 32px 36px;">
                    <h2 class="h-xl">Don’t take my word for it. Drive my bus.</h2>
                    <p style="margin-top: 12px; font-size: 25px; font-weight: 700; line-height: 1.35;">
                      Sit in the 2026 traffic jam, pick commuters up — then flip the switch to a dedicated 2036 bus lane and feel the difference.
                    </p>
                  </div>
                  <div class="card-dark" style="padding: 24px 26px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="flaps"><span>D</span><span>R</span><span>I</span><span>V</span><span>E</span><span>&nbsp;</span><span>M</span><span>Y</span><span>&nbsp;</span><span>B</span><span>U</span><span>S</span><span>&nbsp;</span><span>→</span></div>
                    <div class="grid-2" style="gap: 16px; flex: 1; margin-top: 16px;">
                      <div style="background: #20252b; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/drive.webp" alt="Drive my bus 3D preview" style="width: 100%; height: 230px; object-fit: cover;" />
                        <div style="padding: 14px 16px;">
                          <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">/3d/drive</div>
                          <div style="font-size: 18px; color: #cfd8e3;">Playable 3D bus simulator into KL</div>
                        </div>
                      </div>
                      <div style="background: #20252b; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/brt.webp" alt="Inside a BRT stop 3D preview" style="width: 100%; height: 230px; object-fit: cover;" />
                        <div style="padding: 14px 16px;">
                          <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">/3d/brt</div>
                          <div style="font-size: 18px; color: #cfd8e3;">Walk a BRT stop: flyover, crossing, or underpass</div>
                        </div>
                      </div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 14px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 31px;">kakilima-my.vercel.app/bring-back-brt</div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 10px; font-family: var(--font-display); font-weight: 900; font-size: 21px;">SAVE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },

    # =========================================================================
    # POST 03: SIDEWALK CURBS, 30 KM/H STREETS & OKU SAFETY
    # =========================================================================
    {
        "slug": "03-sidewalk-curbs-and-oku-safety",
        "title": "Sidewalk Curbs, 30 km/h Streets & Zero-Step OKU Safety",
        "topic_badge": "Sidewalk Curbs & OKU",
        "url_path": "/oku-safety",
        "summary": "MIROS zebra crossing study (74% don't yield), UWE/Sustrans continuous sidewalk curb study (91.7% yield), WHO 30 km/h survival science, FHWA/WHO road noise hierarchy, the 5-link OKU chain, and Singapore LTA benchmarks.",
        "caption": """Lintas dengan selamat dan tak harapkan nasib. Cross safely, and don’t count on luck. 🚸♿

A lift inside an LRT station means nothing if the sidewalk outside your house drops into a monsoon drain or disappears at every office driveway.

Here is what real road-safety studies show actually protects people on foot and wheels:
1️⃣ Zebra crossings (MIROS, The Borneo Post 2018): ~74% of Malaysian drivers do NOT give way at zebra crossings. Fix: teach yielding in every driving course, test, and licence renewal — AND raise the crossing.
2️⃣ Continuous sidewalk curbs (University of the West of England for Sustrans): Stop dropping the pavement for every driveway. Keep the sidewalk level so CARS climb up and over your path — drivers gave way 91.7% of the time!
3️⃣ Self-enforcing 30 km/h streets (WHO Managing Speed): Most pedestrians hit at 30 km/h survive; fatality risk spikes sharply between 40–50 km/h. Planters, narrower lanes & raised zebras are already being trialled outside Malaysian schools at RM200k–RM300k each (paultan.org, June 2026).
4️⃣ Road noise (US FHWA & WHO): Trees alone only cut 1–2 dB. Pair quieter asphalt, slower speeds & electric buses with a 1.2 m solid planted wall.
5️⃣ Copy Singapore (same rain, same heat — LTA 2025 / MOT 2022): 400 m sheltered walkways around every station (200 km added), 1,008 Green Man+ tap crossings for seniors & OKU, and lifts retrofitted onto 77 old footbridges.

Disabled Malaysians — groups like BEAT and OKU Rights Matter — should sign off every station & street design BEFORE it’s built, not after.

Full visual walkthrough at kakilima-my.vercel.app/oku-safety (link in bio).
Follow @kakijalankaki @kerjajalan @commute.ci @driving4dummies!

#KakiLima #OKUSafety #WalkableMalaysia #ContinuousSidewalk #RoadSafetyMY #MIROS #30kmh #AccessibleMalaysia #KualaLumpur #ShahAlam #UrbanDesign""",
        "sources": [
            "MIROS study (The Borneo Post, Feb 2018): ~74% of Malaysian drivers don't give way at zebra crossings",
            "University of the West of England (for Sustrans): 91.7% driver yield rate on continuous level sidewalks",
            "World Health Organization (WHO), Managing Speed: sharp fatality jump between 30 and 50 km/h",
            "paultan.org (June 2026): Malaysian slow school zone trials costing RM200,000–RM300,000 each",
            "US FHWA & WHO highway noise guidance: trees alone cut 1–2 dB; need 1.2 m solid wall + quiet asphalt",
            "Singapore LTA (2025): ~200 km sheltered walkways added since 2018 (400 m around every MRT)",
            "Singapore MOT (2022): 1,008 Green Man+ tap crossings; 77 footbridges retrofitted with lifts (+30 planned)",
            "Media Selangor (Aug & Dec 2026): OKU audit of LRT3; 87 km Selangor paths + 30 km planned for Shah Alam & Klang",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-white",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Sidewalks & OKU",
                "alt": "Title slide reading 'Cross safely, and don't count on luck' over a 3D render of a wheelchair user and stroller crossing a raised red zebra to a station.",
                "html": """
                  <div class="road-sign">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 20px; color: var(--lane-moto); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px;">
                      Deep Dive 03 · Sidewalk Curbs, Studies &amp; OKU Safety
                    </div>
                    <h1 class="h-hero" style="color: #fff;">Cross safely —<br /><span class="accent-yellow">don’t count on luck.</span></h1>
                    <p style="margin-top: 14px; font-size: 25px; line-height: 1.38; color: #e9f2ff; font-weight: 600;">
                      Why continuous sidewalk curbs, raised 30 km/h crossings, and a zero-step chain from your gate to your train seat change everything — backed by real studies.
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #14191f;">
                    <img src="/public/img/link-crossing.webp" alt="Wheelchair user and stroller crossing a raised crossing to a Malaysian station" />
                    <div class="img-caption-bar">OKU, a mum with a stroller, your nenek after knee surgery, you with a suitcase — it’s the exact same trip.</div>
                  </div>
                """,
            },
            {
                "name": "02-miros-zebra-study",
                "theme": "t-blue",
                "lockup": "Study 01 · MIROS",
                "pill": "Zebra Crossings",
                "alt": "Blue slide highlighting the MIROS study finding 74% of Malaysian drivers do not give way at zebra crossings, with a 3D render of cars stopping at a raised crossing.",
                "html": """
                  <div>
                    <div class="study-chip"><b>MALAYSIAN STUDY</b> · MIROS (The Borneo Post, 2018)</div>
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 112px; line-height: 0.92; color: var(--lane-moto); margin-top: 14px;">74%</div>
                    <h2 class="h-lg" style="color: #fff; margin-top: 6px;">of drivers don’t give way at zebra crossings.</h2>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #fff;">
                    <img src="/public/img/still-teach.webp" alt="Cars stopped on both sides of a raised zebra crossing" />
                    <span class="year-pill y36">RAISED CROSSING + DRIVER CULTURE</span>
                  </div>
                  <div class="card-white" style="padding: 24px 28px;">
                    <h3 style="font-size: 29px; color: var(--lane-bus);">Paint alone won’t stop a 1.5-tonne car</h3>
                    <p style="margin-top: 8px; font-size: 22px; line-height: 1.4;">
                      We need both <strong>design and habit</strong>: raise the crossing to pavement height so drivers physically slow down, and teach “let people pass, then move” in every driving lesson, road test, and licence renewal — not one slide forgotten by lunch.
                    </p>
                  </div>
                """,
            },
            {
                "name": "03-continuous-sidewalk-curb",
                "theme": "t-walk",
                "lockup": "Study 02 · Continuous Curbs",
                "pill": "UWE / Sustrans UK",
                "alt": "Sand-toned slide highlighting the UWE/Sustrans study showing 91.7% driver yield rate when sidewalks stay level across driveways so cars climb up and over them.",
                "html": """
                  <div>
                    <div class="study-chip"><b>UK FIELD STUDY</b> · Univ. of the West of England (Sustrans)</div>
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 108px; line-height: 0.92; color: var(--brand); margin-top: 14px;">91.7%</div>
                    <h2 class="h-lg" style="margin-top: 6px;">driver yield rate when cars climb the sidewalk.</h2>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #14191f;">
                    <img src="/public/img/still-sidewalk.webp" alt="Red car waiting at a continuous level sidewalk across an office driveway" />
                    <span class="year-pill y36">CONTINUOUS LEVEL SIDEWALK</span>
                  </div>
                  <div class="card-white" style="padding: 24px 28px; border: 3px solid #14191f;">
                    <h3 style="font-size: 29px;">Why curb cuts break the walk today</h3>
                    <p style="margin-top: 8px; font-size: 22px; line-height: 1.4;">
                      Today the pavement drops down at every office gate and driveway, telling pedestrians <em>you</em> are crossing the road. Flip it: <strong>keep the sidewalk flat and continuous</strong>, and force turning cars up a ramp. Drivers immediately feel like guests — and wheelchair wheels stay level.
                    </p>
                  </div>
                """,
            },
            {
                "name": "04-30kmh-who-study",
                "theme": "t-green",
                "lockup": "Study 03 · 30 km/h Streets",
                "pill": "WHO Managing Speed",
                "alt": "Green slide citing WHO Managing Speed survival data and Malaysia's RM200k–RM300k slow school zone trials, above a 3D render of a planter-narrowed 30 km/h city street.",
                "html": """
                  <div>
                    <div class="study-chip"><b>PUBLIC HEALTH DATA</b> · World Health Organization (WHO)</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 14px;">Build <span class="accent-yellow">30 km/h</span> into the road itself</h2>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #fff;">
                    <img src="/public/img/still-slow.webp" alt="Narrow 30 km/h street with planters bending the lane" />
                    <span class="year-pill y36">PLANTERS · TREES · RAISED ZEBRAS</span>
                  </div>
                  <div class="grid-2">
                    <div class="card-white" style="padding: 22px 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 27px; color: var(--signal);">WHY 30 KM/H? (WHO)</div>
                      <p style="margin-top: 8px; font-size: 20px; line-height: 1.38;">Most people struck at <strong>30 km/h survive</strong>. Stopping distances and fatality risk climb steeply between 40 and 50 km/h.</p>
                    </div>
                    <div class="card-dark" style="padding: 22px 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 27px; color: var(--lane-moto);">TRIALLED HERE NOW</div>
                      <p style="margin-top: 8px; font-size: 20px; line-height: 1.38; color: #dbe4ee;">Malaysia is expanding self-enforcing slow school zones at <strong>RM200k–RM300k each</strong> (paultan.org, June 2026).</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-noise-hierarchy",
                "theme": "t-asphalt",
                "lockup": "Study 04 · Acoustic Design",
                "pill": "US FHWA & WHO",
                "alt": "Dark slide showing the 6-layer road noise reduction hierarchy from US FHWA and WHO, explaining why trees alone only cut 1–2 dB and must be paired with a 1.2 m solid planted wall.",
                "html": """
                  <div>
                    <div class="study-chip"><b>NOISE ENGINEERING</b> · US FHWA &amp; WHO Guidance</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">Trees alone only cut <span class="accent-yellow">1–2 dB.</span></h2>
                    <p class="lead light-sub" style="margin-top: 8px;">Nobody wants to wait at a bus stop beside a roaring highway. Real silence stacks six fixes — strongest first:</p>
                  </div>
                  <div style="background: #14191f; border-radius: 18px; padding: 14px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="tl-row"><div class="tl-when">1. Source</div><div style="font-size: 21px;"><strong>Make less noise:</strong> 30–50 km/h speeds, electric buses &amp; noise cameras for illegal exhausts.</div></div>
                    <div class="tl-row"><div class="tl-when">2. Surface</div><div style="font-size: 21px;"><strong>Quieter asphalt</strong> so tyres don’t roar across the pavement.</div></div>
                    <div class="tl-row"><div class="tl-when">3. Barrier</div><div style="font-size: 21px;"><strong>1.2 m solid planted wall</strong> right beside the car lane — blocks tyre noise at ear level.</div></div>
                    <div class="tl-row"><div class="tl-when">4. Buffer</div><div style="font-size: 21px;"><strong>Distance &amp; earth banks</strong> — a green verge or linear park between road and homes.</div></div>
                    <div class="tl-row"><div class="tl-when">5. Echo</div><div style="font-size: 21px;"><strong>Acoustic panels</strong> under elevated highway decks to soak up bounce.</div></div>
                    <div class="tl-row"><div class="tl-when">6. Softscape</div><div style="font-size: 21px;"><strong>Trees, hedges &amp; water</strong> — lovely for shade &amp; mood, always paired with a solid wall.</div></div>
                  </div>
                  <div class="source-box">Sources: US Federal Highway Administration (FHWA) &amp; World Health Organization (WHO) environmental noise guidelines</div>
                """,
            },
            {
                "name": "06-oku-five-links",
                "theme": "t-white",
                "lockup": "Zero-Step OKU Chain",
                "pill": "5 Unbroken Links",
                "alt": "Five-step OKU accessibility chain showing Blender 3D renders of overview, station entrance ramp, covered bus bays, and level train boarding.",
                "html": """
                  <div>
                    <h2 class="h-lg">Front door to train seat: <span class="accent-blue">5 unbroken links</span></h2>
                    <p class="copy muted" style="margin-top: 6px;">Break even one link — an uncovered drain, a pole in the middle, a broken lift — and the whole trip ends for someone on wheels.</p>
                  </div>
                  <div class="grid-2" style="height: 410px; gap: 14px;">
                    <div class="ba-card"><img src="/public/img/link-overview.webp" alt="Overview of step-free station link" /><span class="year-pill y36">1–2. FLAT WALK + RAISED ZEBRA</span></div>
                    <div class="ba-card"><img src="/public/img/link-walk.webp" alt="Gentle covered main ramp to station door" /><span class="year-pill y36">3. ONE FRONT DOOR FOR ALL</span></div>
                    <div class="ba-card"><img src="/public/img/link-bus.webp" alt="Level bus interchange bays" /><span class="year-pill y-dark">4. LEVEL BUS BAYS + LIVE AUDIO</span></div>
                    <div class="ba-card"><img src="/public/img/link-platform.webp" alt="Level roll-on train boarding" /><span class="year-pill y-dark">5. ROLL-ON TRAIN FLOOR</span></div>
                  </div>
                  <div class="card-sunk" style="padding: 22px 26px; flex: 1; display: flex; flex-direction: column; justify-content: center;">
                    <ul class="bullet-list">
                      <li><span class="dot dot-bus"></span><span><strong>Two wheelchairs wide</strong>, covered drains, zero lamp posts blocking the path.</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>No hidden side ramps:</strong> one wide, gentle covered slope with yellow tactile strips straight to wide gates &amp; ground-floor staff counter.</span></li>
                      <li><span class="dot dot-bike"></span><span><strong>Platform flush with bus &amp; train floor</strong> — nobody should phone ahead for a portable ramp.</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "07-copy-singapore",
                "theme": "t-asphalt",
                "lockup": "Regional Proof",
                "pill": "Same Rain, Same Sun",
                "alt": "Three lessons from Singapore LTA and MOT (400 m sheltered walks, 1,008 Green Man+ tap crossings, 77 retrofitted footbridge lifts) plus local progress in Selangor.",
                "html": """
                  <div>
                    <div class="study-chip"><b>SAME CLIMATE, 1 HR AWAY</b> · Singapore LTA (2025) &amp; MOT (2022)</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">Three things Malaysia can <span class="accent-yellow">copy tomorrow</span></h2>
                  </div>
                  <div style="display: flex; flex-direction: column; gap: 16px; flex: 1;">
                    <div class="card-white" style="padding: 22px 26px; flex: 1; display: flex; align-items: center; gap: 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 56px; color: var(--lane-bus); min-width: 190px; line-height: 1;">200 km</div>
                      <div>
                        <h3 style="font-size: 27px;">A roof 400 m around every MRT</h3>
                        <p style="font-size: 20px; margin-top: 4px; line-height: 1.35;">Added since 2018 (LTA 2025). <strong>Copy it:</strong> start with 400 m around every LRT/MRT station here.</p>
                      </div>
                    </div>
                    <div class="card-white" style="padding: 22px 26px; flex: 1; display: flex; align-items: center; gap: 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 56px; color: var(--lane-bike); min-width: 190px; line-height: 1;">1,008</div>
                      <div>
                        <h3 style="font-size: 27px;">Green Man+ crossings that wait</h3>
                        <p style="font-size: 20px; margin-top: 4px; line-height: 1.35;">Seniors &amp; disabled tap a card for extra crossing time. <strong>Copy it:</strong> OKU cards &amp; MyKad already exist!</p>
                      </div>
                    </div>
                    <div class="card-white" style="padding: 22px 26px; flex: 1; display: flex; align-items: center; gap: 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 56px; color: #14191f; min-width: 190px; line-height: 1;">77+</div>
                      <div>
                        <h3 style="font-size: 27px;">Lifts retrofitted onto old jejantas</h3>
                        <p style="font-size: 20px; margin-top: 4px; line-height: 1.35;">77 done (+30 planned). <strong>Copy it:</strong> zero new footbridges without lifts; retrofit busiest old ones first.</p>
                      </div>
                    </div>
                  </div>
                  <div class="card-yellow" style="padding: 18px 24px; font-size: 19px; font-weight: 700; line-height: 1.38;">
                    <strong>Already starting here:</strong> Prasarana had OKU passengers audit an LRT3 station, and Selangor (87 km of paths) is adding 30 km more in Shah Alam &amp; Klang (Media Selangor, 2026).
                  </div>
                """,
            },
            {
                "name": "08-cta",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Ask The Users",
                "alt": "Closing slide quoting 'Ask the people who use it' and spotlighting BEAT, OKU Rights Matter, @kakijalankaki, @kerjajalan, and @commute.ci with link to kakilima-my.vercel.app/oku-safety.",
                "html": """
                  <div class="road-sign-yellow" style="padding: 34px 38px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px; text-transform: uppercase; letter-spacing: 0.06em;">NOTHING ABOUT US WITHOUT US</div>
                    <h2 class="h-xl" style="margin-top: 10px;">Ask the people who use it — before concrete is poured.</h2>
                    <p style="margin-top: 12px; font-size: 24px; font-weight: 700; line-height: 1.36;">
                      Disabled Malaysians should sign off every station, ramp, and pavement design before it’s built — not after.
                    </p>
                  </div>
                  <div class="card-dark" style="padding: 26px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 18px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 26px; color: var(--lane-moto);">WHO TO LISTEN TO &amp; FOLLOW IN MALAYSIA</div>
                    <div class="grid-2" style="gap: 14px; flex: 1;">
                      <div style="background: #fff; color: #0b3f94; padding: 22px 22px; border-radius: 14px; display: flex; flex-direction: column; justify-content: center;"><strong style="font-family: var(--font-display); font-size: 27px; display: block;">BEAT</strong><span style="font-size: 19px; color: #4c5763; margin-top: 6px; line-height: 1.35;">Barrier-free Environment &amp; Accessible Transport, co-founded by Christine Lee</span></div>
                      <div style="background: #fff; color: #0b3f94; padding: 22px 22px; border-radius: 14px; display: flex; flex-direction: column; justify-content: center;"><strong style="font-family: var(--font-display); font-size: 27px; display: block;">OKU Rights Matter</strong><span style="font-size: 19px; color: #4c5763; margin-top: 6px; line-height: 1.35;">Disability &amp; transit access as a legal duty, not charity</span></div>
                      <div style="background: #fff; color: #0b3f94; padding: 22px 22px; border-radius: 14px; display: flex; flex-direction: column; justify-content: center;"><strong style="font-family: var(--font-display); font-size: 27px; display: block;">@kakijalankaki</strong><span style="font-size: 19px; color: #4c5763; margin-top: 6px; line-height: 1.35;">Filming real walks to LRT stations (+ @kakijalankaki.jb)</span></div>
                      <div style="background: #fff; color: #0b3f94; padding: 22px 22px; border-radius: 14px; display: flex; flex-direction: column; justify-content: center;"><strong style="font-family: var(--font-display); font-size: 27px; display: block;">@commute.ci &amp; @kerjajalan</strong><span style="font-size: 19px; color: #4c5763; margin-top: 6px; line-height: 1.35;">Slow school zones, cycling lanes &amp; neighbourhood walk audits</span></div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; padding-top: 6px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 31px;">kakilima-my.vercel.app/oku-safety</div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 10px; font-family: var(--font-display); font-weight: 900; font-size: 21px;">SAVE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },
]
