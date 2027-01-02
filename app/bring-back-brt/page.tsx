import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import BusRoute from "@/components/BusRoute";
import FederalFilm from "@/components/FederalFilm";
import { Fold } from "@/components/Fold";
import { History, PilotFilm, TheList } from "@/components/Pilot";
import Src from "@/components/Src";
import { buttonVariants } from "@/components/ui/button";

export const metadata: Metadata = {
  title: "Bring back the BRT",
  description: "KL to Klang nearly got a bus with its own lane. See it on the Federal Highway in 3D, walk into a stop, and read why it was cancelled.",
};

const star = (path: string) => `https://www.thestar.com.my/news/nation/${path}`;

const star2015 = "https://www.thestar.com.my/News/Nation/2015/10/06/BRT-KLKlang-line-expected-to-be-ready-by-2018/";
const wiki = { name: "Wikipedia, BRT Federal Line", href: "https://en.wikipedia.org/wiki/BRT_Federal_Line" };

const reasons = [
  {
    title: "It’s cheap to build",
    body: "The road is already there. A stop is a platform, a roof, gates and a safe way across, not a tunnel or a new viaduct.",
  },
  {
    title: "It’s easy to add more",
    body: "If a new neighbourhood grows, you can add a stop near it. You can’t do that quickly with a train line.",
  },
  {
    title: "It reaches people the LRT doesn’t",
    body: "About 60% of Klang Valley homes are 1 to 3 km from a rail station. That’s a long walk in our heat, so people drive. A bus that skips the jam can bring them in.",
  },
];

const prices = [
  { name: "KL to Klang BRT", km: "about RM59 million per km", w: "13.4%", bg: "bg-lane-bus", note: "An analyst’s RM2 billion estimate from 2017, for 34 km" },
  { name: "Shah Alam Line (LRT3)", km: "about RM440 million per km", w: "100%", bg: "bg-signal", note: "RM16.63 billion for 37.8 km, opened in 2026" },
];

const busLanes = [
  {
    when: "Early 1980s",
    body: "KL tries a bus lane on Jalan Ipoh. It fades away because nobody enforces it.",
    s: { name: "Paul Barter, 2004 (PDF)", href: "https://lkyspp.nus.edu.sg/docs/default-source/faculty-publications/paul-a-barter/barter-lockin-in-kl-idpr-paper.pdf?sfvrsn=9230940b_2" },
  },
  {
    when: "1997",
    body: "Bus lanes go in on the city’s main roads. By 2004 most had been dropped, says the same paper. A 2011 study called them almost non-existent, and weak enforcement was the first reason it listed.",
    s: { name: "Meliti and Hamsa, 2011 (PDF)", href: "https://www.jstage.jst.go.jp/article/easts/9/0/9_0_986/_pdf" },
  },
  {
    when: "2023",
    body: "Rapid Bus’s chief executive says that without enforcement they’d need about 41 more buses, so keeping the lanes clear is the better deal.",
    s: { name: "Malay Mail", href: "https://www.malaymail.com/news/malaysia/2023/07/14/rapid-bus-stricter-enforcement-to-clear-bus-lanes-in-kl/79820" },
  },
  {
    when: "2025",
    body: "City Hall fines 23 drivers for using bus lanes in the whole year. Three had paid. Meanwhile a test with cameras on three buses kept spotting drivers in the lane, over 1,300 on average. It was only a test, so nobody was fined.",
    s: { name: "Berita Harian, in Malay", href: "https://www.bharian.com.my/amp/berita/nasional/2026/02/1506383/lebih-1300-secara-purata-pemandu-kenderaan-dikesan-ceroboh-lorong" },
  },
  {
    when: "Now",
    body: "The newer lanes work. Rapid Bus says buses there went from about 10 to 20 km/h at rush hour and save 5 to 20 minutes. Another 47 km is planned by the end of 2027.",
    s: { name: "The Star, May 2026", href: "https://www.thestar.com.my/metro/metro-news/2026/05/22/three-new-bus-lanes-for-kl-city" },
  },
];

