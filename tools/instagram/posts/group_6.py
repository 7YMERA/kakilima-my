"""Topic Post 15: The gridlock warning, and the bus lane that was dropped in 2017. The owner's first post.

The three 3D clips are not in git. Before a full build, run `npx vite build`, serve public/ on port 5301, then for jam, theirs, stop, mine, train, trainjam and trainwide (the trains with H=1000):
    node tools/asia-jaya/film.cjs http://127.0.0.1:5301 jam tools/asia-jaya/clips/jam.mp4
The two maps come from tools/brt-map/film.cjs (plan and both, saved as map-plan.mp4 and map-both.mp4).

The owner's rule: words are there from the first frame and never move. Only cars, buses, trains and maps move behind them.
"""

from helpers import ae, make_promo_slide, make_reference_slide, make_visit_slide

CLIPS = "tools/asia-jaya/clips"
BERNAMA = "https://www.bernama.com/en/general/news.php?id=2652486"
BERNAMA_2 = "https://www.bernama.com/en/general/news.php?id=2652482"
HANSARD = "https://cljlaw.com/files/hansard/DR/pdf/DR-28112017.pdf"


def _clip(name: str, src: str = "", behind: bool = False) -> dict:
    return {"mode": "clip", "src": src or f"{CLIPS}/{name}.mp4", "speed": 1.0, "duration": 10.0, "slot": ".scene" if behind else ".vslot", "behind": behind}


def _frame(name: str, pill: str, border: str = "#fff") -> str:
    return f"""<div class="img-frame vslot" style="flex:1;border:4px solid {border};">
      <img src="/{CLIPS}/{name}.jpg" alt="" /><span class="year-pill y-blue">{pill}</span></div>"""


def _scene(name: str, pill: str, cards: str, style: str = "") -> str:
    """Footage edge to edge, with still cards standing on it. An empty pill leaves it out."""
    tag = f'<span class="year-pill y-blue">{pill}</span>' if pill else ""
    return f"""<div class="scene" style="{style}"><img class="footage" src="/{CLIPS}/{name}.jpg" alt="" />{tag}{cards}</div>"""


def _card(head: str, body: str, cls: str = "card-white") -> str:
    return f"""<div class="{cls}" style="padding:20px 32px;">
      <h3 style="font-size:42px;line-height:1.1;">{head}</h3><p style="margin-top:6px;font-size:29px;line-height:1.32;font-weight:500;">{body}</p></div>"""


def _quote(malay: str, english: str, where: str, size: int = 46) -> str:
    return f"""<div class="card-dark" style="display:flex;flex-direction:column;gap:14px;padding:28px 34px;border-left:10px solid var(--lane-moto);">
      <p style="font-family:var(--font-display);font-weight:800;font-size:{size}px;line-height:1.24;">“{malay}”</p>
      <p style="font-size:31px;line-height:1.35;color:#d5dde5;">{english}</p>
      <p style="font-size:24px;font-weight:700;color:var(--lane-moto);">{where}</p></div>"""


def _stops(title: str, names: list[str], start: float, mixed: bool = False) -> str:
    """One column of the route. A name ending in * is shared with LRT3. Only the buses on the line move."""
    items = "".join(f'<li class="{"shared" if n.endswith("*") else ""}">{n.rstrip("*")}{"<span class=shared-pill style=animation:none>LRT3</span>" if n.endswith("*") else ""}</li>' for n in names)
    buses = "".join(f'<span class="runner" style="--d:{start - k * 5}s"></span>' for k in range(2))
    return f"""<div class="card-sunk" style="padding:24px 20px;">
      <div style="font-family:var(--font-display);font-weight:900;font-size:23px;color:var(--lane-bus);margin-bottom:18px;">{title}</div>
      <div class="brt-stops" style="position:relative;overflow:hidden;"><ul class="brt-stops big{' mixed' if mixed else ''}">{items}</ul>{buses}</div></div>"""


