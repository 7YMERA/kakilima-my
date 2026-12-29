"""Topic Posts 07–09: Nuclear & Clean Energy, Tolls MLFF & Governance, Intercity/Local Trains & Cost of Inaction."""

POSTS_C = [
    # =========================================================================
    # POST 07: NUCLEAR & CLEAN ENERGY FOR MALAYSIA'S TRAINS
    # =========================================================================
    {
        "slug": "07-nuclear-and-clean-energy",
        "title": "The Scary One Is Coal: Why I’d Run Malaysia’s Trains on Nuclear",
        "topic_badge": "Clean Energy & Nuclear",
        "url_path": "/clean-energy",
        "summary": "Peninsula Malaysia's 58.6% coal + 33.1% gas grid, electricity as 30–35% of Rapid KL costs, Our World in Data deaths per TWh (Coal 24.62 vs Nuclear 0.03), giant-kettle cutaway, 7 myth-busting facts (including Bangi's 1982 reactor), Lazard 2026 costs, and honest worries.",
        "caption": """People hear “nuclear” and picture a glowing green disaster. Meanwhile the coal we burn every day kills quietly through the air. ⚡🚆

Electric trains are only as clean — and as cheap to run — as the power behind them:
• Peninsular Malaysia still ran on 58.6% coal and 33.1% gas in 2025 (The Star, Jan 2026 / Enerdata).
• Electricity makes up 30–35% of running costs for our MRT, LRT & Prasarana operators (Transport Minister, The Star Jan 2025).
• Peninsular electricity demand is projected to more than double from 22.6 GW (2027) to 49.8 GW (2050) (Energy Ministry / Asia Daily).

Swipe for the crash course & real data:
• Our World in Data (counting Chernobyl AND Fukushima!): Coal causes 24.62 deaths per TWh, Gas 2.82, Nuclear 0.03 — over 99% fewer deaths than coal!
• How it works: split uranium pellets → boil clean water → steam spins a turbine → generator powers trains 24/7 (even at 3 a.m. in the rain). The white cloud above cooling towers is literally water vapour.
• Myths busted: Reactor fuel is 3–5% enriched (cannot explode like a 90% atomic bomb — Smithsonian). Waste is solid pellets, not green liquid (all US spent fuel since the 1950s fits on 1 football field <10 yards deep — US DOE).
• Did you know? Malaysia has ALREADY safely operated a 1 MW research reactor in Bangi, Selangor since 1982 — over 40 years! (Bernama)
• Honest worries: Solar is cheaper & faster to build today (Lazard 2026: solar US$40–98/MWh vs new nuclear US$175–255/MWh), permanent waste burial is still rare (Finland’s Onkalo is first), and corruption would ruin any plant. So keep building solar NOW, demand an independent regulator, and publish all 4 national nuclear studies & contracts in full.

Take the 7-question True/False quiz at kakilima-my.vercel.app/nuclear-101 (link in bio).

#KakiLima #CleanEnergyMY #Nuclear101 #MalaysiaEnergy #DecarboniseMY #RailMalaysia #EnergyTransition #NETR #ScienceMY""",
        "sources": [
            "The Star (Jan 2026) & Enerdata: Peninsular Malaysia 58.6% coal, 33.1% gas (2025); national coal ~46%",
            "The Star (Jan 2025): Electricity is 30–35% of MRT/LRT/Prasarana running costs",
            "Energy Ministry / Asia Daily & BMI (2024): Peninsular demand 22.6 GW (2027) → 49.8 GW (2050); industry ~50%",
            "Our World in Data: Deaths/TWh (accidents + air pollution) — Coal 24.62, Gas 2.82, Nuclear 0.03; Fukushima 1 radiation death vs 2,313 evacuation deaths",
            "Smithsonian Magazine: Power reactor uranium is 3–5% enriched vs ~90% for weapons",
            "US Department of Energy: All US spent nuclear fuel since 1950s fits on 1 football field <10 yards deep",
            "Bernama & Wikipedia: Malaysian Nuclear Agency 1 MW research reactor in Bangi running since 1982",
            "IAEA PRIS & World Nuclear Association: 415 reactors running, 63 under construction; UAE Barakah ~25% of electricity",
            "Utility Dive (Lazard 2026 LCOE): New nuclear US$175–255/MWh vs coal $72–177, gas $51–129, solar $40–98",
            "Bernama (Oct 2026) & Malay Mail (Nov 2026): 4 national studies underway; Selangor coast scouting",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-sky-pale",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Clean Energy & Nuclear",
                "alt": "Title slide reading 'The scary one is coal. Nuclear is a giant kettle.' above a 3D cutaway of a nuclear plant powering an LRT train.",
                "html": """
                  <div class="road-sign">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 20px; color: var(--lane-moto); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px;">
                      Deep Dive 07 · Clean Power, Safety Data &amp; Myths
                    </div>
                    <h1 class="h-hero" style="color: #fff;">The scary one is coal.<br /><span class="accent-yellow">Nuclear is a kettle.</span></h1>
                    <p style="margin-top: 14px; font-size: 25px; line-height: 1.38; color: #e9f2ff; font-weight: 600;">
                      Why I’d run Malaysia’s trains — and future factories — on nuclear alongside solar, backed by real energy &amp; safety data.
                    </p>
                  </div>
                  <div class="img-contain" style="flex: 1;">
                    <img src="/public/img/reactor.webp" alt="3D cutaway of nuclear reactor powering train" />
                  </div>
                """,
            },
            {
                "name": "02-malaysia-power-grid",
                "theme": "t-asphalt",
                "lockup": "Malaysia’s Grid Today",
                "pill": "Coal, Gas & Rail Bills",
                "alt": "Data slide showing Peninsula Malaysia runs on 58.6% coal and 33.1% gas, electricity is 30–35% of Rapid KL running costs, and Peninsular demand is projected to rise from 22.6 GW to 49.8 GW by 2050.",
                "html": """
                  <div>
                    <div class="study-chip"><b>MALAYSIA DATA</b> · The Star (2025–2026) &amp; Energy Ministry</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">Electric trains are only as clean as <span class="accent-yellow">their grid.</span></h2>
                  </div>
                  <div class="card-white" style="padding: 24px 28px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 25px; margin-bottom: 12px;">PENINSULAR MALAYSIA ELECTRICITY MIX (2025)</div>
                    <div style="display: grid; grid-template-columns: 58.6fr 33.1fr 8.3fr; gap: 6px; height: 58px; font-family: var(--font-display); font-weight: 900; font-size: 22px;">
                      <div style="background: #14191f; color: #fff; border-radius: 8px; display: grid; place-items: center;">COAL 58.6%</div>
                      <div style="background: #4c5763; color: #fff; border-radius: 8px; display: grid; place-items: center;">GAS 33.1%</div>
                      <div style="background: var(--lane-bike); color: #fff; border-radius: 8px; display: grid; place-items: center; font-size: 16px;">8%</div>
                    </div>
                    <p style="margin-top: 10px; font-size: 19px; color: var(--muted);">Across all of Malaysia (incl. hydro in Sarawak), coal is still ~46% (Enerdata). We burn fossil fuels every time a train leaves the station.</p>
                  </div>
                  <div class="grid-2" style="flex: 1;">
                    <div class="card-yellow" style="padding: 24px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 62px; line-height: 0.95;">30–35%</div>
                        <h3 style="font-size: 26px; margin-top: 8px;">of Rapid KL’s running costs</h3>
                      </div>
                      <p style="font-size: 20px; font-weight: 700; line-height: 1.38;">Transport Minister (Jan 2025): MRT, LRT &amp; Prasarana pay commercial tariffs. Give public transit its own long-term clean power rate.</p>
                    </div>
                    <div class="card-blue" style="padding: 24px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 56px; color: var(--lane-moto); line-height: 0.95;">22.6 → 49.8 GW</div>
                        <h3 style="font-size: 26px; margin-top: 8px;">Projected demand by 2050</h3>
                      </div>
                      <p style="font-size: 20px; line-height: 1.38;">Industry uses ~50% of Malaysia’s power (plus booming data centres). Factories &amp; trains need clean electricity at <strong>3 a.m. in the rain</strong>.</p>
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
                    <h2 class="h-xl" style="margin-top: 12px;">Deaths for the exact same <span class="accent-blue">amount of electricity</span></h2>
                    <p class="lead muted" style="margin-top: 8px;">Per terawatt-hour — counting BOTH major accidents (Chernobyl &amp; Fukushima) AND everyday air pollution:</p>
                  </div>
                  <div class="card-sunk" style="padding: 32px 34px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div style="display: flex; flex-direction: column; gap: 28px;">
                      <div>
                        <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;">
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 32px;">Coal</span>
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 46px; color: var(--signal);">24.62</span>
                        </div>
                        <div class="bar-track" style="height: 44px;"><div class="bar-fill" style="width: 100%; background: #14191f;"></div></div>
                      </div>
                      <div>
                        <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;">
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 32px;">Natural Gas</span>
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 46px; color: var(--muted);">2.82</span>
                        </div>
                        <div class="bar-track" style="height: 44px;"><div class="bar-fill" style="width: 11.5%; background: #4c5763;"></div></div>
                      </div>
                      <div>
                        <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;">
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 32px; color: var(--lane-bike);">Nuclear (incl. Chernobyl &amp; Fukushima)</span>
                          <span style="font-family: var(--font-display); font-weight: 900; font-size: 46px; color: var(--lane-bike);">0.03</span>
                        </div>
                        <div class="bar-track" style="height: 44px;"><div class="bar-fill" style="width: 1.5%; background: var(--lane-bike);"></div></div>
                      </div>
                    </div>
                    <div class="card-dark" style="padding: 20px 24px; font-size: 21px; line-height: 1.38;">
                      <strong class="accent-yellow">&gt;99% fewer deaths than coal</strong> and ~99% fewer than gas — right alongside wind and solar as the safest power humans have ever made.
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-how-it-works-kettle",
                "theme": "t-sky-pale",
                "lockup": "Nuclear 101",
                "pill": "No Physics Degree Needed",
                "alt": "3D reactor cutaway diagram explaining the 5 steps of nuclear power: split the atom, boil clean water, spin the turbine, turn a generator, and power the train 24/7.",
                "html": """
                  <div>
                    <h2 class="h-xl">How a reactor works: <span class="accent-blue">a very big kettle</span></h2>
                    <p class="copy" style="margin-top: 6px;">Heat turns clean water into steam, steam spins a fan, fan makes electricity. Same turbine as a coal plant — zero smoke.</p>
                  </div>
                  <div class="img-contain" style="height: 430px;">
                    <img src="/public/img/reactor.webp" alt="Cutaway diagram of nuclear plant connected to LRT" />
                  </div>
                  <div style="display: flex; flex-direction: column; gap: 10px; flex: 1;">
                    <div class="card-white" style="padding: 14px 20px; font-size: 20px;"><strong class="accent-blue">1. Split the atom:</strong> Uranium pellets sit in metal rods underwater. Splitting creates heat. That’s the only nuclear part.</div>
                    <div class="card-white" style="padding: 14px 20px; font-size: 20px;"><strong class="accent-blue">2. Boil clean water:</strong> That heat boils water in a separate loop into steam.</div>
                    <div class="card-white" style="padding: 14px 20px; font-size: 20px;"><strong class="accent-blue">3. Spin turbine → 4. Generator:</strong> Steam spins fan blades turning a giant bicycle dynamo.</div>
                    <div class="card-yellow" style="padding: 14px 20px; font-size: 20px; font-weight: 700;"><strong>5. Run the train 24/7:</strong> Steam cools back into water. That white cloud above the cooling tower? Pure water vapour.</div>
                  </div>
                """,
            },
            {
                "name": "05-myths-part-1",
                "theme": "t-white",
                "lockup": "True or False · Part 1",
                "pill": "Smithsonian · US DOE · OWID",
                "alt": "Nuclear boiling-water meme alongside three sourced fact-checks debunking the atomic bomb myth (3–5% vs 90%), glowing green liquid myth (solid fuel fits on 1 football field), and Fukushima death toll (1 radiation vs 2,313 evacuation).",
                "html": """
                  <div>
                    <h2 class="h-lg">Three things everyone gets wrong about nuclear</h2>
                  </div>
                  <div style="display: grid; grid-template-columns: 340px 1fr; gap: 20px; flex: 1;">
                    <div class="img-contain" style="padding: 8px; border-color: var(--border);">
                      <img src="/public/img/nuclear-meme.webp" alt="How people think nuclear works vs boiling water meme" />
                    </div>
                    <div style="display: flex; flex-direction: column; gap: 14px;">
                      <div class="card-sunk" style="padding: 20px; border-left: 8px solid var(--signal); flex: 1;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; color: var(--signal);">FALSE · “Can blow up like an atomic bomb”</div>
                        <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">Reactor fuel is enriched to <strong>3–5%</strong>; a bomb needs <strong>~90%</strong>. Chernobyl exploded from steam &amp; fire, not nuclear detonation. <span style="opacity:0.75;">(Smithsonian)</span></p>
                      </div>
                      <div class="card-sunk" style="padding: 20px; border-left: 8px solid var(--lane-bus); flex: 1;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px; color: var(--lane-bus);">FALSE · “Waste is glowing green liquid”</div>
                        <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">Used fuel is solid ceramic pellets. All US commercial spent fuel since the 1950s fits on <strong>1 football field, &lt;10 yards deep</strong>. <span style="opacity:0.75;">(US DOE)</span></p>
                      </div>
                      <div class="card-sunk" style="padding: 20px; border-left: 8px solid #14191f; flex: 1;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 21px;">FALSE · “Fukushima radiation killed thousands”</div>
                        <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;"><strong>1 death</strong> is officially linked to radiation — while the panicked evacuation killed <strong>2,313</strong> via stress. Good emergency planning matters! <span style="opacity:0.75;">(OWID)</span></p>
                      </div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "06-malaysia-bangi-and-world",
                "theme": "t-blue",
                "lockup": "True or False · Part 2",
                "pill": "Bangi Since 1982!",
                "alt": "Blue fact slide revealing Malaysia has operated a 1 MW research reactor in Bangi, Selangor since 1982 (40+ years), alongside 415 reactors worldwide and Malaysia's 4 national studies.",
                "html": """
                  <div>
                    <div class="study-chip"><b>TRUE FACT</b> · Bernama · IAEA · Malay Mail (2026)</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">Malaysia has had a nuclear reactor for <span class="accent-yellow">40+ years.</span></h2>
                  </div>
                  <div class="card-yellow" style="padding: 26px 28px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 32px;">BANGI, SELANGOR — RUNNING SINCE 1982</div>
                    <p style="margin-top: 8px; font-size: 22px; font-weight: 700; line-height: 1.38;">
                      The Malaysian Nuclear Agency operates a small 1 MW TRIGA research reactor (doesn’t power homes — used for science &amp; isotopes) safely for over four decades.
                    </p>
                  </div>
                  <div class="grid-2" style="flex: 1;">
                    <div class="card-white" style="padding: 24px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 56px; color: var(--lane-bus); line-height: 0.95;">415</div>
                        <h3 style="font-size: 27px; margin-top: 8px;">Reactors running worldwide</h3>
                        <p style="margin-top: 8px; font-size: 20px; line-height: 1.38;">Plus <strong>63 under construction</strong> (IAEA). The UAE went from zero to ~25% of its national electricity with one 4-reactor plant (Barakah).</p>
                      </div>
                      <div style="font-size: 16px; color: var(--muted); font-weight: 700;">IAEA PRIS &amp; World Nuclear Association</div>
                    </div>
                    <div class="card-dark" style="padding: 24px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 46px; color: var(--lane-moto); line-height: 0.95;">4 STUDIES</div>
                        <h3 style="font-size: 27px; margin-top: 8px;">Underway in Malaysia now</h3>
                        <p style="margin-top: 8px; font-size: 20px; line-height: 1.38; color: #dbe4ee;">Oct 2026: Federal gov to decide after 4 studies due in 12 months. Selangor is scouting coast from Kuala Langat to Sabak Bernam (no site picked).</p>
                      </div>
                      <div style="font-size: 16px; color: #9aa4ad; font-weight: 700;">Bernama (Oct 2026) &amp; Malay Mail (Nov 2026)</div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "07-costs-and-honest-worries",
                "theme": "t-asphalt",
                "lockup": "Honest Worries",
                "pill": "Lazard 2026 · Onkalo",
                "alt": "Dark slide comparing Lazard 2026 power costs (solar US$40–98/MWh vs new nuclear US$175–255/MWh) and addressing three valid worries: permanent waste burial, 9-year build time, and corruption.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">If you’re still worried, <span class="accent-yellow">good. So am I.</span></h2>
                    <p class="copy light-sub" style="margin-top: 6px;">Being careful isn’t anti-science. Here are the real drawbacks you shouldn’t ignore:</p>
                  </div>
                  <div class="card-white" style="padding: 22px 26px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 24px; color: var(--lane-bus);">LAZARD 2026 COST ESTIMATE (NEW BUILD PER MWH)</div>
                    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 12px; text-align: center;">
                      <div style="background: var(--sunk); padding: 12px; border-radius: 10px;"><strong style="color: var(--lane-bike); font-size: 24px; display: block;">$40–98</strong>Solar (cheapest!)</div>
                      <div style="background: var(--sunk); padding: 12px; border-radius: 10px;"><strong style="font-size: 24px; display: block;">$51–129</strong>Gas</div>
                      <div style="background: var(--sunk); padding: 12px; border-radius: 10px;"><strong style="font-size: 24px; display: block;">$72–177</strong>Coal</div>
                      <div style="background: var(--lane-moto); padding: 12px; border-radius: 10px;"><strong style="font-size: 24px; display: block;">$175–255</strong>New Nuclear</div>
                    </div>
                    <p style="margin-top: 10px; font-size: 18px; color: var(--muted);"><strong>Bottom line:</strong> Solar is far cheaper &amp; faster today — keep building solar NOW while studying nuclear for 24/7 baseload.</p>
                  </div>
                  <div class="grid-3" style="flex: 1;">
                    <div class="card-glass" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">WASTE BURIAL</div>
                      <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">True worry: most countries still store spent fuel in casks on site. Finland’s <strong>Onkalo</strong> is the world’s first deep repository.</p>
                    </div>
                    <div class="card-glass" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">9-YEAR BUILD</div>
                      <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">UAE’s first reactor took ~9 years &amp; ran over budget. First Malaysian reactor is a decade away — don’t pause solar waiting for it.</p>
                    </div>
                    <div class="card-glass" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 23px; color: var(--lane-moto);">CORRUPTION RISK</div>
                      <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;">Bad contracts make bad plants. Demand an <strong>independent regulator</strong> that can shut plants down, plus 100% public contracts &amp; safety reports.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "08-cta",
                "theme": "t-sky",
                "lockup": "KakiLima",
                "pill": "Take The Quiz",
                "alt": "Closing slide inviting readers to take the 7-question True/False Nuclear Crash Course quiz at kakilima-my.vercel.app/nuclear-101.",
                "html": """
                  <div class="road-sign" style="padding: 34px 38px;">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 20px; color: var(--lane-moto); text-transform: uppercase;">TEST WHAT YOU KNOW</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 8px;">Take the 7-question Nuclear Crash Course.</h2>
                    <p style="margin-top: 14px; font-size: 24px; color: #e9f2ff; line-height: 1.38;">
                      Every True/False answer links directly to its primary source — including the scary ones that are actually true.
                    </p>
                  </div>
                  <div class="img-contain" style="flex: 1;">
                    <img src="/public/img/reactor.webp" alt="Nuclear reactor cutaway" style="max-height: 360px;" />
                    <div style="width: 100%; background: #14191f; color: #fff; padding: 20px 24px; border-radius: 14px; display: flex; justify-content: space-between; align-items: center; margin-top: 14px;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 31px; color: var(--lane-moto);">kakilima-my.vercel.app/nuclear-101</div>
                        <div style="font-size: 18px; color: #cfd8e3;">Plus full Malaysia power sources at /clean-energy</div>
                      </div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 10px; font-family: var(--font-display); font-weight: 900; font-size: 21px; white-space: nowrap;">SAVE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },

    # =========================================================================
    # POST 08: TOLLS (MLFF) & WHO'S ACTUALLY IN CHARGE?
    # =========================================================================
    {
        "slug": "08-tolls-mlff-and-governance",
        "title": "Barrier-Free Tolls (MLFF) & Fixing Who’s Actually in Charge",
        "topic_badge": "Tolls & Governance",
        "url_path": "/who-decides",
        "summary": "Why Batu Tiga & Sg Rasau booths came down in <6 weeks yet MLFF took 20 years, Florida's −76% crash drop (Abuzwidah & Abdel-Aty 2015), Taiwan's 319 gantries, PLUS ANPR live in 2026, Malaysia's fragmented transport org chart, the LRT3 cost rollercoaster, and one independent Transport Commission.",
        "caption": """Batu Tiga & Sungai Rasau toll plazas were demolished in under SIX WEEKS. Yet camera tolls (MLFF) have been debated for TWENTY YEARS. 🚧📷

Why does every common-sense fix in Malaysian transport stall for decades? Because nobody is actually in charge of your whole trip.

Swipe for the receipts on tolls AND governance:
1️⃣ Multi-Lane Free Flow (MLFF):
   • PLUS ANPR cameras ALREADY read number plates along the North-South Expressway (Aug 2026, Malay Mail) — the barrier is still down!
   • Florida cut toll-plaza crashes by 76% after removing booths (Abuzwidah & Abdel-Aty, 2015). Taiwan’s 319 gantries shaved 5–30 minutes off trips.
   • Fix the real concerns: block road-tax renewal until unpaid tolls are cleared (learning from Pennsylvania’s US$229M leakage), delete plate photos once paid, and retrain booth workers years ahead.
2️⃣ Try finding the boss of your commute:
   • Trains & Rapid buses → MOF Inc. (Finance Ministry)
   • Licences → APAD (Transport Ministry)
   • Highways & tolls → Works Ministry
   • Pavements & city bus lanes → Your local council
   • Getting from your door to the train → NOBODY.
3️⃣ Look at LRT3: RM9B (2015) → RM31.65B est. (2018) → cut to RM16.63B (5 stations shelved) → restored to RM21.93B (5 stations ready ~2031). A 10-year train line shouldn’t reset every election.
4️⃣ My fix: Don’t just copy SPAD (it sat under the PM’s Dept). Build ONE independent Transport Commission — bipartisan MP selection, a Parliament vote required to cancel signed mega-projects, authority over station walkways, and a 1-year Federal Highway pilot first.

Full sources at kakilima-my.vercel.app/tolls and /who-decides (link in bio).

#KakiLima #MLFF #TollsMalaysia #WhoDecides #LRT3 #TransportCommission #PublicTransportMY #GovernanceMY #Malaysia""",
        "sources": [
            "Malay Mail (April 2018): Batu Tiga & Sungai Rasau toll booths demolished in under 6 weeks (20 Feb – 31 Mar)",
            "The Edge (Nov 2024 & July 2025): MLFF RM3.46B plan; 13 of 33 highway companies pushed back; 20-year debate",
            "Malay Mail (Aug 2026): PLUS activates JustGo ANPR plate-reading cameras along North-South Expressway",
            "Abuzwidah & Abdel-Aty (2015, UCF): Florida electronic tolling cut toll-plaza crashes ~76%",
            "Taiwan Business Topics (AmCham) & Harvard Crimson: Taiwan 319 gantries (−5 to 30 min); Mass Turnpike 1-weekend switch",
            "WGAL: Pennsylvania Turnpike US$229M unpaid toll audit; FMT (Jan 2025): highway companies say they can build 30% cheaper",
            "The Star (Aug 2025) & FMT Opinion (Oct 2025): MOF Inc. ownership vs fragmented mobility agencies",
            "Malay Mail / NST / The Star (June–July 2026): LRT3 RM9B → RM31.65B → RM16.63B → RM21.93B, 5 stations ~2031",
            "FMT (May 2022) & Malay Mail (June 2017): SPAD flaws & lack of independence under PM's Department",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-sky",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Tolls & Governance",
                "alt": "Title slide reading 'Why do we still stop to pay — and who's actually in charge?' above a 3D render of barrier-free overhead camera toll gantries lined with trees.",
                "html": """
                  <div class="road-sign">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 20px; color: var(--lane-moto); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px;">
                      Deep Dive 08 · Barrier-Free Tolls (MLFF) &amp; Governance
                    </div>
                    <h1 class="h-hero" style="color: #fff;">Why do we still <span class="accent-yellow">stop to pay?</span></h1>
                    <p style="margin-top: 14px; font-size: 25px; line-height: 1.38; color: #e9f2ff; font-weight: 600;">
                      The cameras already work. So why has MLFF stalled for 20 years — and why does nobody own your trip from front door to train?
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #14191f;">
                    <img src="/public/img/tolls.webp" alt="Overhead camera toll gantry with trees and bike path where toll plaza used to be" />
                    <span class="year-pill y36">CAMERAS UP · BOOTHS OUT · TREES IN</span>
                  </div>
                """,
            },
            {
                "name": "02-tolls-20-years-vs-6-weeks",
                "theme": "t-white",
                "lockup": "MLFF Timeline",
                "pill": "6 Weeks vs 20 Years",
                "alt": "Comparison showing Batu Tiga and Sungai Rasau toll plazas took under 6 weeks to remove in 2018, versus 20 years of debating MLFF even after PLUS activated ANPR cameras in August 2026.",
                "html": """
                  <div>
                    <h2 class="h-xl">Building takes <span class="accent-green">&lt;6 weeks.</span><br />Deciding took <span class="accent-red">20 years.</span></h2>
                  </div>
                  <div class="grid-2">
                    <div class="card-green" style="padding: 22px 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 48px; color: var(--lane-moto); line-height: 1;">&lt;6 WEEKS</div>
                      <p style="margin-top: 8px; font-size: 20px; line-height: 1.36;">Work to demolish Batu Tiga &amp; Sungai Rasau toll plazas started 20 Feb 2018 and finished <strong>31 March 2018</strong> (Malay Mail).</p>
                    </div>
                    <div class="card-dark" style="padding: 22px 24px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 48px; color: var(--lane-moto); line-height: 1;">AUG 2026</div>
                      <p style="margin-top: 8px; font-size: 20px; line-height: 1.36; color: #dbe4ee;">PLUS activated <strong>JustGo ANPR plate cameras</strong> on NSE — the camera tech ALREADY works here! The barrier is still down.</p>
                    </div>
                  </div>
                  <div class="card-sunk" style="padding: 18px 26px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="tl-row"><div class="tl-when">Mid-2000s</div><div style="font-size: 20px;">Works Minister first proposes barrier-free tolls (The Edge).</div></div>
                    <div class="tl-row"><div class="tl-when">2024</div><div style="font-size: 20px;">RM3.46B single-system plan for 33 highways — <strong>13 companies say no</strong> (want to build own lanes 30% cheaper).</div></div>
                    <div class="tl-row"><div class="tl-when">2025–2026</div><div style="font-size: 20px;">Ministry cites overlapping contracts &amp; says companies must agree among themselves first (The Star, Sept 2026).</div></div>
                  </div>
                """,
            },
            {
                "name": "03-global-toll-studies",
                "theme": "t-blue",
                "lockup": "Global Proof & Fair Fixes",
                "pill": "Safety & Privacy",
                "alt": "Real studies on barrier-free tolls: Florida crashes fell 76% (Abuzwidah & Abdel-Aty 2015), Taiwan 319 gantries saved 5–30 min, Massachusetts switched in one weekend, plus fair fixes for unpaid tolls, privacy, and staff.",
                "html": """
                  <div>
                    <div class="study-chip"><b>REAL STUDIES</b> · Florida (2015) · Taiwan · Massachusetts · Pennsylvania</div>
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">Other places just did it — <span class="accent-yellow">and crashes plunged.</span></h2>
                  </div>
                  <div class="grid-3">
                    <div class="card-white" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 48px; color: var(--lane-bike); line-height: 1;">−76%</div>
                      <h3 style="font-size: 23px; margin-top: 6px;">Florida Crashes</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.35;">Removing merge/brake booths cut plaza crashes ~76% (Abuzwidah &amp; Abdel-Aty, 2015).</p>
                    </div>
                    <div class="card-white" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 44px; color: var(--lane-bus); line-height: 1;">5–30m</div>
                      <h3 style="font-size: 23px; margin-top: 6px;">Taiwan (319 Gantries)</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.35;">Whole country went distance-based e-tolling in 2013; most trips got 5–30 min faster (AmCham).</p>
                    </div>
                    <div class="card-white" style="padding: 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 44px; color: #14191f; line-height: 1;">1 WKND</div>
                      <h3 style="font-size: 23px; margin-top: 6px;">Mass Turnpike</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.35;">Switched in Oct 2016 — freeing plaza tarmac to straighten roads &amp; open urban land (Harvard Crimson).</p>
                    </div>
                  </div>
                  <div class="card-dark" style="padding: 24px 28px; flex: 1; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 25px; color: var(--lane-moto); margin-bottom: 12px;">ANSWERING THE 4 REAL OBJECTIONS FAIRLY</div>
                    <ul class="bullet-list" style="gap: 10px;">
                      <li style="font-size: 20px;"><span class="dot dot-moto"></span><span><strong>“People won’t pay”</strong> (PA lost US$229M/yr): Block road-tax renewal until tolls are paid; fix fake plates first.</span></li>
                      <li style="font-size: 20px;"><span class="dot dot-moto"></span><span><strong>“Who pays RM3.46B?”</strong> Let each highway build its own under 1 national standard, 1 driver account &amp; 1 deadline.</span></li>
                      <li style="font-size: 20px;"><span class="dot dot-moto"></span><span><strong>“Privacy &amp; booth jobs?”</strong> Delete photos once paid (court order only) + retrain staff years ahead for ops &amp; patrol!</span></li>
                    </ul>
                  </div>
                """,
            },
            {
                "name": "04-try-to-find-the-boss",
                "theme": "t-asphalt",
                "lockup": "Who’s In Charge?",
                "pill": "Broken Org Chart",
                "alt": "Dark slide listing Malaysia's fragmented transport governance: trains & Rapid Bus under MOF Inc., licences under APAD, highways under Works Ministry, pavements under local councils, and 'door to train: NOBODY'.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">Now try to find the <span class="accent-yellow">boss of your commute.</span></h2>
                    <p class="lead light-sub" style="margin-top: 8px;">Trains, buses, roads, and pavements all answer to different ministries:</p>
                  </div>
                  <div style="background: #14191f; border-radius: 18px; padding: 18px 30px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; border: 2px solid rgba(255,255,255,0.16);">
                    <div style="display: grid; grid-template-columns: 1.1fr 1fr; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.16); font-size: 23px;">
                      <span style="color: #cfd8e3;">Trains &amp; Rapid buses</span><strong>Prasarana, MRT Corp, KTMB → MOF Inc.</strong>
                    </div>
                    <div style="display: grid; grid-template-columns: 1.1fr 1fr; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.16); font-size: 23px;">
                      <span style="color: #cfd8e3;">Licences &amp; rules</span><strong>APAD (Transport Ministry)</strong>
                    </div>
                    <div style="display: grid; grid-template-columns: 1.1fr 1fr; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.16); font-size: 23px;">
                      <span style="color: #cfd8e3;">Federal roads &amp; tolls</span><strong>Works Ministry</strong>
                    </div>
                    <div style="display: grid; grid-template-columns: 1.1fr 1fr; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.16); font-size: 23px;">
                      <span style="color: #cfd8e3;">Pavements &amp; city bus lanes</span><strong>Your city or town council</strong>
                    </div>
                    <div style="display: grid; grid-template-columns: 1.1fr 1fr; padding: 20px 0; font-family: var(--font-display); font-weight: 900; font-size: 34px; color: var(--lane-moto);">
                      <span>Door-to-train trip</span><span>NOBODY.</span>
                    </div>
                  </div>
                  <div class="source-box">Sources: The Star (Aug 2025, MOF Inc. public-service companies) · FMT Opinion (Oct 2025, Malaysia needs a mobility commission)</div>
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
                    <p class="lead" style="margin-top: 8px; font-weight: 600;">Look at what happened to the Shah Alam Line (LRT3) across government changes:</p>
                  </div>
                  <div class="card-white" style="padding: 18px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div class="tl-row"><div class="tl-when">2015</div><div style="font-size: 21px;">Approved for <strong>RM9 billion</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when">By 2018</div><div style="font-size: 21px;">Estimate (with land, fees &amp; loans) balloons to <strong>RM31.65 billion</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when" style="color: var(--signal);">July 2018</div><div style="font-size: 21px;">New government cuts it to <strong>RM16.63 billion</strong> — fewer trains, <strong>5 stations shelved</strong>.</div></div>
                    <div class="tl-row"><div class="tl-when">2023</div><div style="font-size: 21px;">Next government puts those 5 stations back.</div></div>
                    <div class="tl-row"><div class="tl-when" style="color: var(--lane-bike);">2026 → 2031</div><div style="font-size: 21px;">Line opens June 2026 (<strong>RM21.93B total</strong>); the 5 stations built beside live tracks won’t be ready till ~<strong>2031</strong>.</div></div>
                  </div>
                  <div class="card-dark" style="padding: 20px 26px; font-size: 21px; line-height: 1.38;">
                    <strong class="accent-yellow">Both sides can be right</strong> — cutting saved billions, and cutting deprived stations people needed. What’s broken is letting signed 10-year transit flip-flop every election.
                  </div>
                """,
            },
            {
                "name": "06-independent-commission",
                "theme": "t-white",
                "lockup": "The Fix",
                "pill": "6 Guardrails",
                "alt": "Six rules for a truly independent Malaysian Transport Commission — explaining why we shouldn't simply revive SPAD (which sat under the PM's Department).",
                "html": """
                  <div>
                    <h2 class="h-lg">Don’t just revive SPAD.<br /><span class="accent-blue">Build one independent commission.</span></h2>
                    <p class="copy muted" style="margin-top: 6px;">SPAD (2010–2018) sat under the Prime Minister’s Dept — never truly independent (Malay Mail, 2017). Put “built for people, not profit” on the wall, with 6 rules:</p>
                  </div>
                  <div class="grid-2" style="flex: 1; gap: 14px;">
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-bus);">
                      <h3 style="font-size: 23px;">1. One boss above operators</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">Prasarana, MRT Corp, KTMB, ETS, RTS &amp; buses stay companies — sharing tickets, staff &amp; plans under one roof.</p>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-bus);">
                      <h3 style="font-size: 23px;">2. Zero political appointees</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">Openly advertised seats; bipartisan MP committee picks qualified experts on fixed terms.</p>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-bus);">
                      <h3 style="font-size: 23px;">3. Minister gets a voice, not a veto</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">Ministers argue at the table; the commission reports publicly to Parliament every year.</p>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-bus);">
                      <h3 style="font-size: 23px;">4. Cancelling needs a vote</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">Want to scrap or shrink a signed mega-project? Stand up and win a public vote in Parliament first.</p>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-bike);">
                      <h3 style="font-size: 23px;">5. Owns the station walk</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">A station isn’t finished until you can walk or roll to it — commission holds authority over nearby pavements.</p>
                    </div>
                    <div class="card-sunk" style="padding: 18px 20px; border-top: 6px solid var(--lane-moto);">
                      <h3 style="font-size: 23px;">6. Cameras with privacy limits</h3>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.36;">Bus cameras auto-fine lane encroachers; non-offender photos deleted same day; commission holds data.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "07-cta",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Pilot One Road First",
                "alt": "Closing slide proposing a 1-year pilot on the KL–Klang Federal Highway with published results before scaling, linking to kakilima-my.vercel.app/who-decides and /tolls.",
                "html": """
                  <div class="road-sign-yellow" style="padding: 34px 38px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px; text-transform: uppercase;">START SMALL, PROVE IT WORKS</div>
                    <h2 class="h-xl" style="margin-top: 8px;">Try it on one road first: KL → Klang.</h2>
                    <p style="margin-top: 12px; font-size: 24px; font-weight: 700; line-height: 1.38;">
                      The government already owns the Federal Highway. Run the new commission on that corridor for 1 year, publish what worked and what flopped, fix it — then scale nationwide.
                    </p>
                  </div>
                  <div class="img-frame" style="flex: 1; border: 4px solid #fff;">
                    <img src="/public/img/tolls.webp" alt="Barrier-free highway lined with trees and bike path" />
                    <div class="img-caption-bar" style="display: flex; justify-content: space-between; align-items: center; gap: 16px;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 30px; color: var(--lane-moto);">kakilima-my.vercel.app/who-decides</div>
                        <div style="font-size: 18px; color: #dbe4ee;">Also see /tolls for the 3D booth-to-camera transformation</div>
                      </div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 10px; font-family: var(--font-display); font-weight: 900; font-size: 21px; white-space: nowrap;">SAVE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },

    # =========================================================================
    # POST 09: ECRL DEMAND, MADE-IN-MALAYSIA TRAINS, RECYCLING & COST OF INACTION
    # =========================================================================
    {
        "slug": "09-intercity-local-trains-and-cost",
        "title": "40,000 ECRL Tickets, Made-in-Malaysia Trains & What Doing Nothing Costs",
        "topic_badge": "Economy & Big Ideas",
        "url_path": "/worth-it",
        "summary": "ECRL launch demand (40k in 3 hrs, 120k in week 1), building train parts locally with Proton/Perodua/SMH Rail, mall & LRT Kitar Semula drop-off walls, the bill for doing nothing (RM30B crashes, RM20B jams, RM612/mo household), second-car math (RM15,600/yr saved), and Malaysian advocates.",
        "caption": """“Who’s going to pay for all this?” We already are — in crashes, jams, and car loans. 💸🚆♻️

Swipe for the proof Malaysians WANT trains, how we can build parts here at home, and the real bill for staying car-first:
1️⃣ ECRL proof of demand (Dec 2026): Nearly 40,000 tickets sold in 3 hours (NST), 72,646 by midnight, and 120,000 in week 1 (Malay Mail) — plus 16 extra holiday services (6,800 seats, The Vibes). Give people a jam-free way to balik kampung and they take it!
2️⃣ Build train parts in Malaysia: Prasarana waits 8–12 months for critical overseas parts, and 26 new China trains won’t start arriving till March 2029 (NST Oct 2026). Link Proton & Perodua’s supply chains with SMH Rail & Hulu Selangor’s new rail hub (inspired by South Korea’s Hyundai Rotem).
3️⃣ Recycle where you shop: National recycling hit 37.9% (Asia News Network 2026). Put Kitar Semula walls paying points/cash at every mall & LRT — like Singapore’s 1,000+ deposit machines within 5 min of 90% of HDBs (NEA).
4️⃣ The bill for doing nothing:
   • RM30B/year lost to road crashes — 6,537 Malaysians killed in 2025 (~18/day, Works Ministry / The Star).
   • RM20B/year lost to Klang Valley jams — 250M+ hours (World Bank).
   • RM612/month average household transport spend — 11% of RM5,566 (DOSM 2024).
   • Dropping a RM1,350/month second car (RM16,200/yr) for a My50 pass (RM600/yr) puts RM15,600/year back in a family’s pocket!

Check the second-car calculator & full sources at kakilima-my.vercel.app/worth-it and /ideas (link in bio).

#KakiLima #ECRL #MadeInMalaysia #KitarSemula #WorthIt #CarCostMY #My50 #PublicTransportMY #MalaysiaEconomy #UrbanismMY""",
        "sources": [
            "New Straits Times / Malay Mail / The Vibes (Dec 2026): ECRL 40k tickets in 3 hrs, 72,646 by midnight, 120k in 7 days, +6,800 holiday seats",
            "New Straits Times (Oct 2026): Prasarana waits 8–12 months for critical parts; 26 new trains start arriving March 2029",
            "Railway Gazette (2021) & NST (Sept 2026): SMH Rail locomotive; Selangor rail hub in Hulu Selangor near Proton/Perodua",
            "Asia News Network (Apr 2026), The Star (2025–2026), NEA Singapore: 37.9% MY recycling; Selangor 100 AI machines; SG 1,000+ machines",
            "The Star (Aug 2026): RM30B/yr socio-economic crash losses; 6,537 road deaths in 2025",
            "World Bank (via FMT Sept 2025): RM20B/yr & 250M+ hours lost to Klang Valley congestion",
            "Department of Statistics Malaysia (DOSM 2024): 11% of RM5,566 household spend = ~RM612/month",
            "APTA & Transport for London: economic multiplier & +40% local shop spending on walkable streets",
        ],
        "slides": [
            {
                "name": "01-cover",
                "theme": "t-yellow",
                "lockup": "KakiLima · Deep Dive",
                "pill": "Economy & Big Ideas",
                "alt": "Bold yellow cover reading 'Who's going to pay for all this? We already are.' above a 3D render of a Made-in-Malaysia train assembly factory.",
                "html": """
                  <div class="road-sign-dark" style="padding: 34px 38px;">
                    <div style="font-family: var(--font-display); font-weight: 800; font-size: 20px; color: var(--lane-moto); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px;">
                      Deep Dive 09 · ECRL, Local Industry, Recycling &amp; Costs
                    </div>
                    <h1 class="h-hero" style="color: #fff;">“Who’s going to pay?” <span class="accent-yellow">We already are.</span></h1>
                    <p style="margin-top: 14px; font-size: 25px; line-height: 1.38; color: #dbe4ee; font-weight: 600;">
                      Proof Malaysians want intercity trains, how we can build train parts locally, recycling where you shop — and the real cost of staying car-first.
                    </p>
                  </div>
                  <div class="img-contain" style="flex: 1; background: var(--lane-bus);">
                    <img src="/public/img/trains-here.webp" alt="Kereta Api Buatan Malaysia factory assembling trains alongside cars" />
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
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 116px; line-height: 0.9; margin-top: 14px;">40,000</div>
                    <h2 class="h-lg" style="margin-top: 8px;">ECRL tickets sold in the first 3 hours.</h2>
                    <p class="copy" style="margin-top: 8px; font-weight: 600;">Given the choice to skip balik kampung jams and enjoy the scenery for once, Malaysians queued online immediately.</p>
                  </div>
                  <div class="card-white" style="padding: 26px 28px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div style="display: flex; flex-direction: column; gap: 18px;">
                      <div>
                        <div style="display: flex; justify-content: space-between; font-size: 22px; font-weight: 800; margin-bottom: 6px;"><span>After 3 hours (NST)</span><span>40,000</span></div>
                        <div class="bar-track" style="height: 32px;"><div class="bar-fill" style="width: 33.3%; background: #14191f;"></div></div>
                      </div>
                      <div>
                        <div style="display: flex; justify-content: space-between; font-size: 22px; font-weight: 800; margin-bottom: 6px;"><span>By midnight · 12 hours (Malay Mail)</span><span>72,646</span></div>
                        <div class="bar-track" style="height: 32px;"><div class="bar-fill" style="width: 60.5%; background: var(--lane-bus);"></div></div>
                      </div>
                      <div>
                        <div style="display: flex; justify-content: space-between; font-size: 22px; font-weight: 800; margin-bottom: 6px;"><span>After 7 days (Malay Mail)</span><span>120,000</span></div>
                        <div class="bar-track" style="height: 32px;"><div class="bar-fill" style="width: 100%; background: var(--signal);"></div></div>
                      </div>
                    </div>
                    <p style="font-size: 19px; color: var(--muted); font-weight: 600;">
                      Plus 16 extra holiday trips (+6,800 seats, The Vibes). Honest caveat: launch had up to 30% off — real success means timed local buses &amp; homes at every intercity station!
                    </p>
                  </div>
                """,
            },
            {
                "name": "03-build-trains-here",
                "theme": "t-blue",
                "lockup": "Local Rail Industry",
                "pill": "Proton · Perodua · SMH",
                "alt": "3D render of a Malaysian factory assembling trains alongside cars, explaining Prasarana's 8–12 month wait for overseas parts and how Selangor's Hulu Selangor rail hub can localize train manufacturing.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">Let Proton &amp; Perodua help <span class="accent-yellow">build our trains.</span></h2>
                    <p class="copy" style="margin-top: 8px; color: #e8f1ff;">When trains break, we wait months for overseas parts. Malaysia already runs world-class auto factories &amp; supplier chains.</p>
                  </div>
                  <div class="img-contain" style="height: 370px; background: #fff;">
                    <img src="/public/img/trains-here.webp" alt="Kereta Api Buatan Malaysia factory" />
                  </div>
                  <div class="grid-2" style="flex: 1;">
                    <div class="card-dark" style="padding: 20px 22px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 38px; color: var(--lane-moto); line-height: 1;">8–12 MOS</div>
                      <p style="margin-top: 8px; font-size: 19px; line-height: 1.38; color: #dbe4ee;">Wait time for critical Rapid KL spare parts (Prasarana, NST Oct 2026). 26 new China trains won’t start arriving until <strong>March 2029</strong>.</p>
                    </div>
                    <div class="card-white" style="padding: 20px 22px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 24px; color: var(--lane-bus);">ALREADY STARTED HERE</div>
                      <p style="margin-top: 8px; font-size: 19px; line-height: 1.38;"><strong>SMH Rail</strong> built a locomotive for Tanzania; Sept 2026 Selangor launched a <strong>Hulu Selangor rail hub</strong> right near Proton &amp; Perodua plants (NST). Think Hyundai Rotem!</p>
                    </div>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Honest Note</span>
                    <span>A 30-year certified train isn’t a big car — start with local spare parts, seats &amp; doors led by rail engineers, supplied by carmakers.</span>
                  </div>
                """,
            },
            {
                "name": "04-recycle-where-you-shop",
                "theme": "t-green",
                "lockup": "Everyday Sustainability",
                "pill": "Kitar Semula",
                "alt": "3D render of a covered Kitar Semula recycling wall outside a mall entrance for paper, plastic, cans, glass, and clothes, citing Malaysia's 37.9% rate and Singapore's 1,000+ deposit machines.",
                "html": """
                  <div>
                    <h2 class="h-xl" style="color: #fff;">Recycle where you <span class="accent-yellow">already shop.</span></h2>
                    <p class="lead" style="margin-top: 8px; color: #e6fff5;">I drove across town to IPC Mutiara Damansara just to recycle old clothes — and it was packed. Malaysians WILL recycle if drop-off walls are close.</p>
                  </div>
                  <div class="img-contain" style="height: 385px; background: #fff;">
                    <img src="/public/img/recycling.webp" alt="Kitar Semula wall at mall entrance" />
                  </div>
                  <div class="grid-3" style="flex: 1;">
                    <div class="card-white" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 40px; color: var(--lane-bike); line-height: 1;">37.9%</div>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.35;">Malaysia’s recycling rate climbed from 35.38% (2023) → 37.9% (2024) (Asia News Network).</p>
                    </div>
                    <div class="card-white" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 36px; color: var(--lane-bus); line-height: 1;">SELANGOR + LRT</div>
                      <p style="margin-top: 6px; font-size: 18px; line-height: 1.35;">100 AI payout machines rolling out in Selangor + point machines at Masjid Jamek &amp; KLCC LRT (The Star).</p>
                    </div>
                    <div class="card-yellow" style="padding: 18px 20px;">
                      <div style="font-family: var(--font-display); font-weight: 900; font-size: 36px; line-height: 1;">1,000+ IN SG</div>
                      <p style="margin-top: 6px; font-size: 18px; font-weight: 700; line-height: 1.35;">Singapore 10¢ deposit machines sit within a 5-min walk of &gt;90% of HDBs (NEA). Add clothes too!</p>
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
                    <h2 class="h-xl" style="color: #fff; margin-top: 12px;">The bill for <span class="accent-yellow">doing nothing</span></h2>
                    <p class="copy light-sub" style="margin-top: 6px;">Staying car-first isn’t free. Note: don’t add these up — some costs overlap, and no plan gets any of them to zero.</p>
                  </div>
                  <div style="display: flex; flex-direction: column; gap: 16px; flex: 1;">
                    <div class="card-white" style="padding: 24px 28px; flex: 1; display: flex; align-items: center; gap: 28px;">
                      <div style="min-width: 245px; flex-shrink: 0;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 62px; color: var(--signal); line-height: 0.95;">RM30B</div>
                        <div style="font-family: var(--font-display); font-weight: 800; font-size: 21px; color: var(--muted); margin-top: 4px;">PER YEAR</div>
                      </div>
                      <div>
                        <h3 style="font-size: 27px;">Lost to road crashes</h3>
                        <p style="font-size: 20px; margin-top: 4px; line-height: 1.36;">Works Minister’s upper figure (The Star, Aug 2026). <strong>6,537 people killed in 2025</strong> — roughly 18 Malaysians every single day.</p>
                      </div>
                    </div>
                    <div class="card-white" style="padding: 24px 28px; flex: 1; display: flex; align-items: center; gap: 28px;">
                      <div style="min-width: 245px; flex-shrink: 0;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 62px; color: var(--lane-bus); line-height: 0.95;">RM20B</div>
                        <div style="font-family: var(--font-display); font-weight: 800; font-size: 21px; color: var(--muted); margin-top: 4px;">PER YEAR</div>
                      </div>
                      <div>
                        <h3 style="font-size: 27px;">Lost to Klang Valley jams</h3>
                        <p style="font-size: 20px; margin-top: 4px; line-height: 1.36;">World Bank upper estimate (via FMT, 2025): over <strong>250 million hours</strong> of Malaysians’ lives burnt behind brake lights.</p>
                      </div>
                    </div>
                    <div class="card-yellow" style="padding: 24px 28px; flex: 1; display: flex; align-items: center; gap: 28px;">
                      <div style="min-width: 245px; flex-shrink: 0;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 62px; line-height: 0.95;">RM612</div>
                        <div style="font-family: var(--font-display); font-weight: 800; font-size: 21px; opacity: 0.8; margin-top: 4px;">PER MONTH</div>
                      </div>
                      <div>
                        <h3 style="font-size: 27px;">Average household transport spend</h3>
                        <p style="font-size: 20px; margin-top: 4px; font-weight: 700; line-height: 1.36;">11% of the RM5,566 average Malaysian household monthly budget (Department of Statistics Malaysia, 2024 survey).</p>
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
                "alt": "Receipt-style breakdown comparing an example second car costing RM1,350/month (RM16,200/year: RM700 loan, RM250 petrol, RM200 tolls/parking, RM200 insurance/repairs) against a RM50/month My50 pass (RM600/year), saving RM15,600/year.",
                "html": """
                  <div>
                    <h2 class="h-xl">What does your <span class="accent-blue">second car</span> really cost?</h2>
                    <p class="lead muted" style="margin-top: 8px;">Nobody should have to buy a car just to hold a job. Example monthly numbers (not averages — plug your own in on the site):</p>
                  </div>
                  <div class="grid-2" style="align-items: stretch; flex: 1;">
                    <div class="card-sunk" style="padding: 28px; display: flex; flex-direction: column; justify-content: space-between; border: 3px solid var(--border);">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 30px;">EXAMPLE 2ND CAR</div>
                        <div style="margin-top: 18px;">
                          <div class="receipt-row"><span>Car loan</span><b>RM700/mo</b></div>
                          <div class="receipt-row"><span>Petrol</span><b>RM250/mo</b></div>
                          <div class="receipt-row"><span>Tolls &amp; parking</span><b>RM200/mo</b></div>
                          <div class="receipt-row"><span>Insurance, road tax, repairs</span><b>RM200/mo</b></div>
                        </div>
                      </div>
                      <div class="receipt-total">
                        <span>Per year</span>
                        <span class="accent-red">RM16,200</span>
                      </div>
                    </div>

                    <div class="card-dark" style="padding: 28px; display: flex; flex-direction: column; justify-content: space-between;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 30px; color: var(--lane-moto);">SWAP FOR ONE MY50 PASS</div>
                        <p style="margin-top: 14px; font-size: 22px; line-height: 1.42; color: #dbe4ee;">
                          Unlimited Rapid KL trains, buses &amp; Sunway BRT for <strong>RM50/month</strong> (RM600/year).
                        </p>
                      </div>
                      <div style="background: var(--lane-moto); color: #14191f; border-radius: 16px; padding: 24px;">
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 22px;">YOU’D KEEP EVERY YEAR</div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 68px; line-height: 1; margin-top: 6px;">RM15,600</div>
                      </div>
                      <p style="font-size: 18px; color: #9aa4ad;">Only works if the bus actually comes on time — which is why protected lanes come first!</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "07-economy-and-honesty",
                "theme": "t-sky-pale",
                "lockup": "Economic Return",
                "pill": "Cheap Things First",
                "alt": "Slide detailing who benefits (families, seniors, motorcyclists, café owners, young engineers), economic returns (TfL +40%, APTA $5 per $1 honestly discounted), and transparent disclaimer.",
                "html": """
                  <div>
                    <h2 class="h-xl">What Malaysia’s economy <span class="accent-blue">gets back</span></h2>
                  </div>
                  <div class="grid-2" style="gap: 16px;">
                    <div class="card-white" style="padding: 22px 24px;">
                      <h3 style="font-size: 26px; color: var(--lane-bus);">1. Busier local shops</h3>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">Walkers &amp; transit riders spend <strong>+40%/month</strong> in local shops vs drivers (Transport for London).</p>
                    </div>
                    <div class="card-white" style="padding: 22px 24px;">
                      <h3 style="font-size: 26px; color: var(--lane-bike);">2. Skilled Malaysian wages</h3>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">A US transit-industry study estimates US$5 return per US$1 spent (APTA). Even half of that — with local parts &amp; engineers — is a great deal.</p>
                    </div>
                    <div class="card-white" style="padding: 22px 24px;">
                      <h3 style="font-size: 26px; color: #14191f;">3. Freedom for non-drivers</h3>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">Teens, grandparents &amp; OKU get to work, school, and clinics without begging anyone for a lift.</p>
                    </div>
                    <div class="card-white" style="padding: 22px 24px;">
                      <h3 style="font-size: 26px; color: var(--signal);">4. Clean power for investors</h3>
                      <p style="margin-top: 6px; font-size: 19px; line-height: 1.38;">Factories &amp; data centres ask one boring question first: will clean electricity stay on 24/7?</p>
                    </div>
                  </div>
                  <div class="card-dark" style="padding: 24px 28px; flex: 1; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 25px; color: var(--lane-moto);">WHAT I CAN’T TELL YOU YET (HONESTLY)</div>
                    <p style="margin-top: 10px; font-size: 21px; line-height: 1.42; color: #dbe4ee;">
                      I haven’t costed the entire 10-year plan — anyone giving you one neat price tag for all of it is guessing. Done badly with bad contracts, it wastes money. So start with <strong>paint, kerbs &amp; one corridor</strong>, publish the numbers, then scale.
                    </p>
                  </div>
                """,
            },
            {
                "name": "08-cta",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Full Manifesto",
                "alt": "Closing slide quoting Alif Najmi on building good for others, listing Malaysian advocates and linking to kakilima-my.vercel.app.",
                "html": """
                  <div class="road-sign-yellow" style="padding: 30px 36px;">
                    <div style="font-family: var(--font-display); font-weight: 900; font-size: 20px; text-transform: uppercase;">JALAN KITA · 2026 → 2036</div>
                    <h2 class="h-lg" style="margin-top: 8px;">“When you die, you don’t bring your wealth with you. People remember you for the good you built for others.”</h2>
                  </div>
                  <div class="card-dark" style="padding: 22px 26px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 14px;">
                    <div class="flaps"><span>K</span><span>A</span><span>K</span><span>I</span><span>L</span><span>I</span><span>M</span><span>A</span><span>&nbsp;</span><span>M</span><span>Y</span><span>&nbsp;</span><span>3</span><span>D</span></div>
                    <div class="grid-3" style="gap: 12px; flex: 1;">
                      <div style="background: #20252b; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/drive.webp" alt="Drive my bus 3D" style="width: 100%; flex: 1; object-fit: cover;" />
                        <div style="padding: 10px 12px; font-family: var(--font-display); font-weight: 900; font-size: 19px; color: var(--lane-moto);">Drive my bus</div>
                      </div>
                      <div style="background: #20252b; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/play.webp" alt="Build your 36m street" style="width: 100%; flex: 1; object-fit: cover;" />
                        <div style="padding: 10px 12px; font-family: var(--font-display); font-weight: 900; font-size: 19px; color: var(--lane-moto);">Build a 36m street</div>
                      </div>
                      <div style="background: #20252b; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column;">
                        <img src="/public/img/klang.webp" alt="Fly Klang Valley 3D" style="width: 100%; flex: 1; object-fit: cover;" />
                        <div style="padding: 10px 12px; font-family: var(--font-display); font-weight: 900; font-size: 19px; color: var(--lane-moto);">Fly Klang Valley</div>
                      </div>
                    </div>
                    <div style="font-size: 19px; line-height: 1.4; color: #dbe4ee;">
                      Follow the Malaysians already doing this: <strong class="accent-yellow">@kakijalankaki · @kerjajalan · @commute.ci · @bikecommute.my · @urbanist.kuala.lumpur · @driving4dummies</strong>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; gap: 16px; border-top: 2px solid rgba(255,255,255,0.14); padding-top: 14px;">
                      <div>
                        <div style="font-family: var(--font-display); font-weight: 900; font-size: 32px; color: #fff;">kakilima-my.vercel.app</div>
                        <div style="font-size: 18px; color: #cfd8e3;">2nd-car calculator, 3D bus, street builder &amp; nuclear quiz</div>
                      </div>
                      <span style="background: var(--lane-moto); color: #14191f; padding: 12px 20px; border-radius: 12px; font-family: var(--font-display); font-weight: 900; font-size: 21px; white-space: nowrap;">SAVE &amp; SHARE ★</span>
                    </div>
                  </div>
                """,
            },
        ],
    },
]