// Word for word from the Dewan Rakyat Hansard, 28 November 2017. The minister is in the Prime Minister's Department.
const hansard = [
  ["cadangan projek BRT ini akan bertindih dengan cadangan projek LRT 3.", "This proposed BRT will overlap with the proposed LRT3.", "6"],
  ["ini tidak bermakna cadangan projek BRT Kuala Lumpur-Klang tidak memberi manfaat.", "This doesn’t mean the proposed KL–Klang BRT has no benefit.", "6"],
  ["Mula-mula kita merasa hendak membina BRT ini.", "At first we felt we wanted to build this BRT.", "7"],
];

const rebuilt = [
  { href: "/3d/asia-jaya", img: "/img/brt/asia-jaya.webp", title: "Their stop, rebuilt in 3D", text: "I matched their picture from the same spot: the platforms, the canopies and the orange buses. You can turn it around.", alt: "3D model of the same view: white-roofed platforms in the middle of a highway, passing under a flyover, with orange buses beside them." },
  { href: "/3d/asia-jaya?plan=mine", img: "/img/brt/asia-jaya-mine.webp", title: "The same stop, with my changes", text: "A flyover for people, a crossing and an underpass, with lifts, plus bicycle lanes on both sides.", alt: "The same 3D stop with a blue covered footbridge over the highway, a zebra crossing with lights, a covered path to the platform and green bicycle lanes." },
];

const brt = [
  ["34 km", "from Pasar Seni to Klang"],
  ["25", "stations, linked to the LRT, MRT and KTM"],
  ["40 min", "from KL to Klang, down from 70"],
  ["400,000", "trips a day, by the planners’ own forecast"],
];

// Pictures of /3d/brt, and the same facts its WAYS list shows (src/brt/station.js).
const ways = [
  { way: "bridge", title: "Over the road", facts: "90 m walk, 6.3 m up and down again", body: "Stairs, an escalator and a lift on each side. A roof keeps you dry.", catch: "It’s the biggest climb. If the lift breaks, some people can’t get in at all.", alt: "A roofed blue flyover crosses jammed cars and lands on the bus platform. Escalators and a glass lift go up to it." },
  { way: "crossing", title: "Across it", facts: "70 m walk, all flat", body: "The shortest way in, and the easiest with a wheelchair or a pram.", catch: "Only safe at 50 km/h or less. That’s a city street, not the Federal Highway.", alt: "A wide red and white crossing with traffic lights goes past stopped cars to the platform in the middle." },
  { way: "under", title: "Under it", facts: "85 m walk, 4.7 m down and up again", body: "A shorter climb than the flyover, because people need less headroom than lorries.", catch: "It has to stay bright, busy and dry. KL floods fast.", alt: "The ground is cut open to show glass walls around stairs and a passage under the road. Someone pushes a pram along it." },
];
const inside = [
  { img: "gates", title: "Tap in first", body: "You pay at a gate, like the MRT. Nobody queues beside the driver.", alt: "Ticket gates under a blue sign that says Tap in here. Someone pushes a pram through the wide gate." },
  { img: "platform", title: "Roll straight on", body: "The platform is as high as the bus floor, behind glass doors.", alt: "The platform from above with its roof off. A bus waits on each side, and people walk level through the doors." },
  { img: "express", title: "Pass the jam", body: "A second lane at the stop lets the express go by.", alt: "A bus runs beside the station in its blue lane, next to three rows of jammed cars." },
];

