import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import BusRoute from "@/components/BusRoute";
import FederalFilm from "@/components/FederalFilm";
import OneMoreLane from "@/components/OneMoreLane";
import Src from "@/components/Src";
import { buttonVariants } from "@/components/ui/button";

export const metadata: Metadata = {
  title: "“Trains lose money.” So do roads.",
  description: "Why one more lane fills up again, what our roads cost to look after, and why neither roads nor trains were built to make a profit.",
};

const star = (path: string) => `https://www.thestar.com.my/news/nation/${path}`;

const receipts = [
  {
    title: "Looking after our roads",
    where: "Whole country, 2027 budget",
    lines: [
      ["Federal roads", "RM2.5 billion"],
      ["State roads", "RM5.7 billion"],
      ["Tickets sold by the road outside your house", "RM0"],
    ],
    total: ["We pay", "RM8.2 billion"],
    s: { name: "The Star, Budget 2027", href: star("2026/10/09/budget-2027-rm25bil-allocated-for-federal-road-upkeep") },
  },
  {
    title: "Running KL’s trains",
    where: "Rapid Rail, 2025",
    lines: [
      ["Running costs", "RM1.32 billion"],
      ["Fares", "− RM695 million"],
      ["Other income", "− RM27 million"],
    ],
    total: ["We pay", "RM603 million"],
    s: { name: "The Edge, on Rapid Rail’s 2025 results", href: "https://theedgemalaysia.com/node/794702" },
  },
];

const repairs = [
  ["Tracks", "Tarmac and potholes"],
  ["Signals", "Traffic lights"],
  ["Station lights and lifts", "Street lights"],
  ["Power lines", "Cables, wiring and pumps"],
  ["Viaducts and tunnels", "Flyovers and tunnels"],
  ["The trains", "Your car, and you pay for that one yourself"],
];

const roadFacts = [
  {
    n: "RM5 to 6 billion",
    body: "is what federal roads need every year, says the works ministry. That’s about double what they get now, so the potholes aren’t your imagination.",
    s: { name: "The Star, October 2026", href: star("2026/10/28/works-ministry-needs-up-to-rm6bil-for-federal-road-maintenance-says-ahmad-maslan") },
  },
  {
    n: "RM100 million",
    body: "was set aside in 2025 just to look after street lights and traffic lights on federal roads.",
    s: { name: "The Star, February 2025", href: star("2025/02/26/over-rm25mil-allocated-for-streetlight-maintenance-on-federal-roads-dewan-told") },
  },
  {
    n: "RM592 million",
    body: "is the government’s 2026 bill for keeping tolls on 10 highways from going up. That’s nearly the same as the 2025 gap on KL’s trains.",
    s: { name: "The Star, December 2025", href: star("2025/12/18/government-to-maintain-toll-freeze-on-10-highways-in-2026") },
  },
];

