import { Fold } from "./Fold";
import Player from "./Player";
import Src from "./Src";

const malayMail = { name: "Malay Mail, November 2017", href: "https://www.malaymail.com/news/malaysia/2017/11/28/kl-klang-brt-scrubbed-due-to-overlap-with-lrt3-says-putrajaya/1520125" };
const vibes = { name: "The Vibes, March 2023", href: "https://www.thevibes.com/articles/news/86667/no-plans-to-revive-scrapped-brt-federal-line-loke" };
const star2024 = { name: "The Star, 22 October 2024", href: "https://www.thestar.com.my/metro/metro-news/2024/10/22/kuala-lumpur-bus-lanes-a-success-to-be-expanded" };
const star2026 = { name: "The Star, 22 May 2026", href: "https://www.thestar.com.my/metro/metro-news/2026/05/22/three-new-bus-lanes-for-kl-city" };
const paultan = { name: "paultan.org, July 2026", href: "https://paultan.org/2026/07/03/loke-to-meet-sultan-of-selangor-to-explain-lrt3-facts/" };

const roads = [
  ["Jalan Ipoh", "due late 2026"],
  ["Jalan Cheras", "due late 2026"],
  ["Jalan Gombak", "due late 2027"],
  ["Federal Highway", "no date found"],
];

const history = [
  { when: "2017", body: "The KL to Klang BRT is dropped. The reason given is that it “overlaps” with LRT3.", s: malayMail },
  { when: "March 2023", body: "The transport minister says there’s no plan to bring that BRT back, because the rail network is growing.", s: vibes },
  { when: "October 2024", body: "Rapid Bus plans bus lane trials on Jalan Ipoh, Jalan Gombak, Jalan Cheras and the Federal Highway.", s: star2024 },
  { when: "May 2026", body: "The first three get dates. The article doesn’t mention the Federal Highway.", s: star2026 },
  { when: "June 2026", body: "LRT3 opens as the Shah Alam Line.", s: paultan },
];

// The words are the captions burned into public/video/federal-pilot.mp4. Change them here if the film is cut again.
const transcript = [
  ["0:00", "A bus waits at a stop on a street full of cars.", "This is my bus from Shah Alam to KL."],
  ["0:05", "The Federal Highway from above, jammed both ways.", "It isn’t slow. It’s stuck behind everyone else."],
  ["0:11", "A map. A blue line runs from Pasar Seni to Klang. It’s drawn between stops, not surveyed.", "We nearly fixed this. In 2017, there was a plan for a bus lane down the middle of the Federal Highway."],
  ["0:19", "LRT3, the Shah Alam Line, appears in light blue.", "It got cancelled. The reason? It overlaps with LRT3."],
  ["0:25", "Four stops turn yellow: Stadium Shah Alam, SIRIM, UiTM and Klang.", "I traced 23 of the stops. The two lines share four."],
  ["0:31", "A list: Jalan Ipoh, Jalan Cheras, Jalan Gombak, Federal Highway.", "In October 2024, Rapid Bus named its next four bus lanes."],
  ["0:36", "Dates appear: late 2026, late 2026 and late 2027. The Federal Highway says “no date found”.", "By May 2026, three had dates. Guess which one didn’t."],
  ["0:42", "My concept in 3D: a blue bus lane, a stop and a footbridge go into the middle of the highway.", "So here’s my ask. Put the Federal Highway back on the list."],
  ["0:50", "My concept in 3D: a bus passes the jam in its own lane.", "Start small. One lane, rush hour only, and see if it works."],
  ["0:57", "My concept in 3D: someone in yellow gets off one bus, walks along the platform and waits for the next.", "Then fix the change. Step off, stay on the platform, get on the next bus."],
  ["1:07", "My concept in 3D: a bus drives down a city street in a blue lane.", "Same bus. Its own lane."],
  ["1:12", "A yellow end card.", "Put the Federal Highway back on the list. Alif Najmi, KakiLima × Mind the Train. 3D scenes are my own concept, not an official plan."],
];

/** The pilot film and what it asks for. Script and sources: personal/video-making/federal-brt in agent-skills-index. */
export default function Pilot() {
  return (
    <section aria-labelledby="the-list" className="shell pt-20">
      <h2 id="the-list" className="max-w-4xl text-h1">
        Put the Federal Highway back on the list
      </h2>
      <p className="mt-5 max-w-3xl text-lead">In October 2024, Rapid Bus said it was planning bus lane trials on four roads. By May 2026, three of them had dates. This is about the fourth.</p>

      <figure className="mt-8 max-w-[calc(80svh*16/9)]">
        <Player src="/video/federal-pilot.mp4" poster="/video/federal-pilot.webp" aria-label="Put the Federal Highway back on the list, 77 seconds, with music. The words are on the screen and in the transcript below." className="aspect-video w-full rounded-md bg-asphalt" />
        <figcaption className="mt-2 text-small text-muted">77 seconds, with music. The 3D scenes are my concept, not an official plan.</figcaption>
      </figure>

      <Fold label="Read the film instead" topic="transcript">
        <ol className="mt-4">
          {transcript.map(([at, picture, words]) => (
            <li key={at} className="edge grid grid-cols-[3.5rem_1fr] border-x-0 border-b-0 border-border py-4">
              <span className="text-small text-muted tabular-nums">{at}</span>
              <div className="max-w-2xl">
                <p className="font-bold">{words}</p>
                <p className="text-small text-muted">{picture}</p>
              </div>
            </li>
          ))}
        </ol>
      </Fold>

      <div className="mt-12 grid gap-x-14 gap-y-10 lg:grid-cols-2">
        <div className="self-start rounded-md bg-lane-bus p-6 text-paint sm:p-8">
          <h3 className="text-h3">The four roads, as of May 2026</h3>
          <dl className="mt-4">
            {roads.map(([road, date], i) => (
              <div key={road} className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 border-t-2 border-paint/40 py-3">
                <dt className="font-display text-h3 font-extrabold">{road}</dt>
                <dd className={`rounded-sm px-2.5 py-0.5 font-bold text-[#14191f] ${i === 3 ? "bg-lane-moto" : "bg-paint"}`}>{date}</dd>
              </div>
            ))}
          </dl>
          <p className="flex flex-wrap gap-x-8">
            <Src s={star2024} />
            <Src s={star2026} />
          </p>
        </div>
        <div>
          <h3 className="text-h2">So start small</h3>
          <p className="mt-4">One lane, at rush hour, for six months. Time the buses and the cars. If it doesn’t work, take it out.</p>
          <p className="mt-4">Cars lose a lane at rush hour. That’s real, so measure both sides.</p>
          <p className="mt-4">
            <strong>“No date found” only means this:</strong> the articles read on 2 January 2027 didn’t give one. It doesn’t mean the Federal Highway lane was dropped.
          </p>
        </div>
      </div>

      <Fold label="How it got here, 2017 to 2026" topic="sources">
        <ol className="mt-4">
          {history.map((h) => (
            <li key={h.when} className="edge grid gap-x-10 gap-y-1 border-x-0 border-b-0 border-border py-5 lg:grid-cols-[12rem_1fr]">
              <h3 className="text-h3">{h.when}</h3>
              <div className="max-w-2xl">
                <p>{h.body}</p>
                <Src s={h.s} />
              </div>
            </li>
          ))}
        </ol>
      </Fold>
    </section>
  );
}
