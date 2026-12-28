import { ArrowRight, ArrowUpRight } from "lucide-react";
import Image from "next/image";
import Link from "next/link";
import CarPark from "@/components/CarPark";
import Clip from "@/components/Clip";
import Departures from "@/components/Departures";
import DriveTeaser from "@/components/DriveTeaser";
import Ride from "@/components/Ride";
import { buttonVariants } from "@/components/ui/button";
import { ways } from "@/content/ways";
import { groups } from "@/data/advocates";

// Tickets sold since sales opened at noon on 5 December 2026.
const tickets = [
  { when: "After 3 hours", sold: 40000, source: "New Straits Times", href: "https://www.nst.com.my/news/nation/2026/12/1593015/nearly-40000-ecrl-tickets-sold-three-hours" },
  { when: "By midnight", sold: 72646, source: "Malay Mail", href: "https://www.malaymail.com/news/malaysia/2026/12/06/ecrl-sells-over-72000-tickets-in-first-12-hours-chief-secretary-to-the-govt-says/246202" },
  { when: "After a week", sold: 120000, source: "Malay Mail", href: "https://www.malaymail.com/news/malaysia/2026/12/12/ecrl-sells-120000-tickets-in-first-seven-days-more-bookings-expected-ahead-of-festive-seasons/246957" },
];

const tryIt = [
  { href: "/3d/play", title: "Build your street", body: "You have 36 metres. Add a bus lane, trees or crossings, and see how many more people get through.", action: "Build a street", video: "/video/builder.mp4", poster: "/img/play.webp", name: "street builder" },
  { href: "/3d/klang-valley", title: "Fly over the Klang Valley", body: "Shah Alam to the KL skyline. Switch from 2026 to 2036, then turn my fixes on and off.", action: "Open the map", video: "/video/klang-valley.mp4", poster: "/img/klang.webp", name: "Klang Valley" },
];

