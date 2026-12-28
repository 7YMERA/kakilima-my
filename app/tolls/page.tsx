import type { Metadata } from "next";
import Link from "next/link";
import Src from "@/components/Src";
import TollFilm from "@/components/TollFilm";
import { buttonVariants } from "@/components/ui/button";

export const metadata: Metadata = {
  title: "Why do we still stop to pay?",
  description: "Toll booths make a road wider just so cars can queue. Cameras can do the job. Here’s what is holding Malaysia up, with the news behind it.",
};

const star = (path: string) => `https://www.thestar.com.my/news/nation/${path}`;

const others = [
  {
    title: "Massachusetts did it in 2016",
    body: "The whole turnpike switched in one weekend in October. Drivers pay under gantries now, and taking the booths out made room to straighten the road and open up land in Allston.",
    s: { name: "The Harvard Crimson", href: "https://thecrimson.com/article/2016/11/7/e-tolling-begins-Mass-turnpike" },
  },
  {
    title: "Taiwan did the whole country",
    body: "Since the end of 2013, 319 gantries charge you for the distance you drive. It overcharged people in the first weeks, so experts were brought in to check it. Most trips got 5 to 30 minutes shorter.",
    s: { name: "Taiwan Business Topics", href: "https://topics.amcham.com.tw/2015/04/taiwans-etag-etc-system-gains-international-fame/" },
  },
  {
    title: "It’s safer too",
    body: "Toll plazas are where cars brake, swerve and merge. When Florida took normal ones out and went fully electronic, crashes there fell by about 76%.",
    s: { name: "Abuzwidah and Abdel-Aty, 2015", href: "https://stars.library.ucf.edu/scopus2015/377" },
  },
];

const wait = [
  { when: "Mid-2000s", body: "The works minister of the day first talks about tolls without barriers.", s: { name: "The Edge", href: "https://theedgemalaysia.com/node/764564" } },
  { when: "2024", body: "The plan is one system for all 33 highways, for RM3.46 billion. 13 of the highway companies say no, and the talks with the rest go on.", s: { name: "The Edge, November 2024", href: "https://theedgemalaysia.com/node/735233" } },
  { when: "2025", body: "The ministry says 2027 at the earliest. It blames pushback from the industry and contracts that overlap, and it can’t start formal talks until the Cabinet decides.", s: { name: "The Edge, July 2025", href: "https://theedgemalaysia.com/node/764564" } },
  { when: "August 2026", body: "PLUS cameras now read number plates along the North-South Expressway. So the camera part works here already. The barrier is still there.", s: { name: "Malay Mail", href: "https://www.malaymail.com/news/malaysia/2026/08/21/any-lane-any-time-plus-activates-justgo-anpr-toll-payments-across-north-south-expressway-minus-penang-bridge/232141" } },
  { when: "September 2026", body: "The works minister says it won’t be rushed. The highway companies have to agree among themselves first.", s: { name: "The Star", href: star("2026/09/30/more-time-needed-to-implement-mlff-system-says-works-minister") } },
];

const reasons = [
  {
    q: "“People won’t pay.”",
    a: "This one is real. With barriers, only about 0.01% of trips cheat. Pennsylvania went without them and couldn’t collect about US$229 million in one year.",
    fix: "No renewing your road tax until your tolls are paid. Fix fake and unreadable plates first.",
    s: { name: "WGAL, on Pennsylvania’s audit", href: "https://www.wgal.com/article/audit-raises-questions-unpaid-tolls-pennsylvania-turnpike-rates-rise/73440428" },
  },
  {
    q: "“Who pays the RM3.46 billion?”",
    a: "The companies didn’t want to be handed the bill, or have an outsider collect their money. Someone in the industry said they could do it for at least 30% less themselves.",
    fix: "Let each company build its own. The government sets one standard, one account for drivers and one deadline.",
    s: { name: "FMT, January 2025", href: "https://www.freemalaysiatoday.com/category/nation/2025/01/27/highway-companies-want-to-build-free-flow-lanes-at-own-cost" },
  },
  {
    q: "“The law isn’t ready.”",
    a: "True. The rules were written for booths. They have to say who is responsible when a car drives through and doesn’t pay.",
    fix: "This has been on the table for about 20 years. Put a date on it.",
    s: { name: "The Edge, November 2024", href: "https://theedgemalaysia.com/node/735233" },
  },
  {
    q: "“What about the people in the booths?”",
    a: "They shouldn’t just get a letter.",
    fix: "Tell them years ahead, train them, and give them first pick of the new jobs: checking plates, helping drivers, road patrol, looking after the land.",
  },
  {
    q: "“So the cameras are watching me?”",
    a: "They’d know where your car was, so that needs a limit.",
    fix: "Delete the photo once you’ve paid. Keep the ones that didn’t. Nobody else gets to look without a court order.",
  },
];