const lanes = [
  {
    title: "Houston made one 23 lanes wide",
    body: "They spent US$2.8 billion on the Katy Freeway. It was quicker at first. Then one evening trip went from 47 minutes in 2011 to 70 minutes in 2014.",
    s: { name: "Streetsblog USA", href: "https://usa.streetsblog.org/2015/05/28/the-23-lane-katy-freeway-a-monument-to-texas-transportation-futility" },
  },
  {
    title: "It happens in city after city",
    body: "Two economists checked US cities. Where there were more kilometres of highway, people drove more, by about the same amount.",
    s: { name: "Duranton and Turner, NBER", href: "https://www.nber.org/papers/w15376" },
  },
  {
    title: "Experts say it about us too",
    body: "A UKM road researcher has warned that the Klang Valley could end up in permanent gridlock, and that new roads bring new traffic.",
    s: { name: "Sinar Daily", href: "https://www.sinardaily.my/article/733057/focus/national/klang-valley-faces-risk-of-permanent-traffic-gridlock-warns-academic" },
  },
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

const buts = [
  {
    q: "“But highways do make money.”",
    a: "Some do. In 2024, 20 of our 33 toll highway companies made a profit and 12 lost money. But most roads have no toll at all, and nobody asks the road outside a school to break even.",
    s: { name: "The Star", href: star("2025/11/26/twelve-of-33-highway-concessionaires-recorded-losses-in-2024") },
  },
  {
    q: "“But I pay road tax.”",
    a: "You do, about RM3.3 billion a year between all of us. That’s less than half of the RM8.2 billion. Taxes on buying cars bring in more, and with those added, drivers do cover the upkeep. Fair enough. But that’s tax paying for something we all need, which is how trains should work too.",
    s: { name: "The Star, on 2022 to 2024", href: star("2025/11/13/rm983bil-in-road-tax-collected-between-2022-and-2024-says-ministry") },
  },
  {
    q: "“So trains will fix the jam?”",
    a: "No, and I won’t promise that. The same US study found public transport doesn’t empty the roads either, because new drivers fill the space. A train gives you a way to skip the jam. The road stays busy, but you’re not on it.",
    s: { name: "Duranton and Turner, NBER", href: "https://www.nber.org/papers/w15376" },
  },
  {
    q: "“So you hate roads?”",
    a: "No. Buses, ambulances, lorries and your grandmother’s Grab all need them. Fix the ones we have first. I just don’t want us to keep adding lanes and call that the plan.",
  },
];

/** 800 little cars, 40 across. */
const Queue = () => (
  <svg viewBox="0 0 800 400" className="w-full" role="img" aria-label="800 small cars in rows">
    <defs>
      <pattern id="car" width="20" height="20" patternUnits="userSpaceOnUse">
        <rect x="2" y="6" width="16" height="8" rx="2.5" fill="#ffc02e" />
        <rect x="6.5" y="7" width="6.5" height="6" rx="1" fill="#14191f" />
      </pattern>
    </defs>
    <rect width="800" height="400" fill="url(#car)" />
  </svg>
);
const Train = () => (
  <svg viewBox="0 0 800 74" className="w-full" role="img" aria-label="One train with four cars">
    {[0, 1, 2, 3].map((i) => (
      <g key={i} transform={`translate(${i * 200 + 2} 0)`}>
        <rect y="6" width="194" height="54" rx={i === 0 || i === 3 ? 12 : 5} fill="#f4f5f5" />
        <rect y="42" width="194" height="9" fill="#ffc02e" />
        {[12, 60, 108, 156].map((x) => (
          <rect key={x} x={x} y="16" width="28" height="19" rx="3" fill="#14191f" />
        ))}
        {[34, 150].map((x) => (
          <circle key={x} cx={x} cy="64" r="8" fill="#8fc3dc" />
        ))}
      </g>
    ))}
  </svg>
);

const brt = [
  ["34 km", "from Pasar Seni to Klang"],
  ["25", "stations, linked to the LRT, MRT and KTM"],
  ["40 min", "from KL to Klang, down from 70"],
  ["400,000", "trips a day, by the planners’ own forecast"],
];

export default function WhyTrainsPage() {
  return (
    <div className="pb-24">
      <section aria-labelledby="top" className="carpark-section">
        <div className="shell pt-12 pb-8">
          <h1 id="top" className="max-w-4xl text-hero leading-[0.92] font-black tracking-[-0.035em]">
            “Trains lose money.” <br />
            So do roads.
          </h1>
          <p className="mt-6 max-w-2xl text-lead">
            Every time someone asks for a train, someone else says it’s expensive, hard to maintain and never makes a profit. True. Now ask the same questions about the road. First, watch what one more lane does.
          </p>
        </div>
        <h2 className="sr-only">One more lane, step by step</h2>
        <OneMoreLane />
      </section>
      <div className="bg-[#10263f] text-paint">
        <p className="shell py-6 text-small">The cars here react to each other like real traffic, but I chose how many new ones turn up. It shows how this works. It isn’t a forecast for any real road.</p>
      </div>

      <section aria-labelledby="real" className="shell pt-20">
        <h2 id="real" className="text-h1">
          This isn’t just my animation
        </h2>
        <div className="mt-8 grid gap-x-12 gap-y-10 lg:grid-cols-3">
          {lanes.map((l) => (
            <div key={l.title}>
              <h3 className="text-h3">{l.title}</h3>
              <p className="mt-2">{l.body}</p>
              <Src s={l.s} />
            </div>
          ))}
        </div>
      </section>

      <section aria-labelledby="npe" className="shell pt-20">
        <div className="rounded-md bg-lane-moto p-6 text-[#14191f] sm:p-10">
          <h2 id="npe" className="max-w-3xl text-h1">
            And we’re building the next one right now
          </h2>
          <div className="mt-6 grid gap-x-14 gap-y-6 lg:grid-cols-2">
            <div>
              <p className="text-lead">
                Since 18 December 2026, part of the New Pantai Expressway at Pantai Dalam has been on a diversion. It stays that way until <strong>31 March 2029</strong>. They’re adding NPE 2, a RM1.7 billion elevated highway to Jalan Istana.
              </p>
              <p className="mt-4">You can still get through on temporary routes. It’s an area that already has KTM and LRT stations.</p>
              <Src s={{ name: "Malay Mail, on the diversion", href: "https://www.malaymail.com/news/malaysia/2026/12/17/npe-motorists-face-27-month-traffic-diversion-at-pantai-dalam-pantai-sentral-from-tomorrow/247542" }} />
            </div>
            <div>
              <p>
                <strong>What the builder says:</strong> it takes about 40% of the traffic off Jalan Bangsar and saves up to 25 minutes at rush hour. The company is borrowing for it and drivers pay it back in tolls, so it isn’t your tax money.
              </p>
              <p className="mt-4">
                <strong>What makes me nervous:</strong> the same company expects 40,000 vehicles a day in the first year, then 2 to 3% more every year. So even their plan has it getting busier. I hope it works. I’d just like the next RM1.7 billion to move people, not only cars.
              </p>
              <p className="flex flex-wrap gap-x-8">
                <Src s={{ name: "The Star, on the 40%", href: "https://www.thestar.com.my/business/business-news/2026/06/25/npe-2-targeted-for-october-2029-completion" }} />
                <Src s={{ name: "The Edge, on the traffic forecast", href: "https://theedgemalaysia.com/node/808079" }} />
              </p>
            </div>
          </div>
        </div>
      </section>

      <section aria-labelledby="price" className="mt-20 bg-asphalt text-paint">
        <div className="shell py-20">
          <h2 id="price" className="max-w-4xl text-h1">
            Have you ever checked the price of a road?
          </h2>
          <div className="mt-10 grid gap-8 lg:grid-cols-2">
            {receipts.map((r) => (
              <article key={r.title} className="receipt">
                <h3 className="text-h2">{r.title}</h3>
                <p>{r.where}</p>
                <dl>
                  {[...r.lines, r.total].map(([k, v]) => (
                    <div key={k}>
                      <dt>{k}</dt>
                      <dd>{v}</dd>
                    </div>
                  ))}
                </dl>
                <Src s={r.s} />
              </article>
            ))}
          </div>
          <p className="mt-8 max-w-3xl text-lead">
            These two aren’t a race. One is every public road in the budget, the other is one city’s trains, and neither counts what it cost to build. The point is that we pay for both, and only one of them gets called a loss.
          </p>
        </div>
      </section>

      <section aria-labelledby="more" className="bg-lane-moto text-[#14191f]">
        <div className="shell py-16">
          <h2 id="more" className="sr-only">
            More of what roads cost
          </h2>
          <dl className="grid gap-x-12 gap-y-10 lg:grid-cols-3">
            {roadFacts.map((f) => (
              <div key={f.n}>
                <dt className="font-display text-h1 leading-none font-black tabular-nums">{f.n}</dt>
                <dd className="mt-3">
                  {f.body}
                  <br />
                  <Src s={f.s} />
                </dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      <section aria-labelledby="fix" className="shell pt-20">
        <h2 id="fix" className="text-h1">
          “Trains are hard to maintain”
        </h2>
        <p className="mt-5 max-w-2xl text-lead">They are. Here’s what someone has to keep fixing, side by side.</p>
        <table className="mt-8 w-full max-w-4xl text-left">
          <thead>
            <tr className="font-display text-h3 font-extrabold">
              <th scope="col" className="w-1/2 py-3 pr-4">Trains</th>
              <th scope="col" className="py-3">Roads</th>
            </tr>
          </thead>
          <tbody>
            {repairs.map(([a, b]) => (
              <tr key={a} className="edge border-x-0 border-b-0 border-border align-top">
                <td className="py-3.5 pr-4">{a}</td>
                <td className="py-3.5">{b}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section aria-labelledby="full" className="mt-20 bg-lane-bus text-paint">
        <div className="shell py-20">
          <h2 id="full" className="max-w-4xl text-h1">
            One full MRT train is about 800 cars
          </h2>
          <div className="mt-10 grid gap-10 lg:grid-cols-2 lg:items-center">
            <div>
              <Train />
              <p className="mt-4 text-lead">1,200 people, one train.</p>
            </div>
            <div>
              <Queue />
              <p className="mt-4 text-lead">The same 1,200 people in cars. Bumper to bumper, that’s a queue of over 5 km.</p>
            </div>
          </div>
          <p className="mt-8 max-w-3xl">
            My sum, with one and a half people in each car and 7 metres per car. That’s generous: a 2019 survey found 87% of Klang Valley vehicles had only the driver inside. The train figure is when it’s full.
          </p>
          <p className="flex flex-wrap gap-x-8">
            <Src s={{ name: "MRT Corp, on its trains", href: "https://www.mymrt.com.my/projects/kajang-line/trains/" }} />
            <Src s={{ name: "The Star, on the survey", href: star("2019/11/04/carpooling-malaysia-is-worst-in-the-world-survey-finds") }} />
          </p>
        </div>
      </section>

      <section aria-labelledby="bus-lanes" className="shell pt-20">
        <h2 id="bus-lanes" className="max-w-4xl text-h1">
          We already had a cheap fix. We just didn’t guard it.
        </h2>
        <p className="mt-5 max-w-2xl text-lead">A bus lane is paint on a road we’ve already built. KL has been trying them since the 1980s, and the same thing keeps going wrong: cars drive in them.</p>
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
        <p className="mt-4 max-w-2xl text-lead">So put cameras on the buses, and let them send the fine. That’s cheaper than one more lane, and we can do it while the trains are being built.</p>
      </section>

      <section aria-labelledby="federal-highway" className="carpark-section mt-20">
        <div className="shell pt-20 pb-8">
          <h2 id="federal-highway" className="max-w-4xl text-h1">
            The Federal Highway is ours again. Let’s use it.
          </h2>
          <p className="mt-5 max-w-2xl text-lead">
            The tolls ended on 1 January 2018 and the government got the whole road back. No highway company to argue with. So here’s what I’d fit on it, without knocking down a single building.
          </p>
          <Src s={{ name: "Malay Mail, on who runs it now", href: "https://www.malaymail.com/news/malaysia/2018/02/05/whos-in-charge-of-the-federal-highway-now/1569847" }} />
        </div>
        <FederalFilm />
      </section>
      <div className="bg-asphalt text-paint">
        <p className="shell py-6 text-small">My idea in 3D, not an official plan. Some stretches are tighter than this, so it would need a proper survey first.</p>
      </div>

      <section aria-labelledby="brt" className="bg-lane-moto text-[#14191f]">
        <div className="shell py-20">
          <h2 id="brt" className="max-w-4xl text-h1">
            What we could have had
          </h2>
          <p className="mt-5 max-w-2xl text-lead">That bus lane isn’t something I made up. It was a real plan, KL to Klang, and it was supposed to be running by 2018.</p>
          <dl className="mt-10 grid grid-cols-2 gap-x-10 gap-y-8 lg:grid-cols-4">
            {brt.map(([n, what]) => (
              <div key={what} className="flex flex-col-reverse justify-end border-t-4 border-[#14191f] pt-3">
                <dt>{what}</dt>
                <dd className="font-display text-h2 font-black">{n}</dd>
              </div>
            ))}
          </dl>
          <div className="mt-6 flex flex-wrap gap-x-8">
            <Src s={{ name: "The Edge, January 2017", href: "https://theedgemalaysia.com/article/spad-invites-bids-kuala-lumpur-klang-brt" }} />
          </div>

          <BusRoute />

          <div className="mt-14 grid items-center gap-x-12 gap-y-6 lg:grid-cols-[1.35fr_1fr]">
            <a href="/3d/brt" className="block overflow-hidden rounded-xl">
              <Image src="/img/brt.webp" alt="A covered flyover leads down to a glass bus platform in the middle of a highway. A bus waits in a blue lane beside jammed cars." width={1280} height={720} sizes="(min-width: 1024px) 56vw, 100vw" className="h-auto w-full" />
            </a>
            <div>
              <h3 className="text-h2">How would you get to a stop in the middle of a highway?</h3>
              <p className="mt-4">Over it, across it or under it. I built all three in 3D, so you can walk in and see what each one costs you.</p>
              <a href="/3d/brt" className={buttonVariants({ variant: "primary", className: "mt-6" })}>
                Go inside the stop
              </a>
            </div>
          </div>

          <h3 className="mt-14 text-h2">Why was it cancelled?</h3>
          <div className="mt-5 grid gap-x-14 gap-y-6 lg:grid-cols-2">
            <div>
              <p>
                The transport commission called it the most important of 12 bus corridors, and asked companies to bid in January 2017. By the middle of the year, a council chaired by the prime minister had dropped it. The bidders got a short notice on a website.
              </p>
              <p className="mt-4">In November, Parliament asked why. The answer:</p>
              <blockquote className="mt-4 border-l-4 border-[#14191f] pl-5 text-lead font-bold">
                “The BRT would overlap with LRT3 and both projects can’t be constructed at the same time.”
              </blockquote>
              <p className="flex flex-wrap gap-x-8">
                <Src s={{ name: "Malay Mail, 28 November 2017", href: "https://www.malaymail.com/news/malaysia/2017/11/28/kl-klang-brt-scrubbed-due-to-overlap-with-lrt3-says-putrajaya/1520125" }} />
                <Src s={{ name: "The Edge, on how it was dropped", href: "https://theedgemalaysia.com/article/rm2b-klklang-busway-shelved" }} />
              </p>
            </div>
            <div>
              <p className="font-display text-h3 font-extrabold">Overlap is the whole point.</p>
              <p className="mt-3">
                Nobody cancels a highway because there’s already a road nearby. Two ways to get home means that when one breaks down, you still get home. The bus goes straight down the Federal Highway. The train goes through different neighbourhoods. They’d have met at four stops and fed each other.
              </p>
              <p className="mt-4">
                Building both at once would have been messy, I’ll give them that. But that’s a reason to do one after the other, not to throw one away. LRT3 is the Shah Alam Line now, and it opened in June 2026. So for eight and a half years, people here got neither.
              </p>
              <p className="mt-4">The train is running and the road is ours. There’s nothing left to clash with. Even the transport minister said back then that there was space in the middle of the highway. So bring the bus back, and this time give it its own lane all the way to Klang.</p>
              <Src s={{ name: "FMT, on the space in the middle", href: "https://www.freemalaysiatoday.com/category/nation/2017/04/15/kl-klang-brt-service-ready-in-two-years-says-liow/" }} />
            </div>
          </div>
        </div>
      </section>

      <section aria-labelledby="bike" className="shell pt-20">
        <h2 id="bike" className="max-w-4xl text-h1">
          Bicycles were meant to be there from the start
        </h2>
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
        <p className="mt-8 flex flex-wrap gap-3">
          <Link href="/tolls" className={buttonVariants({ variant: "primary" })}>
            Why do we still stop to pay tolls?
          </Link>
          <Link href="/who-decides" className={buttonVariants()}>
            Who decides all this?
          </Link>
        </p>
      </section>

      <section aria-labelledby="buts" className="shell pt-20">
        <h2 id="buts" className="text-h1">
          “But…”
        </h2>
        <dl className="mt-6">
          {buts.map((b) => (
            <div key={b.q} className="edge grid gap-x-10 gap-y-2 border-x-0 border-b-0 border-border py-6 lg:grid-cols-[22rem_1fr]">
              <dt className="font-display text-h3 leading-snug font-extrabold">{b.q}</dt>
              <dd className="max-w-2xl">
                {b.a}
                {b.s && (
                  <>
                    <br />
                    <Src s={b.s} />
                  </>
                )}
              </dd>
            </div>
          ))}
        </dl>
      </section>

      <section aria-labelledby="serve" className="shell pt-16">
        <h2 id="serve" className="max-w-4xl text-h1">
          Neither one was built to make a profit
        </h2>
        <p className="mt-5 max-w-2xl text-lead">
          They’re there so people can get to work, school and the clinic. So let’s stop asking whether a train makes money, and ask how many people it gets home on time.
        </p>
        <p className="mt-8 flex flex-wrap gap-3">
          <Link href="/ideas#rail" className={buttonVariants({ variant: "primary" })}>
            Where I’d put the trains
          </Link>
          <Link href="/worth-it" className={buttonVariants()}>
            What doing nothing costs
          </Link>
        </p>
        <p className="mt-10 text-small text-muted">Figures checked on 27 December 2026.</p>
      </section>
    </div>
  );
}
