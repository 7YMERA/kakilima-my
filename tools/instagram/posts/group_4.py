"""Topic Posts 11–13:
  11: The Scary One Is Coal — Nuclear & Clean Energy for Malaysia's Trains
  12: Barrier-Free Tolls (MLFF) & Fixing Who's Actually in Charge
  13: 40,000 ECRL Tickets, Made-in-Malaysia Trains, Recycling & Cost of Inaction
"""

from helpers import ae, make_promo_slide, make_reference_slide, make_visit_slide

POSTS_4 = [
    # =========================================================================
    # POST 11: NUCLEAR & CLEAN ENERGY FOR MALAYSIA'S TRAINS
    # =========================================================================
    {
        "slug": "11-nuclear-and-clean-energy",
        "title": "The Scary One Is Coal: Why I’d Run Malaysia’s Trains on Nuclear",
        "topic_badge": "Clean Energy & Nuclear",
        "url_path": "/nuclear-101",
        "page_name": "Nuclear Crash Course & Clean Energy",
        "summary": "Animated reactor cutaway, Peninsular Malaysia's 58.6% coal + 33.1% gas grid, 30–35% Rapid KL power cost, Our World in Data deaths/TWh (Coal 24.62 vs Nuclear 0.03), giant-kettle diagram, myth-busting (incl. Bangi's 1982 reactor), Lazard 2026 costs, and honest worries.",
        "check_files": ["app/clean-energy/page.tsx", "app/nuclear-101/page.tsx", "content/ideas.ts", "content/crash-course.ts"],
        "caption": """People hear “nuclear” and picture a glowing green disaster. Meanwhile the coal we burn every day kills quietly through the air. ⚡🚆

Electric trains are only as clean — and affordable — as the grid behind them:
• Peninsular Malaysia still ran on 58.6% coal and 33.1% gas in 2025 (The Star, Jan 2026 / Enerdata).
• Electricity makes up 30–35% of running costs for our MRT, LRT & Prasarana operators (Transport Minister, The Star Jan 2025).
• Peninsular electricity demand is projected to more than double from 22.6 GW (2027) to 49.8 GW (2050) (Energy Ministry / Asia Daily).

Swipe for the crash course & real data:
• Our World in Data (counting Chernobyl AND Fukushima!): Coal causes 24.62 deaths/TWh, Gas 2.82, Nuclear 0.03 — over 99% fewer deaths than coal!
• How it works: split uranium pellets → boil clean water → steam spins a turbine → powers trains 24/7 (even at 3 a.m. in the rain). The white cloud above cooling towers is water vapour.
• Myths busted: Reactor fuel is 3–5% enriched (cannot detonate like a 90% bomb — Smithsonian). All US commercial spent fuel since the 1950s fits on 1 football field <10 yards deep (US DOE).
• Did you know? Malaysia has ALREADY safely run a 1 MW research reactor in Bangi, Selangor since 1982 (40+ years — Bernama).
• Honest worries: Solar is much cheaper & faster right now (Lazard 2026: solar US$40–98/MWh vs new nuclear US$175–255/MWh), Finland’s Onkalo is the first permanent waste repository, and corruption would ruin any plant. Keep building solar NOW, demand an independent regulator, and publish all 4 national nuclear studies in full.

Visit Nuclear Crash Course at kakilima-my.vercel.app/nuclear-101 to take the 7-question True/False quiz!

#KakiLima #CleanEnergyMY #Nuclear101 #MalaysiaEnergy #DecarboniseMY #RailMalaysia #EnergyTransition #ScienceMY""",
        "sources": [
            ("The Star (Jan 2026) & Enerdata", "Peninsular Malaysia 58.6% coal & 33.1% gas (2025); national coal ~46%."),
            ("The Star (Jan 2025)", "Electricity is 30–35% of MRT, LRT & Prasarana running costs."),
            ("Energy Ministry / Asia Daily", "Peninsular demand projected 22.6 GW (2027) → 49.8 GW (2050); industry ~50%."),
            ("Our World in Data", "Deaths/TWh (accidents + air pollution): Coal 24.62, Gas 2.82, Nuclear 0.03; Fukushima 1 radiation vs 2,313 evacuation deaths."),
            ("Smithsonian & US DOE", "Reactor uranium is 3–5% enriched vs ~90% bombs; all US spent fuel fits on 1 football field <10 yds deep."),
            ("Bernama & IAEA PRIS", "Malaysian Nuclear Agency 1 MW Bangi reactor since 1982; 415 global reactors (63 building); UAE Barakah ~25%."),
            ("Utility Dive (Lazard 2026)", "LCOE per MWh: Solar $40–98, Gas $51–129, Coal $72–177, New Nuclear $175–255; 4 MY studies (Bernama/Malay Mail 2026)."),
        ],
        "slides": [
            {
                "name": "01-cover-reactor-motion",
                "theme": "t-sky-pale",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Clean Energy & Nuclear",
                "alt": "Animated slow-pan cover reading 'The scary one is coal. Nuclear is a kettle.' above a 3D cutaway of a nuclear reactor powering a Malaysian LRT train.",
                "video": {"mode": "pan", "src": "public/img/reactor.webp", "pan": "zoom_lr", "duration": 8.0, "slot": ".vslot"},
                "html": f"""
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 11 · Clean Power, Safety Data &amp; Myths {ae("26a1", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">The scary one is coal.<br /><span class="accent-yellow">Nuclear is a kettle.</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      Why I’d run Malaysia’s trains — and future factories — on nuclear alongside solar, backed by real energy &amp; safety numbers.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;background:#fff;">
                    <img src="/public/img/reactor.webp" alt="3D cutaway of nuclear plant powering train" />
                    <span class="year-pill y36">CUTAWAY · STEAM TURBINE → ELECTRIC TRAIN</span>
                  </div>
                """,
            },
            {
                "name": "02-malaysia-power-grid",
                "theme": "t-asphalt",
                "lockup": "Malaysia’s Grid Today",
                "pill": "Coal, Gas & Rail Bills",
                "alt": "Data slide showing Peninsular Malaysia runs on 58.6% coal and 33.1% gas, electricity is 30–35% of Rapid KL running costs, and Peninsular demand is projected to rise from 22.6 GW to 49.8 GW by 2050.",
                "html": """
                  <div>
                    <div class="study-chip"><b>MALAYSIA DATA</b> · The Star (2025–2026) &amp; Energy Ministry</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Electric trains are only as clean as <span class="accent-yellow">their grid.</span></h2>
                  </div>
                  <div class="card-white" style="padding:24px 28px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:25px;margin-bottom:12px;">PENINSULAR MALAYSIA ELECTRICITY MIX (2025)</div>
                    <div style="display:grid;grid-template-columns:58.6fr 33.1fr 8.3fr;gap:6px;height:58px;font-family:var(--font-display);font-weight:900;font-size:22px;">
                      <div style="background:#14191f;color:#fff;border-radius:8px;display:grid;place-items:center;">COAL 58.6%</div>
                      <div style="background:#4c5763;color:#fff;border-radius:8px;display:grid;place-items:center;">GAS 33.1%</div>
                      <div style="background:var(--lane-bike);color:#fff;border-radius:8px;display:grid;place-items:center;font-size:16px;">8%</div>
                    </div>
                    <p style="margin-top:10px;font-size:19px;color:var(--muted);">Across all of Malaysia (incl. hydro in Sarawak), coal is still ~46% (Enerdata). Every LRT trip currently burns fossil fuels.</p>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-yellow" style="padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:62px;line-height:0.95;">30–35%</div>
                        <h3 style="font-size:26px;margin-top:8px;">of Rapid KL’s running costs</h3>
                      </div>
                      <p style="font-size:20px;font-weight:700;line-height:1.38;">Transport Minister (Jan 2025): MRT, LRT &amp; Prasarana pay commercial tariffs. Give public transit a dedicated clean power rate.</p>
                    </div>
                    <div class="card-blue" style="padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:54px;color:var(--lane-moto);line-height:0.95;">22.6 → 49.8 GW</div>
                        <h3 style="font-size:26px;margin-top:8px;">Projected demand by 2050</h3>
                      </div>
                      <p style="font-size:20px;line-height:1.38;">Industry uses ~50% of Malaysia’s power (plus booming data centres). Factories &amp; trains need clean power at <strong>3 a.m. in the rain</strong>.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "03-deaths-per-twh",
                "theme": "t-white",
                "lockup": "Safety Comparison",
                "pill": "Our World in Data",
                "alt": "Bar chart from Our World in Data showing deaths per terawatt-hour of electricity (accidents + air pollution): Coal 24.62, Gas 2.82, Nuclear 0.03 (including Chernobyl and Fukushima).",
                "html": """
                  <div>
                    <div class="study-chip"><b>GLOBAL DATA</b> · Our World in Data (Safest Sources of Energy)</div>
                    <h2 class="h-xl" style="margin-top:12px;">Deaths for the exact same <span class="accent-blue">amount of electricity</span></h2>
                    <p class="lead muted" style="margin-top:8px;">Per terawatt-hour — counting BOTH major accidents (Chernobyl &amp; Fukushima) AND everyday air pollution:</p>
                  </div>
                  <div class="card-sunk" style="padding:30px 32px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="display:flex;flex-direction:column;gap:26px;">
                      <div>
                        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px;">
                          <span style="font-family:var(--font-display);font-weight:900;font-size:32px;">Coal</span>
                          <span style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--signal);">24.62</span>
                        </div>
                        <div class="bar-track" style="height:44px;"><div class="bar-fill" style="width:100%;background:#14191f;"></div></div>
                      </div>
                      <div>
                        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px;">
                          <span style="font-family:var(--font-display);font-weight:900;font-size:32px;">Natural Gas</span>
                          <span style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--muted);">2.82</span>
                        </div>
                        <div class="bar-track" style="height:44px;"><div class="bar-fill" style="width:11.5%;background:#4c5763;"></div></div>
                      </div>
                      <div>
                        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px;">
                          <span style="font-family:var(--font-display);font-weight:900;font-size:31px;color:var(--lane-bike);">Nuclear (incl. Chernobyl &amp; Fukushima)</span>
                          <span style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--lane-bike);">0.03</span>
                        </div>
                        <div class="bar-track" style="height:44px;"><div class="bar-fill" style="width:1.5%;background:var(--lane-bike);"></div></div>
                      </div>
                    </div>
                    <div class="card-dark" style="padding:20px 24px;font-size:21px;line-height:1.38;">
                      <strong class="accent-yellow">&gt;99% fewer deaths than coal</strong> and ~99% fewer than gas — right alongside wind and solar as the safest power ever made.
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-giant-kettle-and-myths",
                "theme": "t-white",
                "lockup": "True or False · Part 1",
                "pill": "Smithsonian · US DOE · OWID",
                "alt": "Nuclear boiling-water meme alongside three sourced fact-checks debunking the atomic bomb myth (3–5% vs 90%), glowing green liquid myth (solid pellets fit on 1 football field), and Fukushima death toll (1 radiation vs 2,313 evacuation).",
                "html": """
                  <div>
                    <h2 class="h-lg">How it works: <span class="accent-blue">boil water, spin a fan.</span><br />Three myths busted:</h2>
                  </div>
                  <div style="display:grid;grid-template-columns:340px 1fr;gap:20px;flex:1;">
                    <div class="img-contain" style="padding:8px;border-color:var(--border);">
                      <img src="/public/img/nuclear-meme.webp" alt="How people think nuclear works vs boiling water meme" />
                    </div>
                    <div style="display:flex;flex-direction:column;gap:14px;">
                      <div class="card-sunk" style="padding:18px 20px;border-left:8px solid var(--signal);flex:1;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--signal);">FALSE · “Can blow up like an atomic bomb”</div>
                        <p style="margin-top:6px;font-size:19px;line-height:1.36;">Reactor fuel is <strong>3–5%</strong> enriched; a bomb needs <strong>~90%</strong>. Chernobyl blew from steam &amp; fire, not nuclear detonation. (Smithsonian)</p>
                      </div>
                      <div class="card-sunk" style="padding:18px 20px;border-left:8px solid var(--lane-bus);flex:1;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-bus);">FALSE · “Waste is glowing green liquid”</div>
                        <p style="margin-top:6px;font-size:19px;line-height:1.36;">Used fuel is solid ceramic pellets. All US commercial spent fuel since the 1950s fits on <strong>1 football field, &lt;10 yds deep</strong>. (US DOE)</p>
                      </div>
                      <div class="card-sunk" style="padding:18px 20px;border-left:8px solid #14191f;flex:1;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;">FALSE · “Fukushima radiation killed thousands”</div>
                        <p style="margin-top:6px;font-size:19px;line-height:1.36;"><strong>1 death</strong> officially linked to radiation — panicked evacuation killed <strong>2,313</strong> via stress. Good planning matters! (OWID)</p>
                      </div>
                    </div>
                  </div>
                  <div class="card-yellow" style="padding:14px 22px;font-size:19px;font-weight:700;">
                    That white cloud rising above cooling towers? Literally clean water vapour — zero smoke.
                  </div>
                """,
            },
            {
                "name": "05-bangi-1982-and-world",
                "theme": "t-blue",
                "lockup": "True or False · Part 2",
                "pill": "Bangi Since 1982!",
                "alt": "Blue fact slide revealing Malaysia has operated a 1 MW research reactor in Bangi, Selangor since 1982 (40+ years), alongside 415 reactors worldwide and Malaysia's 4 national studies.",
                "html": """
                  <div>
                    <div class="study-chip"><b>TRUE FACT</b> · Bernama · IAEA · Malay Mail (2026)</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Malaysia has had a nuclear reactor for <span class="accent-yellow">40+ years.</span></h2>
                  </div>
                  <div class="card-yellow" style="padding:26px 28px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:32px;">BANGI, SELANGOR — RUNNING SINCE 1982</div>
                    <p style="margin-top:8px;font-size:22px;font-weight:700;line-height:1.38;">
                      The Malaysian Nuclear Agency has safely operated a 1 MW TRIGA research reactor (used for science &amp; isotopes, not homes) for over four decades.
                    </p>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-white" style="padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:56px;color:var(--lane-bus);line-height:0.95;">415</div>
                        <h3 style="font-size:26px;margin-top:8px;">Reactors running worldwide</h3>
                        <p style="margin-top:8px;font-size:20px;line-height:1.38;">Plus <strong>63 building</strong> (IAEA). The UAE went from zero to ~25% of its electricity with one 4-reactor plant (Barakah).</p>
                      </div>
                      <div style="font-size:16px;color:var(--muted);font-weight:700;">IAEA PRIS &amp; World Nuclear Assoc.</div>
                    </div>
                    <div class="card-dark" style="padding:24px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:44px;color:var(--lane-moto);line-height:0.95;">4 STUDIES</div>
                        <h3 style="font-size:26px;margin-top:8px;">Underway in Malaysia now</h3>
                        <p style="margin-top:8px;font-size:20px;line-height:1.38;color:#dbe4ee;">Oct 2026: Federal gov to decide after 4 studies (12 mo). Selangor is scouting coast from Kuala Langat to Sabak Bernam (no site picked).</p>
                      </div>
                      <div style="font-size:16px;color:#9aa4ad;font-weight:700;">Bernama &amp; Malay Mail (2026)</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "06-lazard-and-honest-worries",
                "theme": "t-asphalt",
                "lockup": "Honest Worries",
                "pill": "Lazard 2026 · Onkalo",
                "alt": "Dark slide comparing Lazard 2026 power costs (solar US$40–98/MWh vs new nuclear US$175–255/MWh) and addressing three valid worries: permanent waste burial, 9-year build time, and corruption.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">If you’re still worried, <span class="accent-yellow">good. So am I.</span></h2>
                    <p class="copy light-sub" style="margin-top:6px;">Being careful isn’t anti-science. Here are the real drawbacks you shouldn’t ignore:</p>
                  </div>
                  <div class="card-white" style="padding:22px 26px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:24px;color:var(--lane-bus);">LAZARD 2026 COST ESTIMATE (NEW BUILD PER MWH)</div>
                    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:12px;text-align:center;">
                      <div style="background:var(--sunk);padding:12px;border-radius:10px;"><strong style="color:var(--lane-bike);font-size:24px;display:block;">$40–98</strong>Solar (cheapest!)</div>
                      <div style="background:var(--sunk);padding:12px;border-radius:10px;"><strong style="font-size:24px;display:block;">$51–129</strong>Gas</div>
                      <div style="background:var(--sunk);padding:12px;border-radius:10px;"><strong style="font-size:24px;display:block;">$72–177</strong>Coal</div>
                      <div style="background:var(--lane-moto);padding:12px;border-radius:10px;"><strong style="font-size:24px;display:block;">$175–255</strong>New Nuclear</div>
                    </div>
                    <p style="margin-top:10px;font-size:18px;color:var(--muted);"><strong>Bottom line:</strong> Solar is far cheaper &amp; faster today — keep building solar NOW while studying nuclear for 24/7 power.</p>
                  </div>
                  <div class="grid-3" style="flex:1;">
                    <div class="card-glass" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-moto);">WASTE BURIAL</div>
                      <p style="margin-top:8px;font-size:19px;line-height:1.38;">True worry: most countries still store spent fuel on site. Finland’s <strong>Onkalo</strong> is the world’s first deep repository.</p>
                    </div>
                    <div class="card-glass" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-moto);">9-YEAR BUILD</div>
                      <p style="margin-top:8px;font-size:19px;line-height:1.38;">UAE’s first reactor took ~9 years &amp; ran over budget. Don’t pause solar waiting a decade for nuclear.</p>
                    </div>
                    <div class="card-glass" style="padding:20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-moto);">CORRUPTION RISK</div>
                      <p style="margin-top:8px;font-size:19px;line-height:1.38;">Demand an <strong>independent regulator</strong> that can shut plants down, plus 100% public contracts &amp; safety reports.</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Clean Energy & Nuclear",
                [
                    ("The Star (2025–26) & Enerdata", "Peninsula 58.6% coal, 33.1% gas; electricity is 30–35% of Rapid KL costs."),
                    ("Energy Ministry / Asia Daily", "Peninsular power demand projected 22.6 GW (2027) → 49.8 GW (2050)."),
                    ("Our World in Data", "Deaths/TWh: Coal 24.62, Gas 2.82, Nuclear 0.03; Fukushima 1 radiation vs 2,313 evacuation."),
                    ("Smithsonian & US DOE", "3–5% vs 90% enrichment; all US commercial spent fuel fits on 1 football field <10 yds deep."),
                    ("Bernama & IAEA PRIS", "Bangi 1 MW TRIGA reactor since 1982; 415 global reactors (63 building); UAE Barakah."),
                    ("Utility Dive (Lazard 2026)", "LCOE/MWh: Solar $40–98 vs Nuclear $175–255; 4 MY national studies (Bernama/Malay Mail 2026)."),
                ],
            ),
            make_visit_slide(
                "Nuclear Crash Course",
                "/nuclear-101",
                "Test what you know: 7 True/False questions.",
                "Every answer links directly to its primary source — plus our full Malaysian clean-energy page at /clean-energy.",
                [
                    ("/public/img/reactor.webp", "Nuclear 101 Quiz", "kakilima-my.vercel.app/nuclear-101"),
                    ("/public/img/klang.webp", "Clean Energy Page", "kakilima-my.vercel.app/clean-energy"),
                ],
                flap_text="NUCLEAR 101  ?",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 12: TOLLS (MLFF) & WHO'S ACTUALLY IN CHARGE?
    # =========================================================================
    {
        "slug": "12-tolls-mlff-and-governance",
        "title": "Barrier-Free Tolls (MLFF) & Fixing Who’s Actually in Charge",
        "topic_badge": "Tolls & Governance",
        "url_path": "/who-decides",
        "page_name": "Who’s In Charge? & Tolls",
        "summary": "Moving barrier-free toll gantry video, <6 weeks Batu Tiga demolition vs 20 years debating MLFF + PLUS ANPR Aug 2026, Florida −76% crash drop & Taiwan 319 gantries, Malaysia's fragmented transport org chart (door-to-train: NOBODY), LRT3 cost rollercoaster, and 6 guardrails for one independent Transport Commission.",
        "check_files": ["app/tolls/page.tsx", "app/who-decides/page.tsx"],
        "caption": """Batu Tiga & Sungai Rasau toll plazas were demolished in under SIX WEEKS. Yet camera tolls (MLFF) have been debated for TWENTY YEARS. 🚧📷

Why does every common-sense fix in Malaysian transport stall for decades? Because nobody is actually in charge of your whole trip.

Swipe for the receipts on barrier-free tolls AND governance:
1️⃣ Multi-Lane Free Flow (MLFF):
   • PLUS ANPR cameras ALREADY read plates along the North-South Expressway (Aug 2026, Malay Mail) — the barrier is still down!
   • Florida cut toll-plaza crashes by 76% after removing booths (Abuzwidah & Abdel-Aty, 2015). Taiwan’s 319 gantries shaved 5–30 min off trips.
   • Fair fixes: block road-tax renewal until unpaid tolls are cleared (learning from Pennsylvania’s US$229M leakage), delete plate photos once paid, and retrain booth workers years ahead.
2️⃣ Try finding the boss of your commute:
   • Trains & Rapid buses → MOF Inc. (Finance Ministry)
   • Licences → APAD (Transport Ministry)
   • Highways & tolls → Works Ministry
   • Pavements & city bus lanes → Your local council
   • Door-to-train trip → NOBODY.
3️⃣ Look at LRT3: RM9B (2015) → RM31.65B est. (2018) → cut to RM16.63B (5 stations shelved) → restored to RM21.93B (5 stations ready ~2031).
4️⃣ The fix: Don’t just revive SPAD (it sat under the PM’s Dept). Build ONE independent Transport Commission — bipartisan MP selection, a Parliament vote to cancel signed mega-projects, authority over station walks, and a 1-year Federal Highway pilot first.

Visit Who’s In Charge at kakilima-my.vercel.app/who-decides and /tolls for more!

#KakiLima #MLFF #TollsMalaysia #WhoDecides #LRT3 #TransportCommission #PublicTransportMY #GovernanceMY""",
        "sources": [
            ("Malay Mail (April 2018)", "Batu Tiga & Sungai Rasau toll booths demolished in <6 weeks (20 Feb – 31 Mar 2018)."),
            ("The Edge (2024–25) & Star (2026)", "MLFF RM3.46B plan; 13 of 33 highway firms pushed back; 20-year debate; overlapping contracts."),
            ("Malay Mail (Aug 2026)", "PLUS activates JustGo ANPR plate-reading cameras along North-South Expressway."),
            ("Abuzwidah & Abdel-Aty (2015)", "UCF study: Florida electronic tolling cut toll-plaza crashes by ~76%."),
            ("AmCham Taiwan / Harvard / WGAL", "Taiwan 319 gantries (−5–30 min); Mass Turnpike 1-weekend switch; PA US$229M unpaid toll audit."),
            ("The Star / FMT / Malay Mail (2017–26)", "MOF Inc. ownership; LRT3 RM9B→RM31.65B→RM16.63B→RM21.93B (~2031); SPAD under PM's Dept."),
        ],
        "slides": [
            {
                "name": "01-cover-tolls-video",
                "theme": "t-sky",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Moving 3D Gantry",
                "alt": "Animated 3D video cover showing traffic flowing smoothly beneath overhead camera toll gantries lined with trees and a bike path instead of toll booth queues.",
                "video": {"mode": "clip", "src": "public/video/tolls-loop.mp4", "speed": 1.0, "duration": 10.0, "slot": ".vslot"},
                "html": f"""
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 12 · Barrier-Free Tolls &amp; Governance {ae("1f4f7", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">Why do we still <span class="accent-yellow">stop to pay?</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      The cameras already work. So why has MLFF stalled 20 years — and why does nobody own your trip from door to train?
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/tolls.webp" alt="Overhead camera toll gantry with trees where toll plaza was" />
                    <span class="year-pill y36">LIVE 3D · CAMERAS UP · BOOTHS OUT</span>
                  </div>
                """,
            },
            {
                "name": "02-six-weeks-vs-20-years",
                "theme": "t-white",
                "lockup": "MLFF Timeline",
                "pill": "6 Weeks vs 20 Years",
                "alt": "Comparison showing Batu Tiga and Sungai Rasau toll plazas took under 6 weeks to remove in 2018, versus 20 years debating MLFF even after PLUS activated ANPR cameras in August 2026.",
                "html": """
                  <div>
                    <h2 class="h-xl">Building takes <span class="accent-green">&lt;6 weeks.</span><br />Deciding took <span class="accent-red">20 years.</span></h2>
                  </div>
                  <div class="grid-2">
                    <div class="card-green" style="padding:20px 22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--lane-moto);line-height:1;">&lt;6 WEEKS</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.36;">Demolishing Batu Tiga &amp; Sg Rasau toll booths took 20 Feb – <strong>31 Mar 2018</strong> (Malay Mail).</p>
                    </div>
                    <div class="card-dark" style="padding:20px 22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--lane-moto);line-height:1;">AUG 2026</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.36;color:#dbe4ee;">PLUS activated <strong>JustGo ANPR cameras</strong> on NSE — the camera tech ALREADY works here! The barrier is still down.</p>
                    </div>
                  </div>
                  <div class="card-sunk" style="padding:18px 26px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div class="tl-row"><div class="tl-when">Mid-2000s</div><div style="font-size:20px;">Works Minister first proposes barrier-free tolls (The Edge).</div></div>
                    <div class="tl-row"><div class="tl-when">2024</div><div style="font-size:20px;">RM3.46B single-system plan for 33 highways — <strong>13 companies say no</strong> (want own lanes 30% cheaper).</div></div>
                    <div class="tl-row"><div class="tl-when">2025–2026</div><div style="font-size:20px;">Ministry cites overlapping contracts &amp; says highway firms must agree among themselves first (The Star, Sept 2026).</div></div>
                  </div>
                """,
            },
            {
                "name": "03-global-toll-studies",
                "theme": "t-blue",
                "lockup": "Global Proof & Fair Fixes",
                "pill": "Safety & Privacy",
                "alt": "Real studies on barrier-free tolls: Florida crashes fell 76% (Abuzwidah & Abdel-Aty 2015), Taiwan 319 gantries saved 5–30 min, Mass Turnpike switched in 1 weekend, plus fair fixes for unpaid tolls, privacy, and staff.",
                "html": """
                  <div>
                    <div class="study-chip"><b>REAL STUDIES</b> · Florida (2015) · Taiwan · Massachusetts · PA</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Other places just did it — <span class="accent-yellow">and crashes plunged.</span></h2>
                  </div>
                  <div class="grid-3">
                    <div class="card-white" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:46px;color:var(--lane-bike);line-height:1;">−76%</div>
                      <h3 style="font-size:22px;margin-top:6px;">Florida Crashes</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Removing merge/brake booths cut plaza crashes ~76% (Abuzwidah &amp; Abdel-Aty, 2015).</p>
                    </div>
                    <div class="card-white" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:42px;color:var(--lane-bus);line-height:1;">5–30m</div>
                      <h3 style="font-size:22px;margin-top:6px;">Taiwan (319)</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Went distance-based e-tolling in 2013; most trips got 5–30 min faster (AmCham).</p>
                    </div>
                    <div class="card-white" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:42px;color:#14191f;line-height:1;">1 WKND</div>
                      <h3 style="font-size:22px;margin-top:6px;">Mass Turnpike</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Switched Oct 2016 — freeing plaza tarmac to straighten roads &amp; open land (Harvard Crimson).</p>
                    </div>
                  </div>
                  <div class="card-dark" style="padding:22px 26px;flex:1;display:flex;flex-direction:column;justify-content:center;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:24px;color:var(--lane-moto);margin-bottom:10px;">ANSWERING THE 4 REAL OBJECTIONS FAIRLY</div>
                    <ul class="bullet-list" style="gap:9px;">
                      <li style="font-size:19px;"><span class="dot dot-moto"></span><span><strong>“People won’t pay”</strong> (PA lost US$229M/yr): Block road-tax renewal until cleared; fix fake plates first.</span></li>
                      <li style="font-size:19px;"><span class="dot dot-moto"></span><span><strong>“Who pays RM3.46B?”</strong> Let each highway build its own under 1 national standard, 1 account &amp; 1 deadline.</span></li>
                      <li style="font-size:19px;"><span class="dot dot-moto"></span><span><strong>“Privacy &amp; booth jobs?”</strong> Delete plate photos once paid (court order only) + retrain staff years ahead!</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "04-find-the-boss",
                "theme": "t-asphalt",
                "lockup": "Who’s In Charge?",
                "pill": "Broken Org Chart",
                "alt": "Dark slide listing Malaysia's fragmented transport governance: trains & Rapid Bus under MOF Inc., licences under APAD, highways under Works Ministry, pavements under local councils, and 'door-to-train: NOBODY'.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">Now try to find the <span class="accent-yellow">boss of your commute.</span></h2>
                    <p class="lead light-sub" style="margin-top:8px;">Trains, buses, roads &amp; pavements all answer to different ministries:</p>
                  </div>
                  <div style="background:#14191f;border-radius:18px;padding:18px 30px;flex:1;display:flex;flex-direction:column;justify-content:space-between;border:2px solid rgba(255,255,255,0.16);">
                    <div style="display:grid;grid-template-columns:1.1fr 1fr;padding:16px 0;border-bottom:1px solid rgba(255,255,255,0.16);font-size:23px;">
                      <span style="color:#cfd8e3;">Trains &amp; Rapid buses</span><strong>Prasarana, MRT Corp, KTMB → MOF Inc.</strong>
                    </div>
                    <div style="display:grid;grid-template-columns:1.1fr 1fr;padding:16px 0;border-bottom:1px solid rgba(255,255,255,0.16);font-size:23px;">
                      <span style="color:#cfd8e3;">Licences &amp; rules</span><strong>APAD (Transport Ministry)</strong>
                    </div>
                    <div style="display:grid;grid-template-columns:1.1fr 1fr;padding:16px 0;border-bottom:1px solid rgba(255,255,255,0.16);font-size:23px;">
                      <span style="color:#cfd8e3;">Federal roads &amp; tolls</span><strong>Works Ministry</strong>
                    </div>
                    <div style="display:grid;grid-template-columns:1.1fr 1fr;padding:16px 0;border-bottom:1px solid rgba(255,255,255,0.16);font-size:23px;">
                      <span style="color:#cfd8e3;">Pavements &amp; city bus lanes</span><strong>Your city or town council</strong>
                    </div>
                    <div style="display:grid;grid-template-columns:1.1fr 1fr;padding:18px 0;font-family:var(--font-display);font-weight:900;font-size:34px;color:var(--lane-moto);">
                      <span>Door-to-train trip</span><span>NOBODY.</span>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-lrt3-rollercoaster",
                "theme": "t-yellow",
                "lockup": "Case Study · LRT3",
                "pill": "2015 → 2031",
                "alt": "Timeline of LRT3 Shah Alam Line showing costs bouncing from RM9B (2015) to RM31.65B (2018), cut to RM16.63B shelving 5 stations, and restored to RM21.93B with those 5 stations ready around 2031.",
                "html": """
                  <div>
                    <h2 class="h-xl">A 10-year train shouldn’t reset every election.</h2>
                    <p class="lead" style="margin-top:6px;font-weight:600;">Look at what happened to the Shah Alam Line (LRT3) across government changes:</p>
                  </div>
                  <div class="card-white" style="padding:16px 26px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div class="tl-row"><div class="tl-when">2015</div><div style="font-size:21px;">Approved for <strong>RM9 billion</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when">By 2018</div><div style="font-size:21px;">Estimate (with land, fees &amp; loans) balloons to <strong>RM31.65 billion</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when" style="color:var(--signal);">July 2018</div><div style="font-size:21px;">New government cuts it to <strong>RM16.63 billion</strong> — fewer trains, <strong>5 stations shelved</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when">2023</div><div style="font-size:21px;">Next government puts those 5 stations back.</div></div>
                    <div class="tl-row"><div class="tl-when" style="color:var(--lane-bike);">2026 → 2031</div><div style="font-size:21px;">Line opens June 2026 (<strong>RM21.93B total</strong>); the 5 stations built beside live tracks won’t be ready till ~<strong>2031</strong>.</div></div>
                  </div>
                  <div class="card-dark" style="padding:18px 24px;font-size:20px;line-height:1.38;">
                    <strong class="accent-yellow">Both sides can be right</strong> — cutting saved billions, and cutting deprived stations people needed. Signed 10-year transit shouldn’t flip-flop every election.
                  </div>
                """,
            },
            {
                "name": "06-independent-commission",
                "theme": "t-white",
                "lockup": "The Fix",
                "pill": "6 Guardrails",
                "alt": "Six rules for a truly independent Malaysian Transport Commission — explaining why we shouldn't simply revive SPAD (which sat under the PM's Department) and proposing a 1-year Federal Highway pilot first.",
                "html": """
                  <div>
                    <h2 class="h-lg">Don’t just revive SPAD.<br /><span class="accent-blue">Build one independent commission.</span></h2>
                    <p class="copy muted" style="margin-top:6px;">SPAD (2010–2018) sat under the PM’s Dept — never truly independent (Malay Mail, 2017). Pilot this on 1 road (KL→Klang) for 1 year first:</p>
                  </div>
                  <div class="grid-2" style="flex:1;gap:14px;">
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-bus);">
                      <h3 style="font-size:23px;">1. One boss above operators</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Prasarana, MRT Corp, KTMB, ETS, RTS &amp; buses share tickets, plans &amp; standards under one roof.</p>
                    </div>
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-bus);">
                      <h3 style="font-size:23px;">2. Zero political appointees</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Openly advertised seats; bipartisan MP committee picks qualified experts on fixed terms.</p>
                    </div>
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-bus);">
                      <h3 style="font-size:23px;">3. Minister gets a voice, not veto</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Ministers argue at the table; the commission reports publicly to Parliament every year.</p>
                    </div>
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-bus);">
                      <h3 style="font-size:23px;">4. Cancelling needs a vote</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Want to scrap or shrink a signed mega-project? Stand up and win a public vote in Parliament first.</p>
                    </div>
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-bike);">
                      <h3 style="font-size:23px;">5. Owns the station walk</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">A station isn’t finished until you can walk or roll to it — authority covers nearby pavements.</p>
                    </div>
                    <div class="card-sunk" style="padding:16px 20px;border-top:6px solid var(--lane-moto);">
                      <h3 style="font-size:23px;">6. Cameras with privacy limits</h3>
                      <p style="margin-top:6px;font-size:18px;line-height:1.35;">Bus &amp; toll cameras auto-fine encroachers; non-offender photos deleted same day.</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Tolls & Governance",
                [
                    ("Malay Mail (2018 & 2026)", "Batu Tiga/Sg Rasau booths gone in <6 weeks; PLUS JustGo ANPR live on NSE (Aug 2026)."),
                    ("The Edge & The Star (2024–26)", "RM3.46B MLFF plan, 13 highway pushbacks, 20-year debate; MOF Inc. transit ownership."),
                    ("Abuzwidah & Abdel-Aty (2015)", "UCF study: Florida barrier-free tolling cut toll-plaza crashes by ~76%."),
                    ("AmCham / Harvard / WGAL", "Taiwan 319 gantries (−5–30 min); Mass Turnpike 1-weekend switch; PA US$229M unpaid toll audit."),
                    ("Malay Mail / NST / Star (2026)", "LRT3 cost timeline RM9B → RM31.65B → RM16.63B → RM21.93B (5 stations ~2031)."),
                    ("FMT & Malay Mail (2017–25)", "SPAD flaws under PM's Dept; mobility commission governance reform."),
                ],
            ),
            make_visit_slide(
                "Who’s In Charge? & Tolls",
                "/who-decides",
                "Try it on one road first: KL → Klang.",
                "See the 3D toll-booth-to-camera transformation at /tolls and the full Transport Commission blueprint at /who-decides.",
                [
                    ("/public/img/tolls.webp", "Barrier-Free Tolls (/tolls)", "Watch booths turn into gantries & trees"),
                    ("/public/img/brt.webp", "1-Year Federal Hwy Pilot", "Test the commission on one corridor"),
                ],
                flap_text="WHO DECIDES? →",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 13: ECRL DEMAND, MADE-IN-MALAYSIA TRAINS, RECYCLING & COST OF INACTION
    # =========================================================================
    {
        "slug": "13-ecrl-local-trains-recycling-and-cost",
        "title": "40,000 ECRL Tickets, Made-in-Malaysia Trains & What Doing Nothing Costs",
        "topic_badge": "Economy & Big Ideas",
        "url_path": "/worth-it",
        "page_name": "Is It Worth It? & Big Ideas",
        "summary": "Moving Klang Valley 3D flyover cover, ECRL launch demand (40k in 3 hrs, 120k in week 1), building train parts locally with Proton/Perodua/SMH Rail/Hulu Selangor, Kitar Semula mall & LRT drop-off walls, the bill for doing nothing (RM30B crashes, RM20B jams, RM612/mo), and 2nd car vs My50 (RM15,600/yr saved).",
        "check_files": ["app/page.tsx", "app/worth-it/page.tsx", "components/CarCost.tsx", "content/ideas.ts", "data/advocates.ts"],
        "caption": """“Who’s going to pay for all this?” We already are — in crashes, jams, and car loans. 💸🚆

Swipe for proof Malaysians WANT trains, how we can build train parts here at home, recycling where you shop, and the real bill for staying car-first:
1️⃣ ECRL proof of demand (Dec 2026): Nearly 40,000 tickets sold in 3 hours (NST), 72,646 by midnight, and 120,000 in 7 days (Malay Mail) — plus 16 extra holiday trips (+6,800 seats, The Vibes). Give people a jam-free way to balik kampung and they take it!
2️⃣ Build train parts in Malaysia: Prasarana waits 8–12 months for critical overseas parts, and 26 new China trains won’t start arriving till March 2029 (NST Oct 2026). Pair Proton & Perodua’s supply chains with SMH Rail & Selangor’s new Hulu Selangor rail hub (like South Korea’s Hyundai Rotem).
3️⃣ Recycle where you shop: National recycling hit 37.9% (Asia News Network 2026). Put Kitar Semula drop-off walls paying cash/points at every mall & LRT — like Singapore’s 1,000+ deposit machines within 5 min of >90% of HDBs (NEA).
4️⃣ The bill for doing nothing:
   • RM30B/year lost to road crashes — 6,537 Malaysians killed in 2025 (~18/day, Works Ministry / The Star).
   • RM20B/year lost to Klang Valley jams — 250M+ hours (World Bank).
   • RM612/month average household transport spend — 11% of RM5,566 (DOSM 2024).
   • Dropping a RM1,350/month example 2nd car (RM16,200/yr) for a My50 pass (RM600/yr) keeps RM15,600/year in a family’s pocket!

Visit Is It Worth It at kakilima-my.vercel.app/worth-it to try the 2nd-car calculator & check every source!

#KakiLima #ECRL #MadeInMalaysia #KitarSemula #WorthIt #CarCostMY #My50 #PublicTransportMY #MalaysiaEconomy""",
        "sources": [
            ("NST / Malay Mail / The Vibes (Dec 2026)", "ECRL 40,000 tickets in 3 hrs, 72,646 by midnight, 120,000 in 7 days, +6,800 holiday seats."),
            ("NST (Oct 2026) & Railway Gazette", "Prasarana waits 8–12 months for parts; 26 trains Mar 2029; SMH Rail & Hulu Selangor rail hub."),
            ("Asia News Net / Star / NEA SG", "37.9% MY recycling; Selangor 100 AI machines; Singapore 1,000+ deposit machines (>90% HDBs)."),
            ("The Star (Aug 2026)", "Works Ministry upper estimate RM30B/yr crash losses; 6,537 road deaths in 2025 (~18/day)."),
            ("World Bank (FMT Sept 2025)", "RM20B/yr upper estimate & 250M+ hours lost to Klang Valley traffic jams."),
            ("DOSM (2024) & TfL / APTA", "11% of RM5,566 household spend = RM612/mo; TfL +40% local spend; APTA US$5/$1 multiplier."),
        ],
        "slides": [
            {
                "name": "01-cover-klang-valley-video",
                "theme": "t-yellow",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Moving 3D Valley",
                "alt": "Bold yellow animated cover reading 'Who's going to pay? We already are.' above a 3D flyover video of the Klang Valley transitioning between 2026 and 2036.",
                "video": {"mode": "clip", "src": "public/video/klang-valley.mp4", "speed": 1.0, "duration": 10.0, "slot": ".vslot"},
                "html": f"""
                  <div class="road-sign-dark" style="padding:30px 34px;">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 13 · ECRL, Local Industry, Recycling &amp; Costs {ae("1f4b8", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">“Who’s going to pay?” <span class="accent-yellow">We already are.</span></h1>
                    <p style="margin-top:14px;font-size:24px;line-height:1.38;color:#dbe4ee;font-weight:600;">
                      Proof Malaysians want trains, building parts here at home, recycling where you shop — and the real bill for staying car-first.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/klang.webp" alt="3D Klang Valley map comparing 2026 and 2036" />
                    <span class="year-pill y36">3D FLYOVER · SHAH ALAM → KL</span>
                  </div>
                """,
            },
            {
                "name": "02-ecrl-demand-proof",
                "theme": "t-yellow",
                "lockup": "Intercity Rail Demand",
                "pill": "December 2026",
                "alt": "Yellow bar chart showing ECRL ticket sales in December 2026: 40,000 in 3 hours (NST), 72,646 by midnight, and 120,000 in 7 days (Malay Mail), plus 6,800 extra holiday seats.",
                "html": """
                  <div>
                    <div class="study-chip"><b>REAL DEMAND</b> · NST, Malay Mail &amp; The Vibes (Dec 2026)</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:112px;line-height:0.9;margin-top:14px;">40,000</div>
                    <h2 class="h-lg" style="margin-top:8px;">ECRL tickets sold in the first 3 hours.</h2>
                    <p class="copy" style="margin-top:8px;font-weight:600;">Given a jam-free way to balik kampung and actually enjoy the scenery, Malaysians queued online immediately.</p>
                  </div>
                  <div class="card-white" style="padding:24px 28px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="display:flex;flex-direction:column;gap:18px;">
                      <div>
                        <div style="display:flex;justify-content:space-between;font-size:22px;font-weight:800;margin-bottom:6px;"><span>After 3 hours (NST)</span><span>40,000</span></div>
                        <div class="bar-track" style="height:32px;"><div class="bar-fill" style="width:33.3%;background:#14191f;"></div></div>
                      </div>
                      <div>
                        <div style="display:flex;justify-content:space-between;font-size:22px;font-weight:800;margin-bottom:6px;"><span>By midnight · 12 hours (Malay Mail)</span><span>72,646</span></div>
                        <div class="bar-track" style="height:32px;"><div class="bar-fill" style="width:60.5%;background:var(--lane-bus);"></div></div>
                      </div>
                      <div>
                        <div style="display:flex;justify-content:space-between;font-size:22px;font-weight:800;margin-bottom:6px;"><span>After 7 days (Malay Mail)</span><span>120,000</span></div>
                        <div class="bar-track" style="height:32px;"><div class="bar-fill" style="width:100%;background:var(--signal);"></div></div>
                      </div>
                    </div>
                    <p style="font-size:19px;color:var(--muted);font-weight:600;">
                      Plus 16 extra holiday trips (+6,800 seats, The Vibes). Honest caveat: launch had up to 30% off — real success needs timed buses &amp; homes at every station!
                    </p>
                  </div>
                """,
            },
            {
                "name": "03-build-trains-here",
                "theme": "t-blue",
                "lockup": "Local Rail Industry",
                "pill": "Proton · Perodua · SMH",
                "alt": "Animated slow-pan render of a Malaysian factory assembling trains alongside cars, explaining Prasarana's 8–12 month parts wait and Selangor's Hulu Selangor rail hub.",
                "video": {"mode": "pan", "src": "public/img/trains-here.webp", "pan": "zoom_lr", "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">Let Proton &amp; Perodua help <span class="accent-yellow">build our trains.</span></h2>
                    <p class="copy" style="margin-top:6px;color:#e8f1ff;">When trains break, we wait months for overseas parts. Malaysia already runs world-class auto factories &amp; suppliers.</p>
                  </div>
                  <div class="img-frame vslot" style="height:355px;border:4px solid #fff;background:#fff;">
                    <img src="/public/img/trains-here.webp" alt="Kereta Api Buatan Malaysia factory" />
                    <span class="year-pill y36">KERETA API BUATAN MALAYSIA</span>
                  </div>
                  <div class="grid-2" style="flex:1;">
                    <div class="card-dark" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:36px;color:var(--lane-moto);line-height:1;">8–12 MOS</div>
                      <p style="margin-top:8px;font-size:18px;line-height:1.36;color:#dbe4ee;">Wait for critical Rapid KL spare parts (Prasarana, NST Oct 2026). 26 new China trains start arriving <strong>Mar 2029</strong>.</p>
                    </div>
                    <div class="card-white" style="padding:18px 20px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-bus);">ALREADY STARTED</div>
                      <p style="margin-top:8px;font-size:18px;line-height:1.36;"><strong>SMH Rail</strong> built a locomotive for Tanzania; Sept 2026 Selangor launched a <strong>Hulu Selangor rail hub</strong> near Proton &amp; Perodua (NST). Think Hyundai Rotem!</p>
                    </div>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Honest Note</span>
                    <span>A 30-year certified train isn’t a big car — start with local parts, seats &amp; doors led by rail engineers.</span>
                  </div>
                """,
            },
            {
                "name": "04-recycle-where-you-shop",
                "theme": "t-green",
                "lockup": "Everyday Sustainability",
                "pill": "Kitar Semula",
                "alt": "Animated slow-pan render of a covered Kitar Semula recycling wall outside a mall entrance citing Malaysia's 37.9% rate, Selangor's 100 AI machines, and Singapore's 1,000+ deposit machines.",
                "video": {"mode": "pan", "src": "public/img/recycling.webp", "pan": "zoom_rl", "duration": 8.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-xl" style="color:#fff;">Recycle where you <span class="accent-yellow">already shop.</span></h2>
                    <p class="lead" style="margin-top:6px;color:#e6fff5;">I drove across town to IPC Mutiara Damansara to recycle old clothes — and it was packed. People WILL recycle if drop-offs are close.</p>
                  </div>
                  <div class="img-frame vslot" style="height:375px;border:4px solid #fff;background:#fff;">
                    <img src="/public/img/recycling.webp" alt="Kitar Semula recycling wall at mall entrance" />
                    <span class="year-pill y36">MALLS &amp; LRT · DROP-OFF WALLS</span>
                  </div>
                  <div class="grid-3" style="flex:1;">
                    <div class="card-white" style="padding:16px 18px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:38px;color:var(--lane-bike);line-height:1;">37.9%</div>
                      <p style="margin-top:6px;font-size:18px;line-height:1.34;">Malaysia’s recycling rate rose from 35.38% (2023) → 37.9% (2024) (Asia News Net).</p>
                    </div>
                    <div class="card-white" style="padding:16px 18px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:32px;color:var(--lane-bus);line-height:1;">SELANGOR + LRT</div>
                      <p style="margin-top:6px;font-size:18px;line-height:1.34;">100 AI payout machines in Selangor + point machines at Masjid Jamek &amp; KLCC LRT (The Star).</p>
                    </div>
                    <div class="card-yellow" style="padding:16px 18px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:32px;line-height:1;">1,000+ IN SG</div>
                      <p style="margin-top:6px;font-size:18px;font-weight:700;line-height:1.34;">Singapore 10¢ machines sit within 5 min of &gt;90% of HDBs (NEA). Add clothes too!</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-bill-for-doing-nothing",
                "theme": "t-asphalt",
                "lockup": "Is It Worth It?",
                "pill": "Cost of Inaction",
                "alt": "Three stark data cards showing Malaysia's cost of doing nothing: RM30B/year lost to road crashes (6,537 deaths in 2025), RM20B/year lost to Klang Valley jams (250M+ hours), and RM612/month household transport spend.",
                "html": """
                  <div>
                    <div class="study-chip"><b>PUBLIC DATA</b> · Works Ministry · World Bank · DOSM (2024)</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">The bill for <span class="accent-yellow">doing nothing</span></h2>
                    <p class="copy light-sub" style="margin-top:6px;">Staying car-first isn’t free. (Don’t add these up — some overlap, and no plan gets any of them to zero.)</p>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:16px;flex:1;">
                    <div class="card-white" style="padding:24px 28px;flex:1;display:flex;align-items:center;gap:28px;">
                      <div style="min-width:245px;flex-shrink:0;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:62px;color:var(--signal);line-height:0.95;">RM30B</div>
                        <div style="font-family:var(--font-display);font-weight:800;font-size:21px;color:var(--muted);margin-top:4px;">PER YEAR</div>
                      </div>
                      <div>
                        <h3 style="font-size:27px;">Lost to road crashes</h3>
                        <p style="font-size:20px;margin-top:4px;line-height:1.36;">Works Minister’s upper figure (The Star, Aug 2026). <strong>6,537 people killed in 2025</strong> — ~18 Malaysians every single day.</p>
                      </div>
                    </div>
                    <div class="card-white" style="padding:24px 28px;flex:1;display:flex;align-items:center;gap:28px;">
                      <div style="min-width:245px;flex-shrink:0;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:62px;color:var(--lane-bus);line-height:0.95;">RM20B</div>
                        <div style="font-family:var(--font-display);font-weight:800;font-size:21px;color:var(--muted);margin-top:4px;">PER YEAR</div>
                      </div>
                      <div>
                        <h3 style="font-size:27px;">Lost to Klang Valley jams</h3>
                        <p style="font-size:20px;margin-top:4px;line-height:1.36;">World Bank upper estimate (FMT, 2025): over <strong>250 million hours</strong> of Malaysians’ lives burnt behind brake lights.</p>
                      </div>
                    </div>
                    <div class="card-yellow" style="padding:24px 28px;flex:1;display:flex;align-items:center;gap:28px;">
                      <div style="min-width:245px;flex-shrink:0;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:62px;line-height:0.95;">RM612</div>
                        <div style="font-family:var(--font-display);font-weight:800;font-size:21px;opacity:0.8;margin-top:4px;">PER MONTH</div>
                      </div>
                      <div>
                        <h3 style="font-size:27px;">Average household transport spend</h3>
                        <p style="font-size:20px;margin-top:4px;font-weight:700;line-height:1.36;">11% of the RM5,566 average Malaysian household monthly budget (DOSM 2024 survey).</p>
                      </div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "06-second-car-math",
                "theme": "t-white",
                "lockup": "Household Budget",
                "pill": "2nd Car vs My50",
                "alt": "Receipt-style breakdown comparing an example second car costing RM1,350/month (RM16,200/year) against a RM50/month My50 pass (RM600/year), saving RM15,600/year, plus honest note on costing.",
                "html": """
                  <div>
                    <h2 class="h-xl">What does your <span class="accent-blue">second car</span> really cost?</h2>
                    <p class="lead muted" style="margin-top:6px;">Example numbers (not averages — plug your own in on the site!). Nobody should need a car just to hold a job:</p>
                  </div>
                  <div class="grid-2" style="align-items:stretch;flex:1;">
                    <div class="card-sunk" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;border:3px solid var(--border);">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:28px;">EXAMPLE 2ND CAR</div>
                        <div style="margin-top:14px;">
                          <div class="receipt-row"><span>Car loan</span><b>RM700/mo</b></div>
                          <div class="receipt-row"><span>Petrol</span><b>RM250/mo</b></div>
                          <div class="receipt-row"><span>Tolls &amp; parking</span><b>RM200/mo</b></div>
                          <div class="receipt-row"><span>Insurance, tax, repairs</span><b>RM200/mo</b></div>
                        </div>
                      </div>
                      <div class="receipt-total">
                        <span>Per year</span>
                        <span class="accent-red">RM16,200</span>
                      </div>
                    </div>
                    <div class="card-dark" style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
                      <div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--lane-moto);">SWAP FOR ONE MY50 PASS</div>
                        <p style="margin-top:12px;font-size:21px;line-height:1.4;color:#dbe4ee;">
                          Unlimited Rapid KL trains, buses &amp; Sunway BRT for <strong>RM50/month</strong> (RM600/year).
                        </p>
                      </div>
                      <div style="background:var(--lane-moto);color:#14191f;border-radius:16px;padding:22px;">
                        <div style="font-family:var(--font-display);font-weight:900;font-size:21px;">YOU’D KEEP EVERY YEAR</div>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:64px;line-height:1;margin-top:4px;">RM15,600</div>
                      </div>
                      <p style="font-size:18px;color:#9aa4ad;">Honest note: I haven’t costed the whole 10-year plan — start with paint, kerbs &amp; 1 corridor, publish receipts, then scale.</p>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "Economy & Big Ideas",
                [
                    ("NST / Malay Mail / Vibes (2026)", "ECRL 40k tickets in 3 hrs, 72,646 by midnight, 120k in 7 days, +6,800 holiday seats."),
                    ("NST (Sept–Oct 2026)", "Prasarana 8–12 mo parts wait; 26 trains Mar 2029; Selangor Hulu Selangor rail hub."),
                    ("Asia News Net / Star / NEA SG", "37.9% MY recycling; Selangor 100 AI machines; Singapore 1,000+ deposit machines."),
                    ("The Star (Aug 2026)", "RM30B/yr socio-economic crash losses; 6,537 Malaysian road deaths in 2025."),
                    ("World Bank (FMT Sept 2025)", "RM20B/yr & 250M+ hours lost to Klang Valley congestion."),
                    ("DOSM (2024) & TfL / APTA", "11% of RM5,566 household spend = RM612/mo; TfL +40% local spend; APTA economic return."),
                ],
            ),
            make_visit_slide(
                "Is It Worth It?",
                "/worth-it",
                "Plug your own second-car numbers into the calculator.",
                "See what your family keeps every year, explore all Big Ideas at /ideas, and follow Malaysian transit advocates.",
                [
                    ("/public/img/drive.webp", "Drive My Bus", "/3d/drive"),
                    ("/public/img/play.webp", "Build a 36m Street", "/3d/play"),
                    ("/public/img/klang.webp", "Fly Klang Valley", "/3d/klang-valley"),
                ],
                flap_text="IS IT WORTH IT",
            ),
            make_promo_slide(),
        ],
    },
]