// The references on Wikipedia’s BRT Federal Line page, oldest first. Web Archive copies are for pages that are gone.
const archive = (at: string, url: string) => `https://web.archive.org/web/${at}/${url}`;
const reading = [
  { name: "SPAD’s BRT page, 2013 (archived)", href: archive("20130924013930", "http://www.spad.gov.my/projects/2013/bus-rapid-transit-brt") },
  { name: "Public Works Department, BRT project, 2013 (archived)", href: archive("20180612140829", "https://www.jkr.gov.my/cpum/__blank?mod=department&menutype=section&task=view&task2=readmore&id=88&deptid=2") },
  { name: "Public Works Department, BRT status, 2013 (archived)", href: archive("20180612142426", "https://www.jkr.gov.my/cpum/__blank?mod=department&menutype=section&task=view&task2=readmore&id=77&deptid=2") },
  { name: "The Star, more people leaving the car at home, May 2014", href: "https://www.thestar.com.my/News/Nation/2014/05/13/Many-going-carless-to-work-Klang-Valley-folk-now-opting-for-public-transportation-to-beat-jams/" },
  { name: "New Straits Times, service to start in March (archived)", href: archive("20150402090630", "http://dev.nst.com.my/node/59818") },
  { name: "Focus Malaysia, on property prices, 2015 (archived)", href: archive("20150323081316", "http://www.focusmalaysia.my/Assets/Property%20prices%20to%20rise%20with%20BRT") },
  { name: "The Star, how it would ease the jam, April 2015", href: "https://www.thestar.com.my/Metro/Community/2015/04/06/Ticket-to-clearer-roads-Planned-BRT-system-will-help-ease-traffic-congestion-on-Federal-Highway/" },
  { name: "The Star, Sunway as a contender, June 2015", href: "https://www.thestar.com.my/Business/Business-News/2015/06/08/BRT-lane-boost-for-Sunway-Construction/?style=biz" },
  { name: "The Star, ready by 2018, October 2015", href: star2015 },
  { name: "paultan.org, ready by 2018, October 2015", href: "https://paultan.org/2015/10/06/bus-rapid-transit-brt-kl-klang-line-ready-by-2018/" },
  { name: "paultan.org, Budget 2016, October 2015", href: "https://paultan.org/2015/10/23/budget-2016-mrt-lrt-extension-brt-hsr-updates/" },
  { name: "The Malaysian Insider, Prasarana awaits the green light (archived)", href: archive("20160304050317", "http://www.themalaysianinsider.com/citynews/greater-kl/article/prasarana-awaits-green-light-for-brt-federal-highway-line/prasarana-awaits-green-light-for-brt-federal-highway-line") },
  { name: "SPAD’s Klang Valley transit map, 2016 (archived)", href: archive("20161021133938", "http://www.spad.gov.my/sites/default/files/gkl_klv_integrated_transit_map.jpg") },
  { name: "SPAD asks for bids, January 2017 (archived)", href: archive("20170202002948", "http://www.spad.gov.my/media-centre/media-releases/2017/spad-conducts-request-proposal-rfp-implement-bus-rapid-transit-brt") },
  { name: "FMT, ready in two years, April 2017", href: "https://www.freemalaysiatoday.com/category/nation/2017/04/15/kl-klang-brt-service-ready-in-two-years-says-liow/" },
  { name: "The Edge, shelved, November 2017", href: "https://theedgemalaysia.com/article/rm2b-klklang-busway-shelved" },
  { name: "SPAD’s notice cancelling the tender, 2017 (archived PDF)", href: archive("20171201034137", "http://www.spad.gov.my/sites/default/files/annulment_notice_spad_website_v1.13.pdf") },
  { name: "The Malaysian Insight, shelved, November 2017", href: "https://www.themalaysianinsight.com/s/24304/" },
  { name: "Malay Mail, the overlap with LRT3, November 2017", href: "https://www.malaymail.com/news/malaysia/2017/11/28/kl-klang-brt-scrubbed-due-to-overlap-with-lrt3-says-putrajaya/1520125" },
  { name: "The Malaysian Reserve, scrapped, November 2017", href: "https://themalaysianreserve.com/2017/11/29/rm2b-kl-klang-brt-project-scrapped/" },
];