export default function TollsPage() {
  return (
    <div className="pb-24">
      <section aria-labelledby="top" className="carpark-section">
        <div className="shell pt-12 pb-8">
          <h1 id="top" className="max-w-4xl text-hero leading-[0.92] font-black tracking-[-0.035em]">
            Why do we still stop to pay?
          </h1>
          <p className="mt-6 max-w-2xl text-lead">
            I hate sitting in a jam. I hate it more when the fix already exists. A camera can read your plate while you drive, so why are we still building big fields of tarmac just to queue on?
          </p>
        </div>
        <h2 className="sr-only">From toll booths to cameras, step by step</h2>
        <TollFilm />
      </section>
      <div className="bg-asphalt text-paint">
        <p className="shell py-6 text-small">My idea in 3D, not a real toll plaza. It gets rid of the queue to pay. It won’t fix a jam further down the road.</p>
      </div>

      <section aria-labelledby="done" className="shell pt-20">
        <div className="grid gap-x-14 gap-y-6 lg:grid-cols-2">
          <h2 id="done" className="text-h1">
            We’ve already taken toll plazas down
          </h2>
          <div>
            <p className="text-lead">
              The Federal Highway had two, at Batu Tiga and Sungai Rasau. The tolls ended on 1 January 2018. Work to remove the plazas started on 20 February and was done by 31 March.
            </p>
            <p className="mt-4">
              That’s less than six weeks. Those tolls were scrapped, not swapped for cameras, but it shows the building part is quick. The deciding is what takes 20 years.
            </p>
            <Src s={{ name: "Malay Mail, April 2018", href: "https://www.malaymail.com/news/malaysia/2018/04/02/plus-batu-tiga-sungai-rasau-toll-booths-removed/1612887" }} />
          </div>
        </div>
      </section>

      <section aria-labelledby="others" className="mt-20 bg-lane-bus text-paint">
        <div className="shell py-20">
          <h2 id="others" className="text-h1">
            Other places just did it
          </h2>
          <div className="mt-8 grid gap-x-12 gap-y-10 lg:grid-cols-3">
            {others.map((o) => (
              <div key={o.title}>
                <h3 className="text-h3">{o.title}</h3>
                <p className="mt-2">{o.body}</p>
                <Src s={o.s} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <section aria-labelledby="wait" className="shell pt-20">
        <h2 id="wait" className="max-w-4xl text-h1">
          We’ve been talking about it for 20 years
        </h2>
        <p className="mt-5 max-w-2xl text-lead">The official name is MLFF, for multi-lane free flow. Here’s how it’s going.</p>
        <ol className="mt-8">
          {wait.map((b) => (
            <li key={b.when} className="edge grid gap-x-10 gap-y-1 border-x-0 border-b-0 border-border py-5 lg:grid-cols-[14rem_1fr]">
              <h3 className="text-h3">{b.when}</h3>
              <div className="max-w-2xl">
                <p>{b.body}</p>
                <Src s={b.s} />
              </div>
            </li>
          ))}
        </ol>
      </section>

      <section aria-labelledby="why" className="mt-20 bg-lane-moto text-[#14191f]">
        <div className="shell py-20">
          <h2 id="why" className="max-w-4xl text-h1">
            So what’s stopping us?
          </h2>
          <p className="mt-5 max-w-2xl text-lead">Not the cameras. It’s money, contracts and trust. Those are real problems, and all of them have an answer.</p>
          <dl className="mt-8">
            {reasons.map((r) => (
              <div key={r.q} className="grid gap-x-10 gap-y-2 border-t-2 border-[#14191f]/25 py-6 lg:grid-cols-[18rem_1fr_1fr]">
                <dt className="font-display text-h3 leading-snug font-extrabold">{r.q}</dt>
                <dd>
                  {r.a}
                  {r.s && (
                    <>
                      <br />
                      <Src s={r.s} />
                    </>
                  )}
                </dd>
                <dd>
                  <strong>What I’d do:</strong> {r.fix}
                </dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      <section aria-labelledby="land" className="shell pt-20">
        <h2 id="land" className="max-w-4xl text-h1">
          Give the land to something better than a queue
        </h2>
        <p className="mt-5 max-w-2xl text-lead">
          A plaza can be more than twice as wide as the road it’s on. Take the booths out and that space can be trees, a bus stop, a bike lane or a rest area. Just please, not two more lanes.
        </p>
        <p className="mt-8 flex flex-wrap gap-3">
          <Link href="/bring-back-brt#federal-highway" className={buttonVariants({ variant: "primary" })}>
            What I’d do with the Federal Highway
          </Link>
          <Link href="/who-decides" className={buttonVariants()}>
            Why this takes so long
          </Link>
        </p>
        <p className="mt-10 text-small text-muted">News checked on 28 December 2026.</p>
      </section>
    </div>
  );
}