def _leg(icon: str, name: str, note: str, bus: bool = False) -> str:
    """One step of the trip from home to work. The two bus steps are yellow."""
    look = "background:var(--lane-moto);color:#14191f;" if bus else "background:#14191f;color:#fff;"
    return f"""<div style="{look}flex:1;display:flex;align-items:center;gap:28px;border-radius:16px;padding:0 34px;">
      {ae(icon, 66)}<div style="font-family:var(--font-display);font-weight:900;font-size:50px;flex:1;">{name}</div><div style="font-size:30px;font-weight:700;">{note}</div></div>"""


def _count(word: str, english: str, n: int) -> str:
    chip = "background:#d92332;color:#fff;" if n == 0 else "background:#fff;color:#14191f;"
    return f"""<div style="display:flex;align-items:center;justify-content:space-between;">
      <span style="font-family:var(--font-display);font-weight:900;font-size:44px;">{word} <span style="font-family:var(--font-sans);font-weight:500;font-size:30px;color:#d5dde5;">{english}</span></span>
      <span style="{chip}font-family:var(--font-display);font-weight:900;font-size:46px;line-height:1;padding:12px 0 6px;width:96px;text-align:center;border-radius:12px;">{n}</span></div>"""


def _stat(n: str, what: str) -> str:
    return f"""<div class="card-white" style="padding:20px 22px;"><div style="font-family:var(--font-display);font-weight:900;font-size:60px;line-height:1;padding-top:8px;">{n}</div><p style="font-size:28px;line-height:1.28;font-weight:600;margin-top:6px;">{what}</p></div>"""


def _with_strip(ref: dict) -> dict:
    """The sources stay still. The map moves in a strip under them."""
    strip = f'<div class="img-frame vslot" style="height:210px;flex:none;border:3px solid #fff;"><img src="/{CLIPS}/map-both.jpg" alt="" style="width:100%;height:100%;object-fit:cover;" /></div>'
    cut = ref["html"].rindex('<div class="source-box"')
    return {**ref, "html": ref["html"][:cut] + strip + ref["html"][cut:], "video": _clip("map-both")}


