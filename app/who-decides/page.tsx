import type { Metadata } from "next";
import Link from "next/link";
import Src from "@/components/Src";
import { buttonVariants } from "@/components/ui/button";

export const metadata: Metadata = {
  title: "Who’s actually in charge?",
  description: "Trains, buses, roads and pavements all answer to someone different. My idea for one strong, independent transport commission, and what really happened to LRT3.",
};

const now = [
  ["The trains and Rapid buses", "Prasarana, MRT Corp and KTMB, all owned by the finance ministry’s company"],
  ["Licences and rules", "APAD, an agency inside the transport ministry"],
  ["Federal roads and tolls", "The works ministry"],
  ["Pavements, crossings and city bus lanes", "Your city or town council"],
  ["Whether you can get from your door to the train", "Nobody"],
];

const lrt = [
  { when: "2015", body: "The government approves LRT3 for RM9 billion." },
  { when: "By 2018", body: "The estimate, with land, fees and loans, has grown to RM31.65 billion." },
  { when: "July 2018", body: "A new government keeps it, but the Cabinet cuts it to RM16.63 billion. Fewer trains, and five stations are put off." },
  { when: "2023", body: "Those five stations are put back." },
  { when: "June 2026", body: "The line opens as the Shah Alam Line. The total, with the five stations, is RM21.93 billion." },
  { when: "About 2031", body: "The five stations should finally be ready, built beside a line that’s already running." },
];

const rules = [
  { title: "One boss above every operator", body: "Prasarana, MRT Corp, KTMB, ETS, the RTS Link and the buses stay as companies. They all answer to one commission, and share staff, tickets and plans." },
  { title: "People who know the job", body: "Seats are advertised. A panel shortlists, a committee with MPs from both sides picks, and each term is fixed. No parking spot for politicians." },
  { title: "The minister gets a voice, not a veto", body: "They sit at the table and argue like everyone else. The commission reports to Parliament, in public, every year." },
  { title: "Cancelling needs a vote", body: "Everyday decisions don’t go to Parliament. That would slow everything down. But if you want to cancel or shrink a big project that’s already signed, stand up and explain it there first." },
  { title: "One person in charge of the walk", body: "A station isn’t finished until you can walk or roll to it. The commission gets a say over the pavements and crossings around every stop." },
  { title: "Cameras with limits", body: "Cameras on buses catch cars in the bus lane, and the fine is sent out by itself. Pictures of everyone else are deleted the same day. The commission holds the data, not the finance ministry." },
];

