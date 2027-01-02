"use client";

import { useEffect, useRef, type ComponentProps } from "react";
import { sound } from "@/src/sound.js";

/** A film with its own sound. Nothing downloads or plays until it's pressed, and the site's music steps aside while it runs. */
export default function Player(props: ComponentProps<"video">) {
  const back = useRef(0);
  useEffect(
    () => () => {
      clearTimeout(back.current);
      sound.hold(false);
    },
    [],
  );
  // Dragging along the film pauses it for a moment, so the site's music waits before it comes back.
  const onPause = () => {
    clearTimeout(back.current);
    back.current = window.setTimeout(() => sound.hold(false), 1200);
  };
  const onPlay = () => {
    clearTimeout(back.current);
    sound.hold(true);
  };
  return <video controls playsInline preload="none" {...props} onPlay={onPlay} onPause={onPause} />;
}