POSTS_6 = [
    {
        "slug": "15-did-you-hear-about-the-gridlock",
        "title": "Did You Hear About the Gridlock?",
        "topic_badge": "Klang Valley gridlock",
        "url_path": "/bring-back-brt",
        "page_name": "Bring Back the BRT",
        "summary": "Post this one first. A traffic expert’s December 2026 warning that parts of the Klang Valley could hit gridlock within five years, the KL–Klang BRT that was dropped in 2017 because it “overlaps” with LRT3, what the Hansard says and leaves out, and why trains still need buses.",
        "check_files": ["app/bring-back-brt/page.tsx", "src/brt/asia-jaya.js", "tools/asia-jaya/film.cjs"],
        "caption": """Did you hear about the gridlock?

On 28 December 2026, a traffic expert at UPM told Bernama that parts of the Klang Valley could be stuck within five years if nothing changes. His example: 3 km could take up to two hours at peak time. You could walk that in about 45 minutes.

So take the train, right? He drives to work too. He said there’s no bus from the station to his office.

Now, did you know there was a plan for a bus lane from Klang to Pasar Seni? 34 km, down the middle of the Federal Highway. In November 2017 it was dropped because it “overlaps” with LRT3, now the Shah Alam Line.

I traced 23 of its stops. It “overlaps” at 4.

Then I read the Hansard. In the minister’s whole answer, “stesen” comes up zero times. So does “rumah”. Nobody asked how you get from your house to the train.

To be fair, they said LRT3 would do more, and it’s open now. I’m glad it is. But a train stops at stations, and you don’t live at one. Buses do the rest.

So put the Federal Highway back on the bus lane list. One lane, rush hour, six months. Cars do lose a lane, so time both. If it doesn’t work, take it out.

How do you get from home to your station? Tell me below 👇

Every source, and the stop in 3D: kakilima-my.vercel.app/bring-back-brt
The 3D scenes are my own models, not an official plan. The Hansard translations are mine.

#KakiLima #KlangValley #FederalHighway #BRT #PublicTransportMY""",
        "linkedin": """Parts of the Klang Valley could hit “functional gridlock” within five years.

That’s from Prof Dr Law Teik Hua, who heads UPM’s Road Safety Research Centre. He told Bernama on 28 December 2026 that it could happen if development and car numbers keep growing faster than the transport system. His example: a 3 km trip taking up to two hours at peak time.

The part that stayed with me is that he drives to work too. He said there’s no bus from the station to his office.

We nearly had a bus lane on one of our busiest roads. The KL to Klang BRT was planned to run 34 km, from Pasar Seni to Klang, down the middle of the Federal Highway. In November 2017 the federal government dropped it because it would overlap with LRT3.

So I read the Hansard from 28 November 2017:

→ The minister said cancelling it didn’t mean the BRT had no benefit.
→ She said LRT3 would have the bigger impact, and that the trend was towards the MRT.
→ The words for “station” and “home” don’t appear once in her answer.

To be fair, LRT3 opened in June 2026 and it reaches places the bus lane wouldn’t have. But I traced 23 of the BRT’s stops, and only four are shared. Trains and buses do different jobs: one moves a lot of people between stations, the other gets them to the station.

A smaller step is still possible. Rapid Bus named the Federal Highway for a bus lane trial in October 2024. I found no date for it in the articles I read on 2 January 2027. I’d try one lane, at rush hour, for six months, and time both the buses and the cars.

If you work in transport: what would it take to run that trial?

Every source is here: https://kakilima-my.vercel.app/bring-back-brt

A personal project. The 3D scenes are my own models, not an official plan, and the Hansard translations are mine.

#PublicTransport #UrbanPlanning #Malaysia #KlangValley""",
        "sources": [
            ("Bernama, 28 December 2026", f"The gridlock warning: five years, 3 km in up to two hours, and his “no intervention” condition. {BERNAMA}"),
            ("Bernama, 28 December 2026 (second story)", f"Why the same expert drives to work, and what the train costs him. {BERNAMA_2}"),
            ("Hansard, Dewan Rakyat, 28 November 2017, pages 5–7", f"The full answer on the KL–Klang BRT, in Malay (unrevised copy). Word counts are mine and cover the minister’s words only. {HANSARD}"),
            ("The Edge, January 2017", "34 km from Pasar Seni to Klang. https://theedgemalaysia.com/article/spad-invites-bids-kuala-lumpur-klang-brt"),
            ("Free Malaysia Today, 15 April 2017", "25 stations, 40 minutes instead of 70, in the middle of the highway. http://www.freemalaysiatoday.com/category/nation/2017/04/15/kl-klang-brt-service-ready-in-two-years-says-liow/"),
            ("Wikipedia, BRT Federal Line", "The stops, traced by me. 23 found; the transport minister said 25. https://en.wikipedia.org/wiki/BRT_Federal_Line"),
            ("The Star, 22 October 2024 and 22 May 2026", "Rapid Bus names four roads for bus lanes, then gives dates for three. https://www.thestar.com.my/metro/metro-news/2024/10/22/kuala-lumpur-bus-lanes-a-success-to-be-expanded https://www.thestar.com.my/metro/metro-news/2026/05/22/three-new-bus-lanes-for-kl-city"),
            ("The Star, 28 June 2026", "LRT3 opens as the Shah Alam Line. https://www.thestar.com.my/news/nation/2026/06/28/anwar-launches-rm1663bil-lrt3-shah-alam-line"),
        ],
        "slides": [
            {
                "name": "01-cover-gridlock",
                "theme": "t-blue",
                "lockup": "KakiLima",
                "pill": "Klang Valley",
                "alt": "Cover: did you hear about the gridlock? Below, a 3D view looking down on packed cars, ending on a bus stuck in the same jam.",
                "video": _clip("jam"),
                "html": f"""
                  <div class="road-sign-yellow">
                    <h1 class="h-hero">Did you hear about the gridlock?</h1>
                    <p style="margin-top:16px;font-size:31px;font-weight:700;line-height:1.35;">An expert says parts of the Klang Valley could be stuck within five years.</p>
                  </div>
                  {_frame("jam", "My own 3D model")}
                """,
            },
            {
                "name": "02-three-km-two-hours",
                "theme": "t-asphalt",
                "lockup": "The Warning",
                "pill": "28 Dec 2026",
                "alt": "3 km could take up to two hours at peak time, a traffic expert told Bernama. Walking 3 km takes about 45 minutes. Behind it, cars crawl along a 3D highway.",
                "video": _clip("", "public/video/one-more-lane-tall.mp4", behind=True),
                "html": f"""
                  <h2 class="h-xl">A traffic expert’s example of how bad it could get</h2>
                  {_scene("one-more-lane", "My own 3D model", """
                  <div class="card-dark" style="padding:24px 36px;border-left:10px solid #d92332;"><div style="font-size:34px;font-weight:700;">3 km by car, at peak time</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:104px;line-height:1;color:var(--lane-moto);margin-top:12px;">Up to 2 hours</div></div>
                  <div class="card-white" style="padding:24px 36px;"><div style="font-size:34px;font-weight:700;">3 km on foot</div>
                    <div style="font-family:var(--font-display);font-weight:900;font-size:80px;line-height:1;margin-top:10px;">About 45 min</div></div>
                  <div class="card-dark" style="font-size:22px;padding:14px 22px;">Prof Dr Law Teik Hua, UPM Road Safety Research Centre, to Bernama. The walk is my own sum, at 4 km/h.</div>""")}
                """,
            },
            {
                "name": "03-functional-gridlock",
                "theme": "t-yellow",
                "lockup": "What It Means",
                "pill": "“Functional gridlock”",
                "alt": "What functional gridlock means: cars barely move, you can’t tell when you’ll arrive, and one jam spreads to the next area. It could happen in several areas if nothing changes. Behind it, a 3D highway full of slow cars.",
                "video": _clip("", "public/video/federal-highway-tall.mp4", behind=True),
                "html": f"""
                  <h2 class="h-xl">He calls it “functional gridlock”</h2>
                  {_scene("federal-highway", "My own 3D model", _card("Cars barely move", "Not everywhere, all day. In certain places, at certain times.") + _card("You can’t plan around it", "The same trip takes a different time every day.") + _card("It spreads", "One area jams up, then the areas around it do too.") + '<div class="card-dark" style="font-size:27px;font-weight:600;line-height:1.35;padding:16px 32px;">That’s if homes and cars keep growing faster than our transport, and nobody steps in.</div>')}
                """,
            },
            {
                "name": "04-he-drives-too",
                "theme": "t-asphalt",
                "lockup": "So Take The Train?",
                "pill": "Same expert",
                "alt": "The same expert drives to work. He told Bernama: after I get off the train, there’s no bus to the office. Public transport would take him nearly three hours, with about RM8 a day for parking and nearly RM10 for e-hailing. Behind it, trains pass above a jammed highway.",
                "video": _clip("train", behind=True),
                "html": f"""
                  <h2 class="h-xl">So take the train, right? <span class="accent-yellow">He drives too.</span></h2>
                  {_scene("train", "My own 3D model", """
                  <div class="card-dark" style="padding:28px 34px;border-left:10px solid var(--lane-moto);">
                    <p style="font-family:var(--font-display);font-weight:800;font-size:54px;line-height:1.2;">“After I get off the train, there’s <mark class="hl">no bus</mark> to the office.”</p>
                    <p style="font-size:25px;font-weight:700;color:var(--lane-moto);margin-top:12px;">Prof Dr Law Teik Hua, to Bernama</p></div>
                  <div class="grid-3">""" + _stat("~3 hours", "to work by public transport") + _stat("RM8", "a day to park at the station") + _stat("~RM10", "a day for e-hailing") + "</div>")}
                """,
            },
            {
                "name": "05-you-dont-live-at-a-station",
                "theme": "t-blue",
                "lockup": "Door To Door",
                "pill": "Why buses matter",
                "alt": "A trip from home to work: home, bus, train, bus, work. The two bus steps are yellow.",
                "html": f"""
                  <h2 class="h-xl">A train stops at stations. You don’t live at one.</h2>
                  <div style="flex:1;display:flex;flex-direction:column;gap:16px;">
                    {_leg("1f3e0", "Home", "")}
                    {_leg("1f68c", "Bus", "gets you to the train", True)}
                    {_leg("1f686", "Train", "does the long part")}
                    {_leg("1f68c", "Bus", "gets you to the door", True)}
                    {_leg("1f3e2", "Work", "")}
                  </div>
                  <p style="font-size:34px;font-weight:700;line-height:1.35;">Take the buses out and a lot of people can’t reach the train at all.</p>
                """,
            },
            {
                "name": "06-there-was-a-plan",
                "theme": "t-yellow",
                "lockup": "Did You Know?",
                "pill": "KL–Klang BRT",
                "alt": "There was a plan for a bus lane from Klang to Pasar Seni: 34 km, 25 stations, 40 minutes instead of 70. Behind it, a simplified map with buses running from Klang to Pasar Seni.",
                "video": _clip("map-plan", behind=True),
                "html": f"""
                  <h2 class="h-hero">There was a plan. Klang to Pasar Seni, by bus.</h2>
                  {_scene("map-plan", "", '<div class="grid-3">' + _stat("34 km", "with its own lane on the Federal Highway") + _stat("25", "stations along the way") + _stat("40 min", "KL to Klang, down from 70 by public transport") + '</div><div class="card-dark" style="font-size:22px;padding:14px 22px;">The Edge, January 2017, and Free Malaysia Today, April 2017. These were the plan’s own numbers.</div>')}
                """,
            },
            {
                "name": "07-what-it-looked-like",
                "theme": "t-asphalt",
                "lockup": "The Stop They Drew",
                "pill": "Asia Jaya",
                "alt": "3D model of the planned Asia Jaya stop: covered platforms in the middle of the Federal Highway, with orange buses in their own lanes beside the jam.",
                "video": _clip("theirs"),
                "html": f"""
                  <div><h2 class="h-xl">This is what they drew for Asia Jaya</h2>
                  <p style="margin-top:14px;font-size:31px;line-height:1.35;font-weight:500;">Buses in the middle with their own lane. The jam stays beside them.</p></div>
                  {_frame("theirs", "My 3D copy of the government’s picture")}
                """,
            },
            {
                "name": "08-dropped",
                "theme": "t-asphalt",
                "lockup": "Parliament, 28 Nov 2017",
                "pill": "From the Hansard",
                "alt": "Hansard quote: “cadangan projek BRT ini akan bertindih dengan cadangan projek LRT 3.” In English: this proposed BRT will overlap with the proposed LRT3. Behind it, a simplified map of the bus lane and LRT3.",
                "video": _clip("map-both", behind=True),
                "html": f"""
                  <h2 class="h-xl">Then in 2017 they dropped it, because it “overlaps”</h2>
                  {_scene("map-both", "", _quote('cadangan projek BRT ini akan <mark class="hl">bertindih</mark> dengan cadangan projek LRT 3.', "“This proposed BRT will <strong>overlap</strong> with the proposed LRT3.”", "Minister in the Prime Minister’s Department · Hansard, page 6", 48) + '<div class="card-white" style="font-size:28px;font-weight:600;padding:16px 34px;">LRT3 is the Shah Alam Line, the one that opened in June 2026.</div>')}
                """,
            },
            {
                "name": "09-four-of-23",
                "theme": "t-white",
                "lockup": "The “Overlap”",
                "pill": "4 of 23 stops",
                "alt": "The cancelled BRT’s 23 traced stops are listed in three columns while small buses run down the line. Four are yellow because LRT3 shares them: Stadium Shah Alam, SIRIM, UiTM and Klang.",
                "video": {"mode": "live", "duration": 10.0},
                "html": f"""
                  <div>
                    <h2 class="h-xl">It “overlaps” at <span class="accent-blue">4 of 23 stops</span></h2>
                    <p class="muted" style="margin-top:12px;font-size:25px;line-height:1.35;font-weight:500;">I traced 23 stops. The transport minister said 25, so a couple may be missing. SIRIM on LRT3 isn’t built yet.</p>
                  </div>
                  <div class="grid-3" style="flex:1;">
                    {_stops("CITY LOOP", ["Pasar Seni", "Dayabumi", "Sultan Sulaiman", "Jalan Travers", "KL Sentral", "Bangsar", "Mid Valley"], 0)}
                    {_stops("DOWN THE HIGHWAY", ["Universiti", "Jalan Gasing", "Taman Jaya", "Asia Jaya", "Seksyen 51", "Seri Setia", "Setia Jaya", "Subang Jaya"], -1.5)}
                    {_stops("SHAH ALAM, KLANG", ["Batu Tiga", "Stadium*", "Shah Alam", "SIRIM*", "UiTM*", "Seksyen 7", "Berkeley", "Klang*"], -3, True)}
                  </div>
                """,
            },
            {
                "name": "10-zero-times",
                "theme": "t-asphalt",
                "lockup": "I Read The Whole Answer",
                "pill": "From the Hansard",
                "alt": "Words in the minister’s answer. MRT: 4. LRT: 4. Stesen, station: 0. Rumah, home: 0. Jalan kaki, walking: 0. Behind it, people wait at a 3D copy of the planned bus stop.",
                "video": _clip("stop", behind=True),
                "html": f"""
                  <h2 class="h-xl">I counted the words in the minister’s answer</h2>
                  {_scene("stop", "My 3D copy of the government’s picture", '<div class="card-dark" style="display:flex;flex-direction:column;gap:10px;padding:24px 34px;">' + _count("MRT", "", 4) + _count("LRT", "", 4) + _count("Stesen", "station", 0) + _count("Rumah", "home", 0) + _count("Jalan kaki", "walking", 0) + '</div><div class="card-white" style="padding:20px 34px;"><p style="font-size:34px;font-weight:700;line-height:1.3;">So how do you get from your house to the train? Nobody brought it up.</p><p style="font-size:22px;font-weight:500;margin-top:8px;">Dewan Rakyat, 28 November 2017, pages 5–7. My count, the minister’s words only.</p></div>')}
                """,
            },
            {
                "name": "11-the-trend",
                "theme": "t-asphalt",
                "lockup": "The Other Reason",
                "pill": "From the Hansard",
                "alt": "Two Hansard quotes. “Trendnya lebih kepada menuju MRT”: the trend is more towards the MRT. And “tidak bermakna cadangan projek BRT Kuala Lumpur-Klang tidak memberi manfaat”: this doesn’t mean the BRT has no benefit. Behind it, trains and buses pass a jam in 3D.",
                "video": _clip("trainjam", behind=True),
                "html": f"""
                  <h2 class="h-xl">They picked trains because of the <span class="accent-yellow">“trend”</span></h2>
                  {_scene("trainjam", "My concept, not an official plan", _quote('trendnya lebih kepada <mark class="hl">menuju MRT</mark>.', "“The trend is more <strong>towards the MRT</strong>.”", "Hansard, page 7", 44) + _quote('ini <mark class="hl">tidak bermakna</mark> cadangan projek BRT Kuala Lumpur-Klang tidak memberi manfaat.', "“This <strong>doesn’t mean</strong> the proposed KL–Klang BRT has no benefit.”", "Hansard, page 6", 36))}
                """,
            },
            {
                "name": "12-to-be-fair",
                "theme": "t-green",
                "lockup": "To Be Fair",
                "pill": "The Other Side",
                "alt": "Three fair points: the government said LRT3 would have the bigger impact; LRT3 is open and reaches other neighbourhoods; and a bus lane takes a lane from cars. Behind it, a train, buses and a jam side by side in 3D.",
                "video": _clip("trainwide", behind=True),
                "html": f"""
                  <h2 class="h-xl">To be fair to them</h2>
                  {_scene("trainwide", "My concept, not an official plan", _card("They wanted the bigger impact", "They looked at how many people each line would cover, and said LRT3 would do more.") + _card("LRT3 is open, and I’m glad", "It reaches neighbourhoods this bus lane never would have.") + _card("Cars would lose a lane", "That’s real. A bus lane only makes sense if it moves more people."))}
                """,
            },
            {
                "name": "13-we-need-both",
                "theme": "t-blue",
                "lockup": "Same Stop, My Changes",
                "pill": "We need both",
                "alt": "The same 3D stop with my changes: a zebra crossing with lights, a covered path, a blue footbridge with lifts, and green bicycle lanes. My concept, not an official plan.",
                "video": _clip("mine"),
                "html": f"""
                  <div><h2 class="h-xl">Trains and buses aren’t rivals. We need both.</h2>
                  <p style="margin-top:14px;font-size:31px;line-height:1.35;font-weight:500;">I rebuilt their stop and added a crossing, a flyover with lifts, and bicycle lanes.</p></div>
                  {_frame("mine", "My concept, not an official plan")}
                """,
            },
            {
                "name": "14-the-ask",
                "theme": "t-yellow",
                "lockup": "The Ask",
                "pill": "One Lane, Six Months",
                "alt": "Put the Federal Highway back on the list. One lane, rush hour, six months. Below, a 3D concept film of buses passing the jam in their own blue lane.",
                "video": {"mode": "clip", "src": "public/video/federal-highway-loop.mp4", "speed": 0.8, "duration": 10.0, "slot": ".vslot"},
                "html": """
                  <div>
                    <h2 class="h-hero">Put the Federal Highway back on the list.</h2>
                    <p style="margin-top:16px;font-size:30px;font-weight:700;line-height:1.35;">Rapid Bus named it for a bus lane in 2024. I can’t find a date. So try one lane, rush hour, six months, and time the cars too.</p>
                  </div>
                  <div class="img-frame vslot" style="flex:1;border:4px solid #14191f;">
                    <img src="/public/img/federal-highway.webp" alt="" />
                    <span class="year-pill y-blue">My concept, not an official plan</span>
                  </div>
                """,
            },
            {
                "name": "15-your-turn",
                "theme": "t-blue",
                "lockup": "Your Turn",
                "pill": "Tell me below",
                "alt": "How do you get from home to your station? A: I walk. B: bus. C: I drive and park. D: e-hailing. E: I gave up and drive the whole way.",
                "html": f"""
                  <h2 class="h-hero">How do you get from home to your station?</h2>
                  <div style="flex:1;display:flex;flex-direction:column;gap:16px;">
                    {"".join(f'<div class="card-white" style="flex:1;display:flex;align-items:center;gap:30px;padding:0 34px;"><span style="font-family:var(--font-display);font-weight:900;font-size:58px;color:var(--lane-bus);width:52px;padding-top:10px;">{a}</span><span style="font-size:42px;font-weight:700;">{t}</span></div>' for i, (a, t) in enumerate([("A", "I walk"), ("B", "Bus"), ("C", "I drive there and park"), ("D", "E-hailing"), ("E", "I gave up. I drive the whole way.")]))}
                  </div>
                  <p style="font-size:36px;font-weight:700;">Comment your letter, and your station. {ae("1f447", 46)}</p>
                """,
            },
            _with_strip(
                make_reference_slide(
                    "Gridlock & BRT",
                    [
                        ("Bernama, 28 December 2026", "Two stories: the gridlock warning, and why the same expert drives to work."),
                        ("Hansard, Dewan Rakyat, 28 November 2017", "Pages 5–7, in Malay, unrevised copy. Translations and word counts are mine."),
                        ("The Edge, Jan 2017 · Free Malaysia Today, Apr 2017", "34 km, 25 stations, and 40 minutes instead of 70, in the original plan."),
                        ("Wikipedia, BRT Federal Line", "The 23 stops I traced, and the LRT3 stops they share."),
                        ("The Star, 22 October 2024 and 22 May 2026", "Rapid Bus names four roads for bus lanes. Three got dates. I found none for the Federal Highway as of 2 January 2027, which doesn’t mean it was dropped."),
                        ("The Star, 28 June 2026", "LRT3 opens as the Shah Alam Line."),
                    ],
                    "Every link is in the caption file on GitHub, and the BRT ones are on kakilima-my.vercel.app/bring-back-brt. The 3D scenes are my own models, not an official plan. Map: simplified, rail lines © OpenStreetMap contributors.",
                )
            ),
            {
                **make_visit_slide(
                    "Bring Back the BRT",
                    "/bring-back-brt",
                    "See the stop they cancelled, in 3D.",
                    "Turn it around, then switch to my version. My concept, not an official plan.",
                    [
                        ("/public/img/brt/asia-jaya.webp", "Their Plan", "Rebuilt from their picture"),
                        ("/public/img/brt/bridge.webp", "Inside a BRT Stop", "Three ways in, in 3D"),
                    ],
                    flap_text="WE NEED BOTH",
                ),
            },
            make_promo_slide(),
        ],
    },
]