export default function WhoDecidesPage() {
  return (
    <div className="pb-24">
      <section aria-labelledby="top" className="bg-asphalt text-paint">
        <div className="shell pt-12 pb-20">
          <h1 id="top" className="max-w-4xl text-hero leading-[0.92] font-black tracking-[-0.035em]">
            Who’s actually in charge?
          </h1>
          <p className="mt-6 max-w-2xl text-lead">
            I recorded myself ranting about this for 17 minutes. Then I fact-checked the rant. This is what survived.
          </p>
          <h2 className="mt-16 text-h2">Try to find the boss</h2>
          <dl className="mt-6 max-w-5xl">
            {now.map(([a, b], i) => (
              <div key={a} className={`grid gap-x-10 gap-y-1 border-t border-white/25 py-4 sm:grid-cols-2 ${i === now.length - 1 ? "font-display text-h3 font-extrabold text-lane-moto" : ""}`}>
                <dt>{a}</dt>
                <dd className={i === now.length - 1 ? "" : "font-bold"}>{b}</dd>
              </div>
            ))}
          </dl>
          <p className="flex flex-wrap gap-x-8">
            <Src s={{ name: "The Star, on who owns them", href: "https://www.thestar.com.my/news/nation/2025/08/26/four-mof-inc-companies-posted-losses-in-2023-supporting-public-services" }} />
            <Src s={{ name: "FMT opinion, on who runs what", href: "https://www.freemalaysiatoday.com/category/opinion/2025/10/15/malaysia-needs-a-mobility-commission-not-just-another-transport-agency" }} />
          </p>
        </div>
      </section>

      <section aria-labelledby="lrt" className="shell pt-20">
        <h2 id="lrt" className="max-w-4xl text-h1">
          I thought they killed LRT3. They didn’t.
        </h2>
        <p className="mt-5 max-w-2xl text-lead">In my recording I said the finance side cut the project. The real story is messier, and I think it’s a better reason to change things.</p>
        <ol className="mt-8">
          {lrt.map((b) => (
            <li key={b.when} className="edge grid gap-x-10 gap-y-1 border-x-0 border-b-0 border-border py-4 lg:grid-cols-[12rem_1fr]">
              <h3 className="text-h3">{b.when}</h3>
              <p className="max-w-2xl">{b.body}</p>
            </li>
          ))}
        </ol>
        <p className="flex flex-wrap gap-x-8">
          <Src s={{ name: "Malay Mail, July 2026", href: "https://www.malaymail.com/news/malaysia/2026/07/02/lim-guan-eng-tony-pua-defend-pakatans-lrt3-overhaul-say-project-saved-taxpayers-rm972b/226082" }} />
          <Src s={{ name: "NST, on the final cost", href: "https://www.nst.com.my/amp/news/nation/2026/07/1478757/lim-pua-respond-sultan-lrt3-costs-rm972bil-less" }} />
          <Src s={{ name: "The Star, on the five stations", href: "https://www.thestar.com.my/news/nation/2026/06/28/five-lrt3-stations-back-on-track" }} />
        </p>
        <p className="mt-6 max-w-2xl">
          The people who cut it say they saved billions. Others say they took away stations people needed. Both can be true. What bothers me is that the plan changed when the government changed, then changed back. A train line takes ten years. It shouldn’t have to start arguing for itself again every election.
        </p>
      </section>

      <section aria-labelledby="spad" className="mt-20 bg-lane-moto text-[#14191f]">
        <div className="shell grid gap-x-14 gap-y-8 py-20 lg:grid-cols-2">
          <h2 id="spad" className="text-h1">
            We had a commission. Don’t just bring it back.
          </h2>
          <div>
            <p className="text-lead">SPAD planned and policed land transport from 2010 to 2018. Then it was closed, and APAD, a smaller agency inside the ministry, took over.</p>
            <p className="mt-4">
              Some transport planners want it back. Some taxi drivers really don’t, and say it treated them badly. And it was never truly independent: it sat under the Prime Minister’s Department, and its last acting chairman said he only took the job because the prime minister asked him to.
            </p>
            <p className="mt-4">So I want a new one, with the parts that were missing.</p>
            <p className="flex flex-wrap gap-x-8">
              <Src s={{ name: "FMT, on both sides", href: "https://www.freemalaysiatoday.com/category/nation/2022/05/03/dont-bring-spad-back-activist-tells-govt" }} />
              <Src s={{ name: "Malay Mail, June 2017", href: "https://www.malaymail.com/news/malaysia/2017/06/21/isa-samad-pm-wants-me-in-spad/1404299" }} />
            </p>
          </div>
        </div>
      </section>

      <section aria-labelledby="mine" className="shell pt-20">
        <h2 id="mine" className="max-w-4xl text-h1">
          “You are building for the people, not for profit.”
        </h2>
        <p className="mt-5 max-w-2xl text-lead">That goes on the wall. Then these are the rules.</p>
        <div className="mt-10 grid gap-x-12 gap-y-10 md:grid-cols-2 lg:grid-cols-3">
          {rules.map((r) => (
            <div key={r.title} className="border-t-4 border-lane-bus pt-4">
              <h3 className="text-h3">{r.title}</h3>
              <p className="mt-2">{r.body}</p>
            </div>
          ))}
        </div>
      </section>

      <section aria-labelledby="try" className="shell pt-20">
        <h2 id="try" className="max-w-4xl text-h1">
          Try it on one road first
        </h2>
        <p className="mt-5 max-w-2xl text-lead">
          Start with KL to Klang along the Federal Highway. The government already owns the road, there was already a bus plan for it, and it’s one of the most jammed we have. Run it for a year, publish what worked and what didn’t, fix it, then do the next one.
        </p>
        <p className="mt-4 max-w-2xl">What I don’t know yet: what the trial would cost, and who’d pay for the first year. I’m not going to make up a number.</p>
        <p className="mt-8 flex flex-wrap gap-3">
          <Link href="/why-trains#federal-highway" className={buttonVariants({ variant: "primary" })}>
            See that road in 3D
          </Link>
          <Link href="/ideas" className={buttonVariants()}>
            All my ideas
          </Link>
        </p>
        <p className="mt-10 text-small text-muted">Facts checked on 28 December 2026. The rules are my own ideas, not anyone’s official plan.</p>
      </section>
    </div>
  );
}
