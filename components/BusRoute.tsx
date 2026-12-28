import Src from "./Src";

// The stops and what they connect to are from Wikipedia's route map of the cancelled BRT Federal Line. Drawn again here in our own style.
type Stop = [name: string, links?: string, /** Also on the Shah Alam Line (LRT3). */ shared?: "open" | "coming"];

const parts: { title: string; note: string; mixed?: boolean; stops: Stop[] }[] = [
  {
    title: "Around the city",
    note: "A one-way loop, so each direction gets half of these stops.",
    stops: [["Pasar Seni", "LRT, MRT"], ["Dayabumi", "KTM, ETS"], ["Sultan Sulaiman"], ["Jalan Travers", "MRT"], ["KL Sentral", "LRT, KTM, ETS, Monorail, KLIA trains"], ["Bangsar", "LRT"], ["Mid Valley", "KTM"]],
  },
  {
    title: "Down the middle of the highway",
    note: "On its own lane, past the jam.",
    stops: [["Universiti", "LRT"], ["Jalan Gasing"], ["Taman Jaya"], ["Asia Jaya", "LRT"], ["Seksyen 51"], ["Seri Setia", "KTM"], ["Setia Jaya", "KTM, Sunway BRT"], ["Subang Jaya", "LRT, KTM"]],
  },
  {
    title: "Shah Alam and Klang",
    note: "Back on the road with the cars. This is the part I’d change.",
    mixed: true,
    stops: [["Batu Tiga", "KTM"], ["Stadium Shah Alam", undefined, "open"], ["Shah Alam"], ["SIRIM", undefined, "coming"], ["UiTM", undefined, "open"], ["Seksyen 7"], ["Berkeley"], ["Klang", "KTM", "open"]],
  },
];

export default function BusRoute() {
  return (
    <div className="mt-14 rounded-md bg-[#fff] px-5 py-8 sm:px-8">
      <h3 className="text-h2">Every stop it would have made</h3>
      <p className="mt-3 max-w-2xl">
        They said it overlapped with the Shah Alam Line. The two meet at <strong>4 of these 23 stops</strong>. Look for the yellow ones.
      </p>
      <div className="mt-8 grid gap-x-10 lg:grid-cols-3">
        {parts.map((p) => (
          <div key={p.title}>
            <div className="lg:min-h-28">
              <h4 className="font-display text-h3 leading-tight font-extrabold">{p.title}</h4>
              <p className="mt-1 pb-4 text-small">{p.note}</p>
            </div>
            <ol className="brt-line pb-8" data-mixed={p.mixed || undefined}>
              {p.stops.map(([name, links, shared]) => (
                <li key={name} data-shared={shared}>
                  <span className="font-bold">{name}</span>
                  {links && <span className="block text-small">{links}</span>}
                  {shared && <span className="mt-0.5 block w-fit rounded-sm bg-lane-moto px-1.5 text-small font-bold">Shah Alam Line{shared === "coming" && ", not built yet"}</span>}
                </li>
              ))}
            </ol>
          </div>
        ))}
      </div>
      <p className="flex flex-wrap gap-x-8 text-small">
        <span className="flex items-center gap-2">
          <span className="h-1.5 w-8 bg-lane-bus" aria-hidden="true" /> Planned bus route
        </span>
        <span className="flex items-center gap-2">
          <span className="brt-dash h-1.5 w-8" aria-hidden="true" /> Planned, sharing the road with cars
        </span>
      </p>
      <p className="mt-3 max-w-3xl text-small">
        Redrawn from Wikipedia. The planners said 25 stops, but no official list is online any more, so a couple may be missing.
      </p>
      <Src s={{ name: "Wikipedia, BRT Federal Line", href: "https://en.wikipedia.org/wiki/BRT_Federal_Line" }} />
    </div>
  );
}
