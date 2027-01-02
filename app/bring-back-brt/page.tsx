import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import BusRoute from "@/components/BusRoute";
import FederalFilm from "@/components/FederalFilm";
import { Fold } from "@/components/Fold";
import Pilot from "@/components/Pilot";
import Src from "@/components/Src";
import { buttonVariants } from "@/components/ui/button";

export const metadata: Metadata = {
  title: "Bring back the BRT",
  description: "KL to Klang nearly got a bus with its own lane. Why I want it back, what it would cost next to a train line, and how you’d use it.",
};

const star = (path: string) => `https://www.thestar.com.my/news/nation/${path}`;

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
    body: "Not everyone lives near a station. A bus that isn’t stuck in the jam can bring them to one.",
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

const brt = [
  ["34 km", "from Pasar Seni to Klang"],
  ["25", "stations, linked to the LRT, MRT and KTM"],
  ["40 min", "from KL to Klang, down from 70"],
  ["400,000", "trips a day, by the planners’ own forecast"],
];

export default function BringBackBrtPage() {
  return (
    <div className="pb-24">
      <section aria-labelledby="top" className="bg-lane-bus text-paint">
        <div className="shell grid items-center gap-x-12 gap-y-10 py-14 lg:grid-cols-2 lg:py-20">
          <div>
            <h1 id="top" className="text-hero leading-[0.92] font-black tracking-[-0.035em]">
              Bring back the BRT
            </h1>
            <p className="mt-6 text-lead">
              It’s a bus with its own lane and proper stations. We nearly got one from KL to Klang, and I really want it back. Not everyone has an LRT nearby, and this is the quickest way I know to reach them.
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
          <figure>
            <Image src="/img/brt.webp" alt="A covered flyover leads down to a glass bus platform in the middle of a highway. A bus waits in a blue lane beside jammed cars." width={1280} height={720} priority sizes="(min-width: 1024px) 560px, 100vw" className="h-auto w-full rounded-md" />
            <figcaption className="mt-2 text-small">My concept, not an official plan.</figcaption>
          </figure>
        </div>
      </section>

      <Pilot />

      <section aria-labelledby="everyone" className="shell pt-20">
        <h2 id="everyone" className="max-w-4xl text-h1">
          Why it matters for everyone
        </h2>
        <div className="mt-8 grid gap-x-12 gap-y-8 lg:grid-cols-3">
          {reasons.map((r) => (
            <div key={r.title}>
              <h3 className="text-h3">{r.title}</h3>
              <p className="mt-2">{r.body}</p>
            </div>
          ))}
        </div>
        <p className="mt-10 max-w-3xl text-lead">
          About 60% of Klang Valley homes are 1 to 3 km from a rail station. That’s a long walk in our heat, so people drive. Give them a bus that comes often and skips the jam, and <strong>taking public transport starts to make sense for a lot more people</strong>.
        </p>
        <Src s={{ name: "Letter in The Star, on the 60%", href: "https://www.thestar.com.my/opinion/letters/2022/09/08/solving-the-last-mile-problem" }} />
      </section>

      <section aria-labelledby="work" className="shell pt-20">
        <h2 id="work" className="max-w-4xl text-h1">
          I take the bus to work. So do a lot of people.
        </h2>
        <div className="mt-6 grid gap-x-14 gap-y-4 lg:grid-cols-2">
          <p>
            Some of us ride it to the LRT or the MRT. Others get off right outside the office, because there are so many along this road. The bus already fills the gap. It just sits in the same jam as everyone else.
          </p>
          <p>
            KL, Shah Alam and Klang are packed. If you’re fed up with it, a bus with its own lane is a way out, and it <strong>gives people a real reason to leave the car at home</strong>. The places they’re going are already on the route.
          </p>
        </div>
        <div className="mt-10 grid items-center gap-x-10 gap-y-3 rounded-md bg-lane-moto p-6 text-[#14191f] sm:grid-cols-[auto_1fr] sm:p-8">
          <p className="font-display text-hero leading-none font-black">RM50</p>
          <div>
            <h3 className="text-h2">Everything’s expensive now. This isn’t.</h3>
            <p className="mt-2 max-w-2xl">
              A car eats petrol, tolls and repairs every month. With a My50 pass, Malaysians get 30 days of unlimited Rapid KL trains and buses, and the BRT we already have in Sunway. This one should work with the same pass.
            </p>
            <p className="flex flex-wrap items-center gap-x-8">
              <Src s={{ name: "Rapid KL, on My50", href: "https://myrapid.com.my/our-products/my50" }} />
              <Src s={{ name: "RinggitPlus, on the price", href: "https://ringgitplus.com/en/blog/personal-finance-news/klang-valley-commuters-have-some-relief-as-fuel-prices-keep-climbing.html" }} />
              <Link href="/worth-it#car" className="link inline-flex min-h-11 items-center">
                What does your car cost you?
              </Link>
            </p>
          </div>
        </div>
      </section>

      <section aria-labelledby="price" className="shell pt-20">
        <h2 id="price" className="max-w-4xl text-h1">
          Same trip west, about a seventh of the price
        </h2>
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
        <p className="shell py-6 text-small">My concept, not an official plan. Some stretches are tighter than this, so it would need a proper survey first.</p>
        <p className="shell pb-8">
          <a href="/3d/play" className={buttonVariants({ className: "border-lane-moto! bg-lane-moto! text-[#14191f]! hover:underline" })}>
            Fit a bus lane on a street yourself
          </a>
        </p>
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

          <div className="mt-14 max-w-3xl">
              <h3 className="text-h2">How would you get to a stop in the middle of a highway?</h3>
              <p className="mt-4">Over it, across it or under it. I built all three in 3D, so you can walk in and see what each one costs you.</p>
              <a href="/3d/brt" className={buttonVariants({ variant: "primary", className: "mt-6" })}>
                Go inside the stop
              </a>
          </div>

        </div>
      </section>

      <section aria-labelledby="cancelled" className="shell pt-20">
        <h2 id="cancelled" className="max-w-4xl text-h1">
          Why was it cancelled?
        </h2>
          <div className="mt-5 grid gap-x-14 gap-y-6 lg:grid-cols-2">
            <div>
              <p>
                The transport commission called it the most important of 12 bus corridors, and asked companies to bid in January 2017. By the middle of the year, a council chaired by the prime minister had dropped it. The bidders got a short notice on a website.
              </p>
              <p className="mt-4">On 28 November 2017, a federal minister told Parliament why. It “overlaps”. This is the Hansard, with my translation:</p>
              {hansard.map(([malay, english, page]) => (
                <blockquote key={malay} className="mt-4 border-l-4 border-lane-bus pl-5">
                  <p lang="ms" className="text-lead font-bold">
                    “{malay}”
                  </p>
                  <p className="mt-1">{english}</p>
                  <p className="mt-1 text-small text-muted">Hansard, page {page}</p>
                </blockquote>
              ))}
              <p className="mt-4">So it wasn’t useless. They said LRT3 would have the bigger impact, and that they couldn’t build both at that time.</p>
              <p className="flex flex-wrap gap-x-8">
                <Src s={{ name: "Hansard, 28 November 2017, pages 5 to 7 (PDF, in Malay, unrevised)", href: "https://cljlaw.com/files/hansard/DR/pdf/DR-28112017.pdf#page=7" }} />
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
      </section>

      <section aria-labelledby="bus-lanes" className="shell pt-20">
        <h2 id="bus-lanes" className="max-w-4xl text-h1">
          This time, we have to guard the lane
        </h2>
        <p className="mt-5 max-w-2xl text-lead">KL has been trying bus lanes since the 1980s, and the same thing keeps going wrong: cars drive in them. So put cameras on the buses, and let them send the fine.</p>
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
      </section>

      <section aria-labelledby="bike" className="shell pt-20">
        <h2 id="bike" className="max-w-4xl text-h1">
          And bicycles were meant to be there from the start
        </h2>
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
        <p className="mt-10 flex flex-wrap gap-3">
          <Link href="/who-decides" className={buttonVariants({ variant: "primary" })}>
            Who could bring it back?
          </Link>
          <Link href="/why-trains" className={buttonVariants()}>
            “But it’ll lose money”
          </Link>
        </p>
        <p className="mt-10 text-small text-muted">Figures checked on 28 December 2026.</p>
      </section>
    </div>
  );
}
