"use client";

import { Pause, Play } from "lucide-react";
import { useEffect, useRef, useState } from "react";

/** A silent loop that downloads and plays only while it is on screen. */
export default function Clip({ video, poster, name }: { video: string; poster: string; name: string }) {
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
