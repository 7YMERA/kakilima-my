import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { Fold } from "@/components/Fold";
import IdeaBody from "@/components/IdeaBody";
import IdeasMap from "@/components/IdeasMap";
import { CHECKED, ideas } from "@/content/ideas";
import { cn } from "@/lib/cn";

export const metadata: Metadata = {
  title: "Ideas",
  description: "Sidewalks, crossings, buses, highways, trains built here, recycling and clean power, drawn as one network.",
};

export default function IdeasPage() {
  return (
    <div className="shell pt-12 pb-24">
      <h1 className="max-w-4xl text-h1">Every idea, on one map</h1>
      <p className="mt-5 max-w-2xl text-lead">
        A sidewalk is useless without a crossing, and a train is useless without a sidewalk. So the ideas are drawn as one network. Pick a stop.
      </p>

      <nav aria-label="Map of the ideas" className="mt-12">
        <IdeasMap />
      </nav>
      <h2 className="mt-24 max-w-3xl text-h1">The bigger ones</h2>
      <p className="mt-5 max-w-2xl text-lead">
        These go further than Jalan Kita, and each one links to where its numbers come from. Nuclear has <Link href="/clean-energy" className="link">its own page</Link>.
      </p>

      <div className="mt-14 grid gap-28">
        {ideas.filter((i) => i.id !== "power").map((i) => (
          <section key={i.id} id={i.id} aria-labelledby={`${i.id}-title`}>
            <div aria-hidden="true" className={cn("h-2 w-full", i.lane)} />
            <h3 id={`${i.id}-title`} className="mt-6 max-w-3xl text-h1">
              {i.title}
            </h3>
            {i.image && (
              <Image src={i.image.src} alt={i.image.alt} width={1600} height={900} sizes="(min-width: 1248px) 1168px, 100vw" className={cn("mt-8 rounded-md", i.image.bg)} />
            )}
            <p className="mt-8 max-w-3xl text-lead">{i.body[0]}</p>
            <Fold label="The rest of the idea, and the fact check" topic={i.title}>
              <IdeaBody idea={{ ...i, body: i.body.slice(1) }} />
            </Fold>
          </section>
        ))}
      </div>

      <p className="mt-6 text-small text-muted">All figures checked on {CHECKED}.</p>
    </div>
  );
}
