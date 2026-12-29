"""Topic Posts 05–07:
  05: Three Street Habits That Work Anywhere (Separate post + 3-in-1 overview slide)
  06: OKU Accessibility: Front Door to Train Seat (Separate post + crossing video + multi-angle showcase)
  07: Car Parks Into Places for People (Timelapse video transformation — NOT static side-by-side!)
"""

from helpers import ae, make_promo_slide, make_reference_slide, make_visit_slide

POSTS_2 = [
    # =========================================================================
    # POST 05: THREE STREET HABITS THAT WORK ANYWHERE (SEPARATE POST)
    # =========================================================================
    {
        "slug": "05-three-street-habits",
        "title": "Three Street Habits That Work Anywhere",
        "topic_badge": "Three Street Habits",
        "url_path": "/#habits",
        "page_name": "KakiLima — Three Habits",
        "summary": "Separate post with a 3-in-1 overview slide plus animated deep dives into MIROS zebra study (74% don't yield), UWE/Sustrans continuous sidewalk curb study (91.7% yield), WHO 30 km/h speed science, and FHWA/WHO noise hierarchy.",
        "check_files": ["app/page.tsx", "content/ways.ts", "src/evidence.js"],
        "caption": """Three cheap street fixes that work in ANY Malaysian town — zero tunnels required. 🚸🌳

Before mega-projects even break ground, we can save lives with paint, kerbs, and better driving habits:
1️⃣ Teach yielding until it’s normal: A MIROS study found ~74% of Malaysian drivers do NOT give way at zebra crossings (The Borneo Post, 2018). Put pedestrian priority into every driving lesson, road test, and licence renewal — AND raise the crossing.
2️⃣ Make cars climb the sidewalk: Stop dropping the pavement for every office gate and driveway. Keep the sidewalk flat and continuous so turning cars ramp up over YOUR path — in a UK study (UWE for Sustrans), drivers gave way 91.7% of the time!
3️⃣ Build 30 km/h into the road: A speed sign on a wide straight street is a suggestion. Bend the lane with planters, narrow it with trees, and raise crossings. WHO Managing Speed data shows most pedestrians hit at 30 km/h survive, while deaths spike sharply between 40–50 km/h. Malaysia is already expanding slow school zones at RM200k–RM300k each (paultan.org, June 2026).

Bonus: on noise, trees alone only cut 1–2 dB (US FHWA & WHO) — pair them with quieter asphalt, slower speeds, electric buses & a 1.2 m solid planted wall.

Visit KakiLima at kakilima-my.vercel.app/#habits for more.

#KakiLima #JalanKita #StreetDesign #ContinuousSidewalk #30kmh #MIROS #RoadSafetyMY #WalkableMalaysia #UrbanDesign""",
        "sources": [
            ("MIROS (Borneo Post, 2018)", "About 74% of Malaysian drivers do not give way to pedestrians at zebra crossings."),
            ("UWE / Sustrans (UK Study)", "Drivers yielded 91.7% of the time where continuous level sidewalks crossed side driveways."),
            ("WHO (Managing Speed)", "Most pedestrians struck at 30 km/h survive; fatality risk climbs steeply between 40 and 50 km/h."),
            ("paultan.org (June 2026)", "Malaysia expanding self-enforcing slow school zones at RM200,000–RM300,000 per site."),
            ("US FHWA & WHO", "Noise hierarchy: trees alone cut 1–2 dB; combine lower speeds, quiet asphalt, EV buses & a 1.2 m solid wall."),
        ],
        "slides": [
            {
                "name": "01-three-habits-in-one",
                "theme": "t-asphalt-mid",
                "lockup": "KakiLima · Deep Dive",
                "pill": "3 Habits · 1 Glance",
                "alt": "Hero overview slide covering all three street habits together: teach yielding (74% MIROS), continuous level sidewalks (91.7% UK study), and self-enforcing 30 km/h streets (RM200k–300k Malaysia trials).",
                "html": """
                  <div>
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.06em;">Post 05 · Cheap Fixes That Save Lives First</div>
                    <h1 class="h-xl" style="color:#fff;margin-top:6px;">Three street habits that <span class="accent-yellow">work anywhere</span></h1>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:14px;flex:1;">
                    <div style="background:var(--lane-bus);color:#fff;border-radius:18px;overflow:hidden;display:grid;grid-template-columns:320px 1fr;flex:1;">
                      <img src="/public/img/still-teach.webp" alt="Cars stopped at raised zebra crossing" style="width:100%;height:100%;object-fit:cover;" />
                      <div style="padding:20px 24px;display:flex;flex-direction:column;justify-content:center;gap:6px;">
                        <h3 style="font-size:31px;">1. Teach it until it’s normal</h3>
                        <p style="font-size:20px;line-height:1.34;">Let people pass, then move — in every driving lesson, road test &amp; licence renewal.</p>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-moto);">MIROS: 74% don’t give way at zebras.</div>
                      </div>
                    </div>
                    <div style="background:var(--lane-walk);color:#14191f;border-radius:18px;overflow:hidden;display:grid;grid-template-columns:320px 1fr;flex:1;">
                      <img src="/public/img/still-sidewalk.webp" alt="Continuous level sidewalk across office driveway" style="width:100%;height:100%;object-fit:cover;" />
                      <div style="padding:20px 24px;display:flex;flex-direction:column;justify-content:center;gap:6px;">
                        <h3 style="font-size:31px;">2. Make cars climb the sidewalk</h3>
                        <p style="font-size:20px;line-height:1.34;">Keep pavements flat across driveways so cars ramp up and over your path.</p>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--brand);">UK study: 91.7% driver yield rate.</div>
                      </div>
                    </div>
                    <div style="background:var(--lane-bike);color:#fff;border-radius:18px;overflow:hidden;display:grid;grid-template-columns:320px 1fr;flex:1;">
                      <img src="/public/img/still-slow.webp" alt="30 km/h street with planters bending lane" style="width:100%;height:100%;object-fit:cover;" />
                      <div style="padding:20px 24px;display:flex;flex-direction:column;justify-content:center;gap:6px;">
                        <h3 style="font-size:31px;">3. Build 30 km/h into the road</h3>
                        <p style="font-size:20px;line-height:1.34;">Bend the lane with planters, narrow with trees, and raise every crossing.</p>
                        <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-moto);">Trialled in MY at RM200k–300k/school.</div>
                      </div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "02-habit-1-miros-zebra",
                "theme": "t-blue",
                "lockup": "Habit 1 · Study",
                "pill": "MIROS (2018)",
                "alt": "Animated slow-pan slide of cars yielding at a raised crossing highlighting MIROS study finding 74% of Malaysian drivers don't give way at zebra crossings.",
                "video": {"mode": "pan", "src": "public/img/still-teach.webp", "pan": "zoom_lr", "duration": 7.5, "slot": ".vslot"},
                "html": """
                  <div>
                    <div class="study-chip"><b>MALAYSIAN STUDY</b> · MIROS (The Borneo Post, 2018)</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:108px;line-height:0.92;color:var(--lane-moto);margin-top:12px;">74%</div>
                    <h2 class="h-lg" style="color:#fff;margin-top:4px;">of drivers don’t give way at zebra crossings.</h2>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #fff;">
                    <img src="/public/img/still-teach.webp" alt="Cars stopped at raised zebra crossing" />
                    <span class="year-pill y36">MOTION PAN · RAISED ZEBRA</span>
                  </div>
                  <div class="card-white" style="padding:22px 26px;">
                    <p style="font-size:22px;line-height:1.4;">Paint alone won’t stop a 1.5-tonne car. Raise the crossing to pavement height AND test pedestrian priority on every driving course and licence renewal.</p>
                  </div>
                """,
            },
            {
                "name": "03-habit-2-continuous-curb",
                "theme": "t-walk",
                "lockup": "Habit 2 · Study",
                "pill": "UWE / Sustrans UK",
                "alt": "Animated slow-pan slide of a continuous level sidewalk over an office driveway citing the UWE/Sustrans study 91.7% driver yield rate.",
                "video": {"mode": "pan", "src": "public/img/still-sidewalk.webp", "pan": "zoom_rl", "duration": 7.5, "slot": ".vslot"},
                "html": """
                  <div>
                    <div class="study-chip"><b>UK FIELD STUDY</b> · Univ. of the West of England (Sustrans)</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:108px;line-height:0.92;color:var(--brand);margin-top:12px;">91.7%</div>
                    <h2 class="h-lg" style="margin-top:4px;">yield rate when cars climb the sidewalk.</h2>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/still-sidewalk.webp" alt="Red car waiting at level sidewalk across driveway" />
                    <span class="year-pill y36">MOTION PAN · LEVEL SIDEWALK CURB</span>
                  </div>
                  <div class="card-white" style="padding:22px 26px;border:3px solid #14191f;">
                    <p style="font-size:22px;line-height:1.4;">Stop dipping the footpath for every driveway. Keep the pavement flat and make turning cars ramp up over it — drivers feel like guests, and wheels never hit a kerb.</p>
                  </div>
                """,
            },
            {
                "name": "04-habit-3-30kmh-road",
                "theme": "t-green",
                "lockup": "Habit 3 · Study",
                "pill": "WHO Managing Speed",
                "alt": "Animated slow-pan slide of a narrow planter-bent 30 km/h Malaysian street citing WHO survival science and RM200k–300k slow school zone trials.",
                "video": {"mode": "pan", "src": "public/img/still-slow.webp", "pan": "zoom_lr", "duration": 7.5, "slot": ".vslot"},
                "html": """
                  <div>
                    <div class="study-chip"><b>PUBLIC HEALTH</b> · WHO Managing Speed &amp; paultan.org (2026)</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Build <span class="accent-yellow">30 km/h</span> into the road itself</h2>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #fff;">
                    <img src="/public/img/still-slow.webp" alt="Narrow 30 km/h street with planters bending lane" />
                    <span class="year-pill y36">MOTION PAN · SELF-ENFORCING 30 KM/H</span>
                  </div>
                  <div class="grid-2">
                    <div class="card-white" style="padding:20px 22px;"><strong style="font-family:var(--font-display);font-size:24px;color:var(--signal);">WHY 30 KM/H?</strong><p style="margin-top:6px;font-size:19px;line-height:1.36;">WHO: most people hit at 30 km/h survive; fatality risk climbs steeply at 40–50 km/h.</p></div>
                    <div class="card-dark" style="padding:20px 22px;"><strong style="font-family:var(--font-display);font-size:24px;color:var(--lane-moto);">RM200K–300K / ZONE</strong><p style="margin-top:6px;font-size:19px;line-height:1.36;color:#dbe4ee;">Malaysia is expanding slow school zones right now using planters &amp; raised zebras.</p></div>
                  </div>
                """,
            },
            {
                "name": "05-noise-hierarchy",
                "theme": "t-asphalt",
                "lockup": "Bonus · Acoustic Design",
                "pill": "US FHWA & WHO",
                "alt": "6-step road noise reduction hierarchy citing US FHWA and WHO showing trees alone only cut 1–2 dB and must pair with lower speeds, quiet asphalt, electric buses, and a 1.2 m solid planted wall.",
                "html": """
                  <div>
                    <div class="study-chip"><b>ACOUSTIC GUIDANCE</b> · US FHWA &amp; WHO</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Bonus: trees alone only cut <span class="accent-yellow">1–2 dB.</span></h2>
                    <p class="copy light-sub" style="margin-top:6px;">Quiet bus stops and walkable streets stack six fixes — strongest first:</p>
                  </div>
                  <div style="background:#14191f;border-radius:18px;padding:14px 28px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div class="tl-row"><div class="tl-when">1. Source</div><div style="font-size:21px;">30–50 km/h speeds, electric buses &amp; noise cameras for illegal exhausts.</div></div>
                    <div class="tl-row"><div class="tl-when">2. Asphalt</div><div style="font-size:21px;">Quieter road surface so tyres don’t roar.</div></div>
                    <div class="tl-row"><div class="tl-when">3. Wall</div><div style="font-size:21px;"><strong>1.2 m solid planted wall</strong> right beside the car lane.</div></div>
                    <div class="tl-row"><div class="tl-when">4. Buffer</div><div style="font-size:21px;">Distance &amp; earth banks between road and homes.</div></div>
                    <div class="tl-row"><div class="tl-when">5. Echo</div><div style="font-size:21px;">Acoustic panels underneath elevated highway decks.</div></div>
                    <div class="tl-row"><div class="tl-when">6. Trees</div><div style="font-size:21px;">Shade &amp; comfort — always paired with a solid wall!</div></div>
                  </div>
                """,
            },
            make_reference_slide(
                "Three Street Habits",
                [
                    ("MIROS (Borneo Post, 2018)", "Study finding ~74% of Malaysian drivers fail to yield at pedestrian zebra crossings."),
                    ("UWE / Sustrans (UK)", "University of the West of England field study: 91.7% driver yield rate on continuous sidewalks."),
                    ("WHO (Managing Speed)", "Global Status Report on Road Safety: pedestrian survival drops sharply above 30 km/h."),
                    ("paultan.org (June 2026)", "Malaysian school-zone traffic-calming rollout costing RM200,000–RM300,000 per site."),
                    ("US FHWA & WHO", "Highway noise mitigation guidance (trees alone ~1–2 dB vs solid barriers & quieter pavement)."),
                ],
            ),
            make_visit_slide(
                "KakiLima — Three Habits",
                "/#habits",
                "Cross safely, and don’t count on luck.",
                "See all three street habits, try building a 30 km/h Malaysian street in 3D, and read every linked study.",
                [
                    ("/public/img/still-sidewalk.webp", "Continuous Sidewalks", "Make cars climb your path"),
                    ("/public/img/play.webp", "Build a Street (/3d/play)", "Test planters & crossings in 3D"),
                ],
                flap_text="THREE HABITS →",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 06: OKU ACCESSIBILITY (SEPARATE POST)
    # =========================================================================
    {
        "slug": "06-oku-accessibility",
        "title": "OKU Accessibility: Front Door to Train Seat, Zero Steps",
        "topic_badge": "OKU Safety",
        "url_path": "/oku-safety",
        "page_name": "OKU Safety",
        "summary": "Animated crossing transformation video, multi-angle showcase of the 5 zero-step links from front door to train floor, 3 Singapore LTA/MOT benchmarks, Selangor progress, and spotlighting BEAT & OKU Rights Matter.",
        "check_files": ["app/oku-safety/page.tsx", "content/access.ts", "data/advocates.ts"],
        "caption": """A lift at the LRT station means nothing if the sidewalk outside your house has a hole in it. ♿🚆

OKU, a mum with a stroller, your nenek after knee surgery, you with a suitcase — it’s the exact same trip. It only works when EVERY link in the chain is step-free:
1️⃣ Flat, continuous sidewalk (two wheelchairs wide, covered drains, zero poles in the middle)
2️⃣ Raised crossing at pavement height (tactile strip straight across + green man that waits)
3️⃣ One front door for everyone (gentle covered slope — never a hidden ramp round the back)
4️⃣ Level bus bays right outside the station door (live times on screen AND spoken aloud)
5️⃣ Roll-on train boarding (platform flush with train floor — nobody phoning ahead for a portable ramp)

Three things Malaysia can copy from Singapore (same rain, same heat):
• 200 km of sheltered walkways added since 2018 — 400 m around every MRT (LTA 2025).
• 1,008 Green Man+ crossings where seniors & disabled tap a card for extra time (MOT SG 2022) — OKU cards & MyKad already exist!
• 77 old footbridges retrofitted with lifts (+30 planned). Zero new jejantas without lifts.

Disabled Malaysians — including BEAT and OKU Rights Matter — should sign off every station & walkway design BEFORE concrete is poured.

Visit OKU Safety at kakilima-my.vercel.app/oku-safety for the interactive scroll walkthrough & sources.

#KakiLima #OKUSafety #AccessibleMalaysia #BarrierFreeMY #OKU #WalkableKL #ShahAlam #PublicTransportMY""",
        "sources": [
            ("Singapore LTA (2025)", "~200 km of sheltered walkways added since 2018, reaching 400 m around every MRT station."),
            ("Singapore MOT (2022)", "1,008 Green Man+ card-tap crossings; 77 footbridges retrofitted with lifts (+30 planned)."),
            ("Media Selangor (Aug 2026)", "Prasarana invited disabled passengers to audit an LRT3 Shah Alam Line station."),
            ("Media Selangor (Dec 2026)", "Selangor has 87 km of pedestrian paths and plans 30 km more in Shah Alam & Klang."),
            ("BEAT & OKU Rights Matter", "Disabled Malaysian advocates pushing for barrier-free public transport as a legal duty, not charity."),
        ],
        "slides": [
            {
                "name": "01-cover-crossing-video",
                "theme": "t-white",
                "lockup": "KakiLima · Deep Dive",
                "pill": "OKU Accessibility",
                "alt": "Animated video cover of a family, student, and wheelchair user crossing a road as it transforms into a raised, protected crossing.",
                "video": {"mode": "clip", "src": "docs/clips/crossing.mp4", "speed": 1.0, "duration": 8.0, "slot": ".vslot"},
                "html": f"""
                  <div class="road-sign">
                    <div style="font-family:var(--font-display);font-weight:800;font-size:20px;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.08em;margin-bottom:10px;">
                      Post 06 · Barrier-Free Malaysia {ae("267f", 26)}
                    </div>
                    <h1 class="h-hero" style="color:#fff;">Front door to seat — <span class="accent-yellow">zero steps.</span></h1>
                    <p style="margin-top:14px;font-size:25px;line-height:1.38;color:#e9f2ff;font-weight:600;">
                      A lift at the station means nothing if the pavement outside your gate drops into a drain. Every link has to work.
                    </p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/link-crossing.webp" alt="Wheelchair user and stroller crossing a raised zebra" />
                    <span class="year-pill y36">ANIMATED · RAISED CROSSING</span>
                    <div class="img-caption-bar">OKU, parents with strollers, nenek after knee surgery — universal access helps everyone.</div>
                  </div>
                """,
            },
            {
                "name": "02-five-link-showcase-video",
                "theme": "t-sky-pale",
                "lockup": "5 Unbroken Links",
                "pill": "Multi-Angle Showcase",
                "alt": "Multi-angle drone-style video panning sequentially through the 5 step-free links: level sidewalk, raised crossing, covered front ramp, level bus bays, and roll-on train platform.",
                "video": {
                    "mode": "drone_showcase",
                    "images": [
                        "public/img/link-overview.webp",
                        "public/img/link-crossing.webp",
                        "public/img/link-walk.webp",
                        "public/img/link-bus.webp",
                        "public/img/link-platform.webp",
                    ],
                    "duration": 12.5,
                    "slot": ".vslot",
                },
                "html": """
                  <div>
                    <h2 class="h-lg">One trip, <span class="accent-blue">five unbroken links</span></h2>
                    <p class="copy" style="margin-top:6px;">Watch the entire journey from your gate to your train seat without a single kerb, gap, or back-door ramp:</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/link-overview.webp" alt="3D overview of step-free link from homes to station" />
                    <span class="year-pill y36">SHOWCASE · ALL 5 STEP-FREE LINKS</span>
                  </div>
                  <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px;text-align:center;">
                    <div class="card-white" style="padding:12px 6px;font-weight:800;font-size:17px;"><span class="accent-blue" style="display:block;font-family:var(--font-display);font-size:26px;">1</span>Flat walk</div>
                    <div class="card-white" style="padding:12px 6px;font-weight:800;font-size:17px;"><span class="accent-blue" style="display:block;font-family:var(--font-display);font-size:26px;">2</span>Raised zebra</div>
                    <div class="card-white" style="padding:12px 6px;font-weight:800;font-size:17px;"><span class="accent-blue" style="display:block;font-family:var(--font-display);font-size:26px;">3</span>1 front ramp</div>
                    <div class="card-white" style="padding:12px 6px;font-weight:800;font-size:17px;"><span class="accent-blue" style="display:block;font-family:var(--font-display);font-size:26px;">4</span>Level bus</div>
                    <div class="card-yellow" style="padding:12px 6px;font-weight:800;font-size:17px;"><span style="display:block;font-family:var(--font-display);font-size:26px;">5</span>Roll-on rail</div>
                  </div>
                """,
            },
            {
                "name": "03-what-every-link-needs",
                "theme": "t-white",
                "lockup": "Design Checklist",
                "pill": "No Detours",
                "alt": "Clear checklist of physical requirements for each of the 5 OKU links: two wheelchairs wide, covered drains, one main covered slope, audio arrival boards, and level train boarding.",
                "html": """
                  <div>
                    <h2 class="h-lg">No hidden ramps round the side.<br /><span class="accent-blue">One front door for everyone.</span></h2>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:13px;flex:1;">
                    <div class="card-sunk" style="padding:18px 24px;border-left:8px solid var(--lane-bus);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:25px;">1. Sidewalk &amp; 2. Crossing</h3>
                      <p style="font-size:20px;margin-top:4px;">Two wheelchairs wide, covered drains, zero poles blocking the centre, tactile strips straight across raised 30 km/h crossings.</p>
                    </div>
                    <div class="card-sunk" style="padding:18px 24px;border-left:8px solid var(--lane-moto);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:25px;">3. One main covered entrance</h3>
                      <p style="font-size:20px;margin-top:4px;">Same wide gentle slope for wheels and feet, covered from crossing to wide fare gates, with a staffed counter on the ground floor.</p>
                    </div>
                    <div class="card-sunk" style="padding:18px 24px;border-left:8px solid var(--lane-bike);flex:1;display:flex;flex-direction:column;justify-content:center;">
                      <h3 style="font-size:25px;">4. Level bus bay &amp; 5. Roll-on train</h3>
                      <p style="font-size:20px;margin-top:4px;">Bus and train floors flush with platforms; live times on screen AND spoken aloud; lifts to every platform with working backups.</p>
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-copy-singapore",
                "theme": "t-asphalt",
                "lockup": "Regional Proof",
                "pill": "Same Rain, Same Heat",
                "alt": "Three proven initiatives from Singapore LTA and MOT: 200 km of sheltered walkways (400 m around MRTs), 1,008 Green Man+ tap crossings, and 77 footbridges retrofitted with lifts.",
                "html": """
                  <div>
                    <div class="study-chip"><b>1 HOUR AWAY</b> · Singapore LTA (2025) &amp; MOT (2022)</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">Three things to <span class="accent-yellow">copy from Singapore</span></h2>
                    <p class="copy light-sub" style="margin-top:6px;">Same tropical heat, same 4:30 p.m. monsoon rain. Zero new tech needed — just a decision:</p>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:16px;flex:1;">
                    <div class="card-white" style="padding:22px 26px;flex:1;display:flex;align-items:center;gap:24px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:56px;color:var(--lane-bus);min-width:195px;line-height:1;">200 km</div>
                      <div><h3 style="font-size:27px;">Sheltered roof 400 m around every MRT</h3><p style="font-size:20px;margin-top:4px;">Added since 2018 (LTA 2025). Start with 400 m around every LRT &amp; MRT here.</p></div>
                    </div>
                    <div class="card-white" style="padding:22px 26px;flex:1;display:flex;align-items:center;gap:24px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:56px;color:var(--lane-bike);min-width:195px;line-height:1;">1,008</div>
                      <div><h3 style="font-size:27px;">Green Man+ crossings that wait</h3><p style="font-size:20px;margin-top:4px;">Tap a card for more green time (MOT 2022). OKU cards &amp; MyKad already exist!</p></div>
                    </div>
                    <div class="card-yellow" style="padding:22px 26px;flex:1;display:flex;align-items:center;gap:24px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:56px;min-width:195px;line-height:1;">77+</div>
                      <div><h3 style="font-size:27px;">Lifts retrofitted onto old jejantas</h3><p style="font-size:20px;margin-top:4px;font-weight:700;">77 done (+30 planned). Zero new footbridges without lifts; retrofit busiest first.</p></div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "05-local-start-and-advocates",
                "theme": "t-white",
                "lockup": "Ask The Users",
                "pill": "Local Progress",
                "alt": "Slide highlighting local progress in Selangor (LRT3 OKU audit; 87 km + 30 km paths) and crediting disabled Malaysian groups BEAT and OKU Rights Matter.",
                "html": """
                  <div>
                    <h2 class="h-lg">It has started here — <span class="accent-blue">now let OKU sign off designs</span></h2>
                    <p class="copy muted" style="margin-top:6px;">I can get accessibility details wrong. Disabled Malaysians should inspect &amp; sign off designs <em>before</em> they’re built.</p>
                  </div>
                  <div class="grid-2">
                    <div class="card-sunk" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-bus);">LRT3 OKU AUDIT (AUG 2026)</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.38;">Prasarana invited disabled passengers to survey a Shah Alam Line station and flag what to fix (Media Selangor).</p>
                    </div>
                    <div class="card-sunk" style="padding:22px;">
                      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-bike);">SELANGOR WALKWAYS (DEC 2026)</div>
                      <p style="margin-top:8px;font-size:20px;line-height:1.38;">87 km of paths built + 30 km more planned in Shah Alam &amp; Klang linking to LRT3 (Media Selangor).</p>
                    </div>
                  </div>
                  <div class="card-dark" style="padding:24px 28px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:25px;color:var(--lane-moto);">WHO TO LISTEN TO IN MALAYSIA</div>
                    <div class="grid-2" style="gap:14px;">
                      <div style="background:#fff;color:#0b3f94;padding:18px;border-radius:12px;"><strong style="font-family:var(--font-display);font-size:24px;display:block;">BEAT</strong><span style="font-size:18px;color:#4c5763;">Barrier-free Environment &amp; Accessible Transport (co-founded by Christine Lee)</span></div>
                      <div style="background:#fff;color:#0b3f94;padding:18px;border-radius:12px;"><strong style="font-family:var(--font-display);font-size:24px;display:block;">OKU Rights Matter</strong><span style="font-size:18px;color:#4c5763;">Explaining disability &amp; transit access as a legal duty, not charity</span></div>
                    </div>
                  </div>
                """,
            },
            make_reference_slide(
                "OKU Accessibility",
                [
                    ("Singapore LTA (2025)", "~200 km of sheltered walkways added since 2018 (400 m around every MRT station)."),
                    ("Singapore MOT (2022)", "1,008 Green Man+ card-tap crossings; 77 footbridges fitted with lifts (+30 planned)."),
                    ("Media Selangor (Aug 2026)", "Prasarana OKU passenger accessibility survey of an LRT3 Shah Alam Line station."),
                    ("Media Selangor (Dec 2026)", "87 km existing Selangor pedestrian paths + 30 km more planned in Shah Alam & Klang."),
                    ("The Star & Malaysiakini", "BEAT advocacy for inclusive, barrier-free public transit services."),
                    ("okurightsmatter.com", "Malaysia disability & public transport rights resource."),
                ],
            ),
            make_visit_slide(
                "OKU Safety",
                "/oku-safety",
                "From your front door to your train seat, without one step.",
                "Scroll the interactive crossing animation and inspect all 5 Blender 3D station-link renders on the site.",
                [
                    ("/public/img/link-crossing.webp", "Raised Crossing", "Road rises to meet wheels"),
                    ("/public/img/link-platform.webp", "Level Boarding", "Roll straight onto the train"),
                ],
                flap_text="OKU SAFETY  3D",
            ),
            make_promo_slide(),
        ],
    },

    # =========================================================================
    # POST 07: CAR PARKS INTO PLACES FOR PEOPLE (TIMELAPSE VIDEO!)
    # =========================================================================
    {
        "slug": "07-carparks-into-hangouts",
        "title": "Car Parks Into Places for People (Timelapse)",
        "topic_badge": "Goal 3 · Car Parks",
        "url_path": "/#carpark",
        "page_name": "KakiLima — Car Park",
        "summary": "Smooth medium-paced timelapse video (NOT static side-by-side) transforming an empty Shah Alam hypermarket car park into cafés, a garden, futsal, pasar malam & cinema — plus EdgeProp 70% parking rule & Spain/London retail studies.",
        "check_files": ["app/page.tsx", "content/plan.ts", "app/worth-it/page.tsx"],
        "caption": """Watch an empty, baking-hot hypermarket car park turn into somewhere everyone actually wants to hang out. ☕⚽🌳

Rather than a static before/after photo, Slide 01 is a smooth timelapse of Goal 3:
• The hypermarket stays open — nothing gets torn down.
• Landowners get tax breaks to stack surface parking into ONE compact shaded garage (with ground-floor food stalls & a sheltered bus stop).
• The freed tarmac becomes a curved row of cafés around a garden & fountain (Bukit Tunku energy, given to people instead of bumpers), futsal courts, a playground, pasar malam, and an outdoor cinema.

And why are Malaysian commercial car parks so massive?
• EdgeProp notes a common planning rule requires 2 bays per 1,000 sq ft — making parking almost 70% as big as the usable space inside the shop!
• “Will shops lose sales?” A Spanish bank-card study (Yoshimura et al., Cities 2022) found walkable streets boost café & restaurant sales, and Transport for London found walkers/transit riders spend 40% more/month locally (+93% more foot traffic).

Honest trade-off: you park in a shaded building a 2-minute walk away instead of right outside the shutter.

Visit KakiLima at kakilima-my.vercel.app/#carpark to scrub the full timelapse & explore it in 3D!

#KakiLima #JalanKita #CarParksToParks #ThirdPlaces #ShahAlam #WalkableMalaysia #ParkingReform #PasarMalam #UrbanismMY""",
        "sources": [
            ("EdgeProp Malaysia", "2 parking bays per 1,000 sq ft makes parking almost 70% as big as usable shop/office space."),
            ("Yoshimura et al. (Cities, 2022)", "Bank-card payment study across Spain: walkable streets sell more, especially cafés & restaurants."),
            ("Transport for London (via road.cc)", "Walkers, cyclists & transit riders spend +40%/mo in local shops vs drivers; +93% walking on improved high streets."),
        ],
        "slides": [
            {
                "name": "01-carpark-timelapse-video",
                "theme": "t-sky",
                "lockup": "Jalan Kita · Goal 3",
                "pill": "Timelapse Video",
                "alt": "Smooth timelapse video transforming an empty tarmac hypermarket car park in Shah Alam into a stacked parking garage, curved cafés around a fountain garden, futsal court, night market stalls, and outdoor cinema.",
                "video": {"mode": "clip", "src": "public/video/carpark-tall.mp4", "speed": 1.9, "duration": 12.5, "slot": ".vslot"},
                "html": """
                  <div class="road-sign" style="padding:26px 32px;">
                    <div class="shield-row">
                      <svg class="shield" style="width:66px;height:72px;" viewBox="0 0 48 52"><path d="M24 2 45 13v26L24 50 3 39V13z" fill="#ffc20e" stroke="#14191f" stroke-width="3" stroke-linejoin="round"/><text x="24" y="36" text-anchor="middle" font-size="28" font-weight="900" fill="#14191f" font-family="Overpass, sans-serif">3</text></svg>
                      <h1 class="h-lg" style="color:#fff;font-size:50px;">From musty car park to <span class="accent-yellow">where everyone hangs out</span></h1>
                    </div>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/carpark-2036.webp" alt="Timelapse of hypermarket car park turning into café plaza and park" />
                    <span class="year-pill y36">TIMELAPSE · TARMAC → PRETTY SHOPS</span>
                    <div class="img-caption-bar">Same hypermarket in Shah Alam, kept open. Stack the cars in one building — turn the front yard into life.</div>
                  </div>
                """,
            },
            {
                "name": "02-how-it-happens",
                "theme": "t-white",
                "lockup": "How It Works",
                "pill": "Policy + Design",
                "alt": "Breakdown of Goal 3: tax breaks for landowners who stack parking, curved cafés around a fountain garden, futsal/playground/pasar malam/outdoor cinema, and honest 2-minute walk trade-off.",
                "html": """
                  <div>
                    <h2 class="h-xl">Same hypermarket.<br /><span class="accent-blue">A front yard you’d stay in.</span></h2>
                    <p class="lead muted" style="margin-top:8px;">Near my home in Shah Alam sits a hypermarket with a car park the size of a neighbourhood. Most of it sits empty.</p>
                  </div>
                  <div class="card-sunk" style="padding:26px 28px;flex:1;display:flex;flex-direction:column;justify-content:center;">
                    <ul class="bullet-list" style="gap:18px;">
                      <li><span class="dot dot-bus"></span><span><strong>Tax breaks for landowners</strong> who move underused surface parking into one compact building (or underground).</span></li>
                      <li><span class="dot dot-moto"></span><span><strong>Park &amp; ride ground floor:</strong> small shop lots, food stalls, and a sheltered bus stop right at the base of the parking building.</span></li>
                      <li><span class="dot dot-bike"></span><span><strong>Curved row of cafés around a fountain garden</strong> — Bukit Tunku energy, given to people instead of bumpers.</span></li>
                      <li><span class="dot dot-red"></span><span><strong>Day &amp; night life:</strong> futsal courts, playground, pasar malam stalls, and an outdoor cinema where hot tarmac was.</span></li>
                    </ul>
                  </div>
                  <div class="tradeoff-box">
                    <span class="tradeoff-label">Honest Trade-Off</span>
                    <span>You park in a shaded building a 2-minute walk away instead of right outside the shutter.</span>
                  </div>
                """,
            },
            {
                "name": "03-70-percent-parking-rule",
                "theme": "t-yellow",
                "lockup": "Why So Much Tarmac?",
                "pill": "EdgeProp Analysis",
                "alt": "Bold yellow data slide explaining Malaysia's 2 bays per 1,000 sq ft rule makes parking nearly 70% as big as the usable shop space inside (EdgeProp).",
                "html": """
                  <div>
                    <div class="study-chip"><b>PLANNING RULE</b> · EdgeProp Malaysia</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:132px;line-height:0.9;margin-top:14px;">~70%</div>
                    <h2 class="h-xl" style="margin-top:8px;">as big as the shop itself — just for parked cars.</h2>
                  </div>
                  <div class="card-dark" style="padding:28px 30px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div>
                      <div style="font-family:var(--font-display);font-weight:900;font-size:28px;color:var(--lane-moto);">2 PARKING BAYS PER 1,000 SQ FT</div>
                      <p style="margin-top:10px;font-size:23px;line-height:1.42;color:#e2e8f0;">
                        A common rule in Malaysia demands 2 bays for every 1,000 sq ft of shop or office. Include driving lanes and ramps, and we force every commercial centre to surround itself with baking tarmac.
                      </p>
                    </div>
                    <div>
                      <div style="font-size:18px;font-weight:700;color:#cfd8e3;margin-bottom:8px;">USABLE SHOP FLOOR vs REQUIRED PARKING FOOTPRINT</div>
                      <div style="display:grid;grid-template-columns:10fr 7fr;gap:10px;height:66px;">
                        <div style="background:var(--lane-bus);border-radius:10px;display:grid;place-items:center;font-family:var(--font-display);font-weight:900;font-size:24px;">SHOP (100%)</div>
                        <div style="background:var(--lane-moto);color:#14191f;border-radius:10px;display:grid;place-items:center;font-family:var(--font-display);font-weight:900;font-size:24px;">PARKING (~70%)</div>
                      </div>
                    </div>
                  </div>
                """,
            },
            {
                "name": "04-retail-sales-studies",
                "theme": "t-blue",
                "lockup": "Retail Evidence",
                "pill": "Spain & London Studies",
                "alt": "Two studies showing walkable streets help retail: Yoshimura et al. (Cities, 2022) Spain card-payment study and Transport for London (+40% monthly local shop spend, +93% foot traffic).",
                "html": """
                  <div>
                    <div class="study-chip"><b>REAL RETAIL DATA</b> · Cities Journal (2022) &amp; TfL</div>
                    <h2 class="h-xl" style="color:#fff;margin-top:12px;">“Won’t shops lose <span class="accent-yellow">customers?”</span></h2>
                  </div>
                  <div class="card-white" style="padding:26px 28px;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:22px;color:var(--lane-bus);">YOSHIMURA ET AL., CITIES JOURNAL (2022)</div>
                    <h3 style="font-size:31px;margin-top:6px;">Walking streets sold more in Spain</h3>
                    <p style="margin-top:8px;font-size:21px;line-height:1.4;">Bank-card payment data showed shops on pedestrianised streets tended to sell more than car streets — strongest for <strong>cafés and restaurants</strong> (results vary by shop type).</p>
                  </div>
                  <div class="card-yellow" style="padding:26px 28px;flex:1;display:flex;flex-direction:column;justify-content:space-between;">
                    <div style="font-family:var(--font-display);font-weight:900;font-size:22px;">TRANSPORT FOR LONDON (TFL)</div>
                    <div class="grid-2" style="gap:18px;margin-top:10px;">
                      <div><div style="font-family:var(--font-display);font-weight:900;font-size:68px;line-height:0.95;">+40%</div><p style="font-size:20px;font-weight:700;margin-top:6px;">more spent/month in local shops by walkers &amp; transit riders vs drivers.</p></div>
                      <div><div style="font-family:var(--font-display);font-weight:900;font-size:68px;line-height:0.95;">+93%</div><p style="font-size:20px;font-weight:700;margin-top:6px;">more people walking on improved high streets.</p></div>
                    </div>
                    <p style="font-size:19px;font-weight:700;">You can’t stop for a kopi at 90 km/h.</p>
                  </div>
                """,
            },
            make_reference_slide(
                "Goal 3 · Car Parks",
                [
                    ("EdgeProp Malaysia", "“Reduce parking, reduce traffic congestion” — 2 bays/1,000 sq ft (~70% of usable building footprint)."),
                    ("Yoshimura et al. (2022)", "Cities journal (DOI 10.1016/j.cities.2021.103468): Spain card-payment study on pedestrianised retail sales."),
                    ("Transport for London", "TfL high-street audit (via road.cc): +40% monthly local spend by walkers/transit riders; +93% footfall."),
                ],
            ),
            make_visit_slide(
                "KakiLima — Car Park",
                "/#carpark",
                "Same hypermarket, new front yard.",
                "Scrub the full 3D transformation from tarmac to evening night market and read how Goal 3 would happen.",
                [
                    ("/public/img/carpark-2036.webp", "Watch the Timelapse", "kakilima-my.vercel.app/#carpark"),
                    ("/public/img/map.webp", "3D Map (/3d/map)", "Explore Goal 3 in 2026 vs 2036"),
                ],
                flap_text="CAR PARKS → 3D",
            ),
            make_promo_slide(),
        ],
    },
]
