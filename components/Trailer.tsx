"use client";

import { Check, Download, Play, Share2, X } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { cn } from "@/lib/cn";
import { sound } from "@/src/sound.js";

// Two cuts of the same film (tools/trailer): wide, and tall for phones and stories.
const LINK = "https://kakilima-my.vercel.app/trailer";
const TEXT = "KakiLima: my ideas for safer streets in Malaysia.";
const isTall = () => matchMedia("(orientation: portrait)").matches;
const file = (tall: boolean) => `/video/trailer-${tall ? "tall" : "wide"}.mp4`;

/** Shares the video file itself where the phone allows it, and copies the link everywhere else. */
function ShareTrailer() {
  const [step, setStep] = useState<"idle" | "busy" | "ready" | "copied" | "failed">("idle");
  const video = useRef<File>(null);

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(LINK);
      setStep("copied");
    } catch {
      setStep("failed");
    }
  };
  const share = async () => {
    const probe = new File(["0"], "kakilima.mp4", { type: "video/mp4" });
    if (!navigator.canShare?.({ files: [probe] })) return copy();
    try {
      if (!video.current) {
        setStep("busy");
        const r = await fetch(file(true));
        if (!r.ok) throw new Error("no video");
        video.current = new File([await r.blob()], "kakilima.mp4", { type: "video/mp4" });
      }
      await navigator.share({ files: [video.current], text: `${TEXT} ${LINK}` });
      setStep("idle");
    } catch (e) {
      const name = (e as Error).name;
      if (name === "AbortError") return setStep("idle"); // they closed the share sheet
      if (name === "NotAllowedError" && video.current) return setStep("ready"); // the download took longer than the tap lasts
      copy();
    }
  };

  const words = { idle: "Share it", busy: "Getting the video…", ready: "Ready. Tap to share", copied: "Link copied", failed: "Couldn’t copy the link" }[step];
  const Icon = step === "copied" ? Check : Share2;
  return (
    <button type="button" onClick={share} aria-disabled={step === "busy"} className="trailer-act is-main">
      <Icon className="size-5" aria-hidden="true" /> <span aria-live="polite">{words}</span>
    </button>
  );
}

function Actions() {
  return (
    <div className="trailer-acts">
      <ShareTrailer />
      <a href={file(true)} download="kakilima-trailer-tall.mp4" className="trailer-act">
        <Download className="size-5" aria-hidden="true" /> <span>Save <span className="trailer-long">for stories</span></span>
      </a>
      <a href={file(false)} download="kakilima-trailer-wide.mp4" className="trailer-act">
        <Download className="size-5" aria-hidden="true" /> Save wide
      </a>
    </div>
  );
}

const film = { controls: true, playsInline: true, preload: "none", onPlay: () => sound.hold(true), "aria-label": "KakiLima trailer, 38 seconds, with music. The words are on the screen." } as const;

/** The button in the opening. Nothing downloads until it's pressed, and that press lets the music play. */
export function TrailerButton({ className }: { className?: string }) {
  const box = useRef<HTMLDialogElement>(null);
  const video = useRef<HTMLVideoElement>(null);
  const [tall, setTall] = useState(false);

  const open = () => {
    const v = video.current!;
    const t = isTall();
    setTall(t);
    if (!v.src.endsWith(file(t))) v.src = file(t);
    v.currentTime = 0;
    box.current!.showModal();
    v.play().catch(() => {}); // the controls are there if the browser says no
  };

  return (
    <>
      <button type="button" data-quiet onClick={open} className={className}>
        <Play className="size-5" fill="currentColor" aria-hidden="true" /> Watch the trailer
      </button>
      <dialog ref={box} aria-label="KakiLima trailer" className="trailer-box" onClose={() => {
          video.current!.pause();
          sound.hold(false);
        }} onClick={(e) => e.target === box.current && box.current.close()}>
        <div>
          <video ref={video} {...film} className={tall ? "is-tall" : undefined} />
          <div className="trailer-bar">
            <Actions />
            <button type="button" onClick={() => box.current!.close()} aria-label="Close" className="trailer-act">
              <X className="size-5" aria-hidden="true" /> <span className="trailer-long">Close</span>
            </button>
          </div>
        </div>
      </dialog>
    </>
  );
}

/** The player on /trailer. */
export function TrailerPlayer() {
  const [tall, setTall] = useState<boolean>();
  const back = useRef(0);
  useEffect(() => {
    setTall(isTall());
    return () => {
      clearTimeout(back.current);
      sound.hold(false);
    };
  }, []);
  // Dragging along the film pauses it for a moment, so the site's music waits before it comes back.
  const onPause = () => {
    clearTimeout(back.current);
    back.current = window.setTimeout(() => sound.hold(false), 1200);
  };
  const onPlay = () => {
    clearTimeout(back.current);
    sound.hold(true);
  };
  const t = tall ?? false;
  return (
    <div className="trailer-page">
      <video key={String(t)} {...film} onPlay={onPlay} onPause={onPause} src={file(t)} poster={`/img/trailer-${t ? "tall" : "wide"}.webp`} className={cn(t && "is-tall")} />
      <Actions />
    </div>
  );
}
