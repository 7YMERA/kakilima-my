import type { Metadata } from "next";
import Link from "next/link";
import { TrailerPlayer } from "@/components/Trailer";
import { buttonVariants } from "@/components/ui/button";

const description = "KakiLima in 38 seconds: from my jam in 2026 to the streets I’d build by 2036.";

export const metadata: Metadata = {
  title: "Trailer",
  description,
  openGraph: {
    title: "KakiLima, the trailer",
    description,
    type: "video.other",
    url: "/trailer",
    images: [{ url: "/img/trailer-share.jpg", width: 1200, height: 630, alt: "Shophouses spelling KakiLima turning from grey to bright as a yellow line sweeps past" }],
    videos: [{ url: "https://kakilima-my.vercel.app/video/trailer-wide.mp4", width: 1920, height: 1080, type: "video/mp4" }],
  },
};

export default function TrailerPage() {
  return (
    <div className="shell pt-10 pb-24">
      <h1 className="text-h1">KakiLima in 38 seconds</h1>
      <p className="mt-4 mb-8 max-w-2xl text-lead">Turn the sound on. Then send it to someone who’s stuck in a jam right now.</p>
      <TrailerPlayer />
      <div className="mt-14 max-w-2xl">
        <h2 className="text-h2">What you just saw</h2>
        <p className="mt-4 text-lead">
          My bus, stuck in the 2026 jam. Then a yellow line sweeps past and it’s 2036: sidewalks stay level, a car park becomes a place to hang out, flats sit around a garden, and
          buses get their own lane to KL.
        </p>
        <p className="mt-4 text-lead">These are my ideas, drawn in 3D. Nobody has approved or built them. The plan says how it could happen and what it costs.</p>
        <Link href="/jalan-kita" className={buttonVariants({ variant: "primary", className: "mt-7" })}>
          Read the plan
        </Link>
      </div>
    </div>
  );
}
