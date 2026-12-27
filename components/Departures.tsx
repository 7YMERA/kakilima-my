"use client";

import { ArrowUpRight, Pause, Play } from "lucide-react";
import Image from "next/image";
import { useEffect, useRef, useState } from "react";
import { cn } from "@/lib/cn";
import { MY_SITES } from "@/lib/site";

// The way out of the site, as a split-flap station board. Names stay under COLS letters.
const COLS = 14;
const LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

function Flaps({ text, run, delay }: { text: string; run: boolean; delay: number }) {
  const target = text.toUpperCase().padEnd(COLS, " ");
  const [shown, setShown] = useState(target);

  useEffect(() => {
    if (!run) return;
    let step = 0;
    let timer: ReturnType<typeof setInterval>;
    const wait = setTimeout(() => {
      timer = setInterval(() => {
        step += 1;
        setShown([...target].map((c, i) => (c === " " || i < step - 6 ? c : LETTERS[(c.charCodeAt(0) * 7 + step * 5 + i) % 26])).join(""));
        if (step > COLS + 6) clearInterval(timer);
      }, 45);
    }, delay);
    return () => {
      clearTimeout(wait);
      clearInterval(timer);
      setShown(target);
    };
  }, [run, delay, target]);

  return (
    <span aria-hidden="true" className="flaps">
      {[...shown].map((c, i) => (
        <span key={i}>{c}</span>
      ))}
    </span>
  );
}

/** A silent loop that downloads and plays only while it is on screen. */
function Clip({ video, poster, name }: { video: string; poster: string; name: string }) {
  const ref = useRef<HTMLVideoElement>(null);
  const held = useRef(false); // paused by hand, so scrolling back does not start it again
  const [playing, setPlaying] = useState(false);

  useEffect(() => {
    const v = ref.current!;
    held.current = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const seen = new IntersectionObserver(([e]) => (e.isIntersecting ? held.current || v.play().catch(() => {}) : v.pause()), { threshold: 0.3 });
    seen.observe(v);
    return () => seen.disconnect();
  }, []);

  const toggle = () => {
    const v = ref.current!;
    held.current = !v.paused;
    if (v.paused) v.play().catch(() => {});
    else v.pause();
  };
  const Icon = playing ? Pause : Play;

  return (
    <div className="departure-clip">
      <video ref={ref} src={video} poster={poster} muted loop playsInline preload="none" aria-hidden="true" tabIndex={-1} onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} />
      <button type="button" onClick={toggle} aria-label={`${playing ? "Pause" : "Play"} the ${name} clip`}>
        <Icon className="size-5" aria-hidden="true" />
      </button>
    </div>
  );
}

export default function Departures() {
  const board = useRef<HTMLDivElement>(null);
  const [run, setRun] = useState(false);

  useEffect(() => {
    if (!board.current || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const seen = new IntersectionObserver(([e]) => e.isIntersecting && (setRun(true), seen.disconnect()), { threshold: 0.25 });
    seen.observe(board.current);
    return () => seen.disconnect();
  }, []);

  return (
    <div ref={board}>
      <ul className="grid gap-6 lg:grid-cols-2">
        {[...MY_SITES].sort((a, b) => Number(!!a.clip) - Number(!!b.clip)).map((s, i) => (
          <li key={s.name} className={cn(s.clip && "departure-wide")}>
            {s.clip && <Clip {...s.clip} name={s.name} />}
            <a href={s.href} target="_blank" rel="noopener noreferrer" className="departure">
              {s.img && <Image src={s.img} alt="" width={1200} height={630} sizes="(min-width: 1024px) 620px, 100vw" className="departure-img" />}
              <span className="sr-only">{s.name}: </span>
              <Flaps text={s.name} run={run} delay={i * 200} />
              <span className="mt-4 block text-lead">{s.note}</span>
              <span className="departure-go">
                {s.name === "Alif Najmi" ? "Visit my portfolio" : `Visit ${s.name}`} <ArrowUpRight className="size-5 shrink-0" aria-hidden="true" />
              </span>
              <span className="sr-only"> (opens in a new tab)</span>
            </a>
          </li>
        ))}
      </ul>
    </div>
  );
}