export default function Home() {
  return (
    <>
      <Ride />

      <div id="after-ride" />
      <DriveTeaser />

      <section aria-labelledby="play" className="bg-lane-moto text-[#14191f]">
        <div className="shell py-16 sm:py-24">
          <h2 id="play" className="text-h1">
            Now try it yourself
          </h2>
          <div className="mt-8 grid gap-x-8 gap-y-12 lg:grid-cols-2">
            {tryIt.map((p) => (
              <article key={p.href} className="flex flex-col items-start">
                <div className="w-full overflow-hidden rounded-md">
                  <Clip video={p.video} poster={p.poster} name={p.name} />
                </div>
                <h3 className="mt-5 text-h2">{p.title}</h3>
                <p className="mt-2 mb-5 text-lead">{p.body}</p>
                <a href={p.href} className={buttonVariants({ variant: "primary", className: "mt-auto gap-2" })}>
                  {p.action} <ArrowRight className="size-5 shrink-0" aria-hidden="true" />
                </a>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section id="habits" aria-labelledby="habits-title" className="bg-asphalt text-paint">
        <div className="shell py-20 sm:py-28">
          <h2 id="habits-title" className="text-hero leading-[0.92] font-black tracking-[-0.035em]">
            Three things <br className="max-sm:hidden" />
            that work anywhere
          </h2>
          <div className="mt-14 grid gap-6 lg:grid-cols-3">
            {ways.map((w) => (
              <article key={w.id} id={w.id} className={`habit ${w.look}`}>
                <Image src={w.img} alt={w.alt} width={1400} height={1000} sizes="(min-width: 1024px) 400px, 100vw" />
                <div>
                  <h3 className="text-h2">{w.title}</h3>
                  <p className="mt-3">{w.body}</p>
                  <p className="mt-4 font-bold">{w.fact}</p>
                  <a href={w.source.href} target="_blank" rel="noopener noreferrer" className="mt-auto inline-flex min-h-11 items-center text-small text-current underline underline-offset-4">
                    {w.source.name}
                    <span className="sr-only"> (opens in a new tab)</span>
                  </a>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section id="carpark" aria-labelledby="carpark-title" className="carpark-section">
        <div className="shell pt-20 pb-6 sm:pt-28">
          <h2 id="carpark-title" className="max-w-4xl text-h1">
            From musty car park to where everyone hangs out
          </h2>
          <p className="mt-5 max-w-2xl text-lead">
            Near my home there’s a hypermarket with a car park the size of a neighbourhood. I’d leave the shop alone and change the car park. Watch.
          </p>
        </div>
        <CarPark />
      </section>
      <div className="bg-[#10263f] text-paint">
        <div className="shell flex flex-wrap items-center gap-x-8 gap-y-4 py-10">
          <p className="max-w-2xl text-lead">Same hypermarket, new front yard. The difference is that you’d want to stay.</p>
          <Link href="/jalan-kita#goal-3" className={buttonVariants({ className: "border-paint bg-paint text-[#14191f] hover:bg-white hover:text-[#14191f]" })}>
            How it would happen
          </Link>
        </div>
      </div>

      <section aria-labelledby="flats" className="bg-[#a9d4ee] text-[#14191f]">
        <div className="shell grid gap-x-12 gap-y-8 py-16 sm:py-24 lg:grid-cols-[1fr_1.5fr] lg:items-center">
          <div>
            <h2 id="flats" className="text-h1">
              Flats with a garden in the middle
            </h2>
            <p className="mt-5 text-lead">Homes wrap around one shared garden, with shops and a bus stop at the front. Watch it go up.</p>
            <Link href="/courtyard-flats" className={buttonVariants({ variant: "primary", className: "mt-7 gap-2" })}>
              See the courtyard flats <ArrowRight className="size-5 shrink-0" aria-hidden="true" />
            </Link>
          </div>
          <Link href="/courtyard-flats" className="block overflow-hidden rounded-md">
            <Image src="/img/courtyard.webp" alt="Courtyard flats: five low blocks around a shared garden, with shops, a crossing and a bus stop in front" width={1440} height={810} sizes="(min-width: 1024px) 760px, 100vw" className="w-full transition-transform duration-500 hover:scale-[1.03] motion-reduce:transition-none" />
          </Link>
        </div>
      </section>

      <section aria-labelledby="lane" className="bg-asphalt text-paint">
        <div className="shell grid gap-x-12 gap-y-8 py-16 sm:py-24 lg:grid-cols-[1.5fr_1fr] lg:items-center">
          <div className="overflow-hidden rounded-md">
            <Clip video="/video/one-more-lane-loop.mp4" poster="/video/one-more-lane-wide.webp" name="one more lane" />
          </div>
          <div className="lg:order-first lg:col-start-2 lg:row-start-1">
            <h2 id="lane" className="text-h1">
              “Trains lose money.” <br />
              So do roads.
            </h2>
            <p className="mt-5 text-lead">Watch what one more lane really does. Then see what we pay every year just to look after the roads we have.</p>
            <Link href="/why-trains" className={buttonVariants({ className: "mt-7 gap-2 border-lane-moto bg-lane-moto text-[#14191f] hover:bg-white hover:text-[#14191f]" })}>
              See the real bill <ArrowRight className="size-5 shrink-0" aria-hidden="true" />
            </Link>
          </div>
        </div>
      </section>

      <section aria-labelledby="tolls" className="bg-lane-bus text-paint">
        <div className="shell grid gap-x-12 gap-y-8 py-16 sm:py-24 lg:grid-cols-[1fr_1.5fr] lg:items-center">
          <div className="overflow-hidden rounded-md lg:order-last">
            <Clip video="/video/tolls-loop.mp4" poster="/video/tolls-wide.webp" name="toll booths to cameras" />
          </div>
          <div>
            <h2 id="tolls" className="text-h1">
              Why do we still stop to pay?
            </h2>
            <p className="mt-5 text-lead">Put cameras over the road, take the toll booths out, and plant trees where the queue used to be.</p>
            <Link href="/tolls" className={buttonVariants({ className: "mt-7 gap-2 border-lane-moto bg-lane-moto text-[#14191f] hover:bg-white hover:text-[#14191f]" })}>
              See what’s stopping us <ArrowRight className="size-5 shrink-0" aria-hidden="true" />
            </Link>
          </div>
        </div>
      </section>

      <section aria-labelledby="federal">
        <div className="shell grid gap-x-12 gap-y-8 py-16 sm:py-24 lg:grid-cols-[1.5fr_1fr] lg:items-center">
          <div className="overflow-hidden rounded-md">
            <Clip video="/video/federal-highway-loop.mp4" poster="/video/federal-highway-wide.webp" name="the Federal Highway" />
          </div>
          <div>
            <h2 id="federal" className="text-h1">
              Bring back the BRT, KL to Klang
            </h2>
            <p className="mt-5 text-lead">Not everyone lives near the LRT. A bus with its own lane is cheap to build, easy to add to, and can get them there. We nearly had one, and I want it back.</p>
            <div className="mt-7 flex flex-wrap gap-3">
              <Link href="/bring-back-brt" className={buttonVariants({ variant: "primary" })}>
                Why I want it back
              </Link>
              <a href="/3d/brt" className={buttonVariants()}>
                Go inside a BRT stop
              </a>
            </div>
          </div>
        </div>
      </section>

      <section aria-labelledby="doors">
        <h2 id="doors" className="sr-only">
          Two questions everyone asks
        </h2>
        <div className="doors">
          <Link href="/worth-it" className="door bg-lane-moto text-[#14191f]">
            <Image src="/img/trains-here.webp" alt="" width={1600} height={900} sizes="(min-width: 1024px) 50vw, 100vw" />
            <span className="door-text">
              <strong>“Who’s going to pay for this?”</strong>
              <span>
                Is it worth the money <ArrowRight className="size-6 shrink-0" aria-hidden="true" />
              </span>
            </span>
          </Link>
          <Link href="/nuclear-101" className="door bg-[#cfe6f5] text-[#14191f]">
            <Image src="/img/reactor.webp" alt="" width={1600} height={800} sizes="(min-width: 1024px) 50vw, 100vw" />
            <span className="door-text">
              <strong>“Nuclear? Isn’t that dangerous?”</strong>
              <span>
                Take the crash course <ArrowRight className="size-6 shrink-0" aria-hidden="true" />
              </span>
            </span>
          </Link>
        </div>
      </section>

      <section aria-labelledby="people" className="bg-lane-bus text-paint">
        <div className="shell grid gap-x-16 gap-y-10 py-20 lg:grid-cols-[1fr_1.45fr]">
          <div>
            <h2 id="people" className="text-h1">
              I didn’t start this. They did.
            </h2>
            <p className="mt-5 text-lead">People across Malaysia were filming, measuring and asking for this before I wrote a word of it.</p>
            <Link href="/people" className={buttonVariants({ className: "mt-6 gap-2 border-paint bg-paint text-[#14191f] hover:bg-white hover:text-[#14191f]" })}>
              What each of them does <ArrowRight className="size-5 shrink-0" aria-hidden="true" />
            </Link>
          </div>
          <ul className="grid content-start gap-3 sm:grid-cols-2">
            {groups
              .filter((g) => g.id !== "public")
              .flatMap((g) => g.people)
              .map((p) => (
                <li key={p.name}>
                  <a href={p.ig ? `https://www.instagram.com/${p.ig}/` : p.links[0].href} target="_blank" rel="noopener noreferrer" className="tag">
                    <span>
                      <strong>{p.ig ? `@${p.ig}` : p.name}</strong>
                      <small>{p.ig ? "Instagram" : p.links[0].text}</small>
                    </span>
                    <ArrowUpRight className="size-6 shrink-0" aria-hidden="true" />
                    <span className="sr-only"> (opens in a new tab)</span>
                  </a>
                </li>
              ))}
          </ul>
        </div>
      </section>

      <section aria-labelledby="just-trains" className="bg-[#fff] text-[#14191f]">
        <div className="shell grid gap-x-14 gap-y-8 py-20 lg:grid-cols-[1.35fr_1fr] lg:items-center">
          <Image
            src="/img/train-meme.webp"
            alt="Meme. On the left, a crying face shouts: “The self-driving car problem will be solved by roads built for self-driving cars.” On the right, a calm bearded man, with a photo of railway tracks where his eyes should be."
            width={1800}
            height={903}
            sizes="(min-width: 1024px) 700px, 100vw"
            className="w-full"
          />
          <div>
            <p className="text-lead">if only there was a road for self driving cars that can bring many people at once and doesnt have to experience traffic jams.</p>
            <h2 id="just-trains" className="mt-4 text-h1">
              my brother thats just trains <span aria-hidden="true">😭😭😭</span>
            </h2>
            <Link href="/ideas#rail" className={buttonVariants({ variant: "primary", className: "mt-7" })}>
              Where I’d put the trains
            </Link>
            <Link href="/why-trains" className={buttonVariants({ className: "mt-3 lg:ml-3" })}>
              But trains lose money?
            </Link>
          </div>
        </div>
      </section>

      <section aria-labelledby="demand" className="bg-lane-moto text-[#14191f]">
        <div className="shell grid gap-x-14 gap-y-10 py-20 lg:grid-cols-2 lg:items-center">
          <div>
            <h2 id="demand">
              <span className="block text-lead font-normal">Nearly</span>
              <span className="block text-hero leading-none font-black tracking-[-0.035em] tabular-nums">40,000</span>
              <span className="mt-3 block text-h3 font-extrabold">East Coast Rail Link tickets sold in the first three hours</span>
            </h2>
            <p className="mt-6 max-w-xl text-lead">Given the option to not get stuck in jams for hours, and getting to enjoy the scenery for once, is a great tradeoff.</p>
          </div>
          <div>
            <ol className="grid gap-3">
              {tickets.map((s) => (
                <li key={s.when}>
                  <p className="font-bold">{s.when}</p>
                  <a href={s.href} target="_blank" rel="noopener noreferrer" className="group mt-1 flex min-h-12 items-center gap-3 text-[#14191f]">
                    <span aria-hidden="true" className="h-12 rounded-sm bg-[#14191f]" style={{ width: `${(s.sold / 120000) * 46}%` }} />
                    <span className="leading-tight">
                      <strong className="block font-display text-h3 font-extrabold tabular-nums">{s.sold.toLocaleString("en")}</strong>
                      <span className="text-small underline decoration-2 underline-offset-4 group-hover:decoration-4">{s.source}</span>
                      <span className="sr-only"> (opens in a new tab)</span>
                    </span>
                  </a>
                </li>
              ))}
            </ol>
            <p className="mt-6">
              Then they added 16 extra trips for the holidays, 6,800 more seats.{" "}
              <a href="https://www.thevibes.com/articles/news/131103/ecrl-adds-6800-seats-with-16-extra-services-for-year-end-travel-rush" target="_blank" rel="noopener noreferrer" className="font-bold underline decoration-2 underline-offset-4 hover:decoration-4">
                The Vibes<span className="sr-only"> (opens in a new tab)</span>
              </a>
            </p>
            <p className="mt-2 text-small">These are tickets sold in December 2026, with up to 30% off, not people carried.</p>
          </div>
        </div>
      </section>

      <section aria-labelledby="departures" className="bg-asphalt text-paint">
        <div className="shell py-20 sm:py-28">
          <h2 id="departures" className="text-h1">
            Change here for
          </h2>
          <p className="mt-4 mb-12 max-w-2xl text-lead">That’s the end of this line. I have three more.</p>
          <Departures />
        </div>
      </section>
    </>
  );
}