export default function BringBackBrtPage() {
  return (
    <div className="pb-24">
      <section aria-labelledby="top" className="bg-lane-bus text-paint">
        <div className="shell grid items-start gap-x-12 gap-y-10 py-14 lg:grid-cols-[5fr_7fr] lg:py-20">
          <div>
            <h1 id="top" className="text-hero leading-[0.92] font-black tracking-[-0.035em]">
              Bring back the BRT
            </h1>
            <p className="mt-6 text-lead">
              It’s a bus with its own lane and proper stations. We nearly got one from KL to Klang, and I really want it back.
            </p>
            <p className="mt-8 flex flex-wrap gap-3">
              <a href="/3d/brt" className={buttonVariants({ className: "border-lane-moto! bg-lane-moto! text-[#14191f]! hover:underline" })}>
                Walk through a stop in 3D
              </a>
              <a href="#federal-highway" className={buttonVariants({ className: "border-[#fff]! bg-transparent! text-[#fff]! hover:underline" })}>
                See it on the highway
              </a>
            </p>
          </div>
          <PilotFilm />
        </div>
      </section>

      {/* 1. What it would look like */}
      <section aria-labelledby="federal-highway" className="carpark-section">
        <div className="shell pt-20 pb-8">
          <h2 id="federal-highway" className="max-w-4xl text-h1">
            The Federal Highway is ours again. Let’s use it.
          </h2>
          <p className="mt-5 max-w-2xl text-lead">The tolls ended on 1 January 2018 and the government got the whole road back. Here’s what I’d fit on it, without knocking down a single building.</p>
          <Src s={{ name: "Malay Mail, on who runs it now", href: "https://www.malaymail.com/news/malaysia/2018/02/05/whos-in-charge-of-the-federal-highway-now/1569847" }} />
        </div>
        <FederalFilm />
      </section>
      <div className="bg-asphalt text-paint">
        <div className="shell flex flex-wrap items-center justify-between gap-x-10 gap-y-4 py-6">
          <p className="max-w-2xl text-small">My concept, not an official plan. Some stretches are tighter than this, so it would need a proper survey first.</p>
          <a href="/3d/play" className={buttonVariants({ className: "border-lane-moto! bg-lane-moto! text-[#14191f]! hover:underline" })}>
            Fit a bus lane on a street yourself
          </a>
        </div>
      </div>

      {/* 2. How you’d use it */}
      <section aria-labelledby="stop" className="shell pt-20">
        <h2 id="stop" className="max-w-4xl text-h1">
          How do you catch a bus in the middle of a highway?
        </h2>
        <p className="mt-5 max-w-2xl text-lead">Over the road, across it or under it. I built all three, so pick one and walk in.</p>
        <ul className="mt-10 grid gap-x-8 gap-y-12 lg:grid-cols-3">
          {ways.map((w) => (
            <li key={w.way}>
              <a href={`/3d/brt?way=${w.way}`} className="group block">
                <Image src={`/img/brt/${w.way}.webp`} alt={w.alt} width={1200} height={800} sizes="(min-width: 1024px) 420px, 100vw" className="h-auto w-full rounded-md" />
                <h3 className="mt-4 text-h3 underline decoration-2 underline-offset-4 group-hover:text-brand">
                  {w.title}
                  <span className="sr-only">: walk in, in 3D</span>
                </h3>
              </a>
              <p className="mt-1 font-bold">{w.facts}</p>
              <p className="mt-2">{w.body}</p>
              <p className="mt-2">
                <strong>The catch:</strong> {w.catch}
              </p>
            </li>
          ))}
        </ul>
        <h3 className="mt-16 text-h2">Then it works like a train station</h3>
        <ol className="mt-6 grid gap-x-8 gap-y-10 lg:grid-cols-3">
          {inside.map((w) => (
            <li key={w.img}>
              <Image src={`/img/brt/${w.img}.webp`} alt={w.alt} width={1200} height={800} sizes="(min-width: 1024px) 420px, 100vw" className="h-auto w-full rounded-md" />
              <h4 className="mt-4 font-display text-h3 font-extrabold">{w.title}</h4>
              <p className="mt-1">{w.body}</p>
            </li>
          ))}
        </ol>
        <div className="mt-10 flex flex-wrap items-center gap-x-8 gap-y-3">
          <a href="/3d/brt" className={buttonVariants({ variant: "primary" })}>
            Go inside the stop
          </a>
          <p className="text-small text-muted">My concept, not an official plan.</p>
        </div>
      </section>

      {/* 3. It was real */}
      <section aria-labelledby="brt" className="mt-20 bg-lane-moto text-[#14191f]">
        <div className="shell py-20">
          <div className="grid items-center gap-x-14 gap-y-10 lg:grid-cols-[1fr_auto]">
            <div>
              <h2 id="brt" className="text-h1">
                I didn’t make this up
              </h2>
              <p className="mt-5 max-w-2xl text-lead">This was the government’s own plan, KL to Klang down the middle of the Federal Highway. In 2015, officials said it would be ready by 2018.</p>
              <p className="flex flex-wrap gap-x-8">
                <Src s={{ name: "The Star, October 2015", href: star2015 }} />
                <Src s={wiki} />
              </p>
            </div>
            {/* The only copy we have is 330 px wide, so it stays small */}
            <figure className="w-full max-w-[330px]">
              <Image src="/img/brt/spad-asia-jaya.webp" alt="Artist’s impression: covered bus platforms run down the middle of a busy highway, under a flyover. Orange buses have their own lanes beside them." width={330} height={185} unoptimized className="h-auto w-full rounded-md" />
              <figcaption className="mt-2 text-small">Their version: an artist’s impression of the stop at Asia Jaya. Picture by SPAD, the old transport commission, from Wikipedia.</figcaption>
            </figure>
          </div>
          <ul className="mt-10 grid gap-x-8 gap-y-10 md:grid-cols-2">
            {rebuilt.map((r) => (
              <li key={r.href}>
                <a href={r.href} className="group block">
                  <Image src={r.img} alt={r.alt} width={1200} height={675} className="h-auto w-full rounded-md" />
                  <h3 className="mt-4 text-h3 underline underline-offset-4 group-hover:no-underline">{r.title}</h3>
                </a>
                <p className="mt-2">{r.text}</p>
              </li>
            ))}
          </ul>
          <p className="mt-4 text-small">My concept, not an official plan. I worked out the sizes from the picture, so they’re estimates.</p>
          <dl className="mt-10 grid grid-cols-2 gap-x-10 gap-y-8 lg:grid-cols-4">
            {brt.map(([n, what]) => (
              <div key={what} className="flex flex-col-reverse justify-end border-t-4 border-[#14191f] pt-3">
                <dt>{what}</dt>
                <dd className="font-display text-h2 font-black">{n}</dd>
              </div>
            ))}
          </dl>
          <Src s={{ name: "The Edge, January 2017", href: "https://theedgemalaysia.com/article/spad-invites-bids-kuala-lumpur-klang-brt" }} />
          <Fold label="See every stop it would have made" topic="the route">
            <BusRoute />
          </Fold>
        </div>
      </section>

      {/* 4. Why we don’t have it */}
      <section aria-labelledby="cancelled" className="shell pt-20">
        <h2 id="cancelled" className="max-w-4xl text-h1">
          Then they said it “overlaps”
        </h2>
        <div className="mt-8 grid gap-x-14 gap-y-8 lg:grid-cols-2">
          <div>
            <blockquote className="border-l-4 border-lane-bus pl-5">
              <p lang="ms" className="text-h3 font-bold">
                “{hansard[0][0]}”
              </p>
              <p className="mt-2 text-lead">{hansard[0][1]}</p>
            </blockquote>
            <p className="mt-4">A federal minister told Parliament that on 28 November 2017. The translation is mine. The train was LRT3, now the Shah Alam Line.</p>
            <Src s={{ name: "Hansard, page 6 (PDF, in Malay, unrevised)", href: "https://cljlaw.com/files/hansard/DR/pdf/DR-28112017.pdf#page=7" }} />
          </div>
          <div>
            <p className="text-lead">
              I traced 23 of the stops. <strong>The two lines share four.</strong> The bus goes straight down the highway, and the train goes through other neighbourhoods.
            </p>
            <p className="mt-4">Nobody cancels a highway because there’s already a road nearby. Two ways to get home means that when one breaks down, you still get home.</p>
            <p className="mt-4">Building both at once would have been messy, I’ll give them that. But LRT3 opened in June 2026. There’s nothing left to clash with, and the transport minister said back in 2017 that the highway has space in the middle.</p>
            <Src s={{ name: "FMT, on the space in the middle", href: "https://www.freemalaysiatoday.com/category/nation/2017/04/15/kl-klang-brt-service-ready-in-two-years-says-liow/" }} />
          </div>
        </div>
        <Fold label="What else the minister said" topic="the Hansard">
          <div className="max-w-3xl">
            {hansard.slice(1).map(([malay, english, page]) => (
              <blockquote key={malay} className="mt-6 border-l-4 border-lane-bus pl-5">
                <p lang="ms" className="font-bold">
                  “{malay}”
                </p>
                <p className="mt-1">{english}</p>
                <p className="mt-1 text-small text-muted">Hansard, page {page}</p>
              </blockquote>
            ))}
            <p className="mt-6">So it wasn’t useless. They said LRT3 would have the bigger impact, and that they couldn’t build both at that time.</p>
          </div>
        </Fold>
        <Fold label="How it got here, 2017 to 2026" topic="timeline">
          <p className="mt-6 max-w-3xl">
            The transport commission called it the most important of 12 bus corridors, and asked companies to bid in January 2017. By the middle of the year, a council chaired by the prime minister had dropped it. The bidders got a short notice on a website.
          </p>
          <Src s={{ name: "The Edge, on how it was dropped", href: "https://theedgemalaysia.com/article/rm2b-klklang-busway-shelved" }} />
          <History />
        </Fold>
      </section>

      {/* 5. Why it’s still worth it */}
      <section aria-labelledby="everyone" className="shell pt-20">
        <h2 id="everyone" className="max-w-4xl text-h1">
          Why I still want it
        </h2>
        <p className="mt-5 max-w-3xl text-lead">I take the bus to work, and so do a lot of people. It already goes where we’re going. It just sits in the same jam as everyone else.</p>
        <div className="mt-10 grid gap-x-12 gap-y-8 lg:grid-cols-3">
          {reasons.map((r) => (
            <div key={r.title}>
              <h3 className="text-h3">{r.title}</h3>
              <p className="mt-2">{r.body}</p>
            </div>
          ))}
        </div>
        <Src s={{ name: "Letter in The Star, on the 60%", href: "https://www.thestar.com.my/opinion/letters/2022/09/08/solving-the-last-mile-problem" }} />
        <div className="mt-8 grid items-center gap-x-10 gap-y-3 rounded-md bg-lane-moto p-6 text-[#14191f] sm:grid-cols-[auto_1fr] sm:p-8">
          <p className="font-display text-hero leading-none font-black">RM50</p>
          <div>
            <h3 className="text-h2">Everything’s expensive now. This isn’t.</h3>
            <p className="mt-2 max-w-2xl">A car eats petrol, tolls and repairs every month. With a My50 pass, Malaysians get 30 days of unlimited Rapid KL trains and buses. This one should work with the same pass.</p>
            <p className="flex flex-wrap items-center gap-x-8">
              <Src s={{ name: "Rapid KL, on My50", href: "https://myrapid.com.my/our-products/my50" }} />
              <Src s={{ name: "RinggitPlus, on the price", href: "https://ringgitplus.com/en/blog/personal-finance-news/klang-valley-commuters-have-some-relief-as-fuel-prices-keep-climbing.html" }} />
              <Link href="/worth-it#car" className="inline-flex min-h-11 items-center font-bold underline underline-offset-4">
                What does your car cost you?
              </Link>
            </p>
          </div>
        </div>
        <div id="price">
          <Fold label="What it costs next to the Shah Alam Line" topic="price">
            <dl className="mt-8 grid max-w-4xl gap-8">
              {prices.map((p) => (
                <div key={p.name}>
                  <dt className="font-bold">
                    {p.name}: <span className="font-display text-h3 font-extrabold">{p.km}</span>
                  </dt>
                  <dd className="mt-2">
                    <span aria-hidden="true" className={`block h-9 rounded-sm ${p.bg}`} style={{ width: p.w }} />
                    <span className="mt-1.5 block text-small">{p.note}</span>
                  </dd>
                </div>
              ))}
            </dl>
            <p className="mt-6 max-w-3xl">
              It’s not a perfect comparison. One is an old estimate, the other is a finished line that runs mostly above the road and has bigger trains. A BRT on its own flyover costs more too: Sunway’s was RM117 million per km. I’m not saying skip the trains. <strong>I want both, and the bus can come first.</strong>
            </p>
            <p className="flex flex-wrap gap-x-8">
              <Src s={{ name: "The Edge, on the RM2 billion and Sunway", href: "https://theedgemalaysia.com/article/rm2b-klklang-busway-shelved" }} />
              <Src s={{ name: "The Star, on the Shah Alam Line", href: star("2026/06/28/anwar-launches-rm1663bil-lrt3-shah-alam-line") }} />
            </p>
          </Fold>
        </div>
      </section>

      {/* 6. The ask */}
      <section aria-labelledby="the-list" className="mt-20 bg-lane-bus text-paint">
        <div className="shell py-20">
          <TheList />
          <p className="mt-10 flex flex-wrap gap-3">
            <Link href="/who-decides" className={buttonVariants({ className: "border-lane-moto! bg-lane-moto! text-[#14191f]! hover:underline" })}>
              Who could bring it back?
            </Link>
            <Link href="/why-trains" className={buttonVariants({ className: "border-[#fff]! bg-transparent! text-[#fff]! hover:underline" })}>
              “But it’ll lose money”
            </Link>
          </p>
        </div>
      </section>

      <section aria-labelledby="more" className="shell pt-20">
        <h2 id="more" className="text-h2">
          More, if you want it
        </h2>
        <div id="bus-lanes">
          <Fold label="What happened to KL’s bus lanes, 1980s to now" topic="bus lanes">
            <ol className="mt-8">
              {busLanes.map((b) => (
                <li key={b.when} className="edge grid gap-x-10 gap-y-1 border-x-0 border-b-0 border-border py-5 lg:grid-cols-[12rem_1fr]">
                  <h3 className="text-h3">{b.when}</h3>
                  <div className="max-w-2xl">
                    <p>{b.body}</p>
                    <Src s={b.s} />
                  </div>
                </li>
              ))}
            </ol>
          </Fold>
        </div>
        <div id="bike">
          <Fold label="The highway’s first bike lane, and what’s being fixed" topic="bicycles">
            <div className="mt-6 grid gap-x-14 gap-y-4 lg:grid-cols-2">
              <div>
                <p>
                  That narrow strip beside the highway was built in the 1970s for motorbikes and bicycles. Today it’s nearly all motorbikes, and cyclists have been asking for their space back.
                </p>
                <Src s={{ name: "The Star, October 2025", href: "https://www.thestar.com.my/metro/metro-news/2025/10/24/cranking-up-call-to-reclaim-bike-lane" }} />
              </div>
              <div>
                <p>
                  RM20 million is going into fixing it for motorbikes, with 800 solar lights. Good. But the works ministry also said in December 2025 that it won’t upgrade the highway itself, because buying land costs too much. My version starts with the road we already have.
                </p>
                <p className="flex flex-wrap gap-x-8">
                  <Src s={{ name: "The Star, on the RM20 million", href: star("2026/05/21/federal-highway-motorcycle-lane-upgrade-to-be-done-in-august") }} />
                  <Src s={{ name: "The Star, on no upgrade", href: star("2025/12/15/no-plan-to-upgrade-federal-highway-too-costly-says-nanta") }} />
                </p>
              </div>
            </div>
          </Fold>
        </div>
        <Fold label="Reading list, 2013 to 2017" topic="sources">
          <p className="mt-6">These are the references from Wikipedia’s page, oldest first. Some of the original pages are gone, so those links go to saved copies.</p>
          <ul className="mt-2 grid gap-x-10 lg:grid-cols-2">
            {[wiki, ...reading].map((s) => (
              <li key={s.href}>
                <Src s={s} />
              </li>
            ))}
          </ul>
        </Fold>
        <p className="mt-10 text-small text-muted">Figures checked on 28 December 2026.</p>
      </section>
    </div>
  );
}
