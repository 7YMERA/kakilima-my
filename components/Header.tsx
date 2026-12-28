"use client";

import { BusFront, ChevronDown, Menu, X } from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { cn } from "@/lib/cn";
import { DRIVE, menu } from "@/lib/site";
import { Mark } from "./Mark";
import PageLink from "./PageLink";
import { SoundButton } from "./Sound";

export default function Header() {
  const pathname = usePathname();
  // "all" is the full menu on small screens, otherwise the topic whose list is open
  const [open, setOpen] = useState<string | null>(null);
  const bar = useRef<HTMLElement>(null);
  const has = (g: (typeof menu)[number]) => g.pages.some((p) => p.href === pathname);
  const here = menu.find(has) ?? menu[0];
  useEffect(() => setOpen(null), [pathname]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setOpen(null);
      bar.current?.querySelector<HTMLElement>('button[aria-expanded="true"]')?.focus();
    };
    const outside = (e: Event) => !bar.current?.contains(e.target as Node) && setOpen(null);
    document.addEventListener("keydown", onKey);
    document.addEventListener("pointerdown", outside);
    document.addEventListener("focusin", outside);
    return () => {
      document.removeEventListener("keydown", onKey);
      document.removeEventListener("pointerdown", outside);
      document.removeEventListener("focusin", outside);
    };
  }, [open]);

  return (
    <header ref={bar} className="edge sticky top-0 z-30 border-x-0 border-t-0 border-border bg-bg">
      <div className="shell flex items-center gap-x-1 py-2">
        <Link href="/" className="mr-auto flex min-h-11 items-center gap-2.5 rounded-md text-text no-underline">
          <Mark className="size-9" />
          <span className="pt-[0.2em] font-display text-[1.3rem] leading-none font-extrabold tracking-tight">KakiLima</span>
        </Link>
        <nav aria-label="Main" className="max-[72rem]:hidden">
          <ul className="flex">
            {menu.map((g, i) => (
              <li key={g.title} className="relative">
                <button
                  type="button"
                  aria-expanded={open === g.title}
                  aria-controls={`topic-${i}`}
                  onClick={() => setOpen(open === g.title ? null : g.title)}
                  className={cn("flex min-h-11 cursor-pointer items-center gap-1 rounded-md px-3 max-xl:px-2 font-bold whitespace-nowrap hover:bg-sunk hover:text-brand aria-expanded:bg-sunk", has(g) ? "text-brand underline decoration-[3px] underline-offset-8" : "text-text")}
                >
                  {g.title}
                  <ChevronDown className={cn("size-4 shrink-0", open === g.title && "rotate-180")} aria-hidden="true" />
                </button>
                <ul id={`topic-${i}`} hidden={open !== g.title} className={cn("edge absolute top-full mt-2 w-80 rounded-md border-border bg-bg p-2 shadow-lg", i > 2 ? "right-0" : "left-0")}>
                  {g.pages.map((p) => (
                    <li key={p.href}>
                      <PageLink page={p} onClick={() => setOpen(null)} aria-current={pathname === p.href ? "page" : undefined} className=" block rounded-md px-3 py-2 text-text no-underline hover:bg-sunk aria-[current]:bg-sunk">
                          <span className="block leading-snug font-bold text-brand underline decoration-2 underline-offset-4">{p.text}</span>
                          <span className="mt-0.5 block text-small leading-snug text-muted">{p.note}</span>
                        </PageLink>
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ul>
        </nav>
        <a href={DRIVE.href} className="mx-2 flex min-h-11 items-center gap-2 whitespace-nowrap rounded-md bg-lane-moto px-3.5 font-bold text-[#14191f] no-underline hover:underline max-sm:hidden">
          <BusFront className="size-5" aria-hidden="true" />
          Drive my bus
        </a>
        <SoundButton />
        <button
          type="button"
          aria-expanded={open === "all"}
          aria-controls="all-pages"
          onClick={() => setOpen(open === "all" ? null : "all")}
          className="min-[72rem]:hidden flex min-h-11 cursor-pointer items-center gap-2 rounded-md bg-text px-3.5 font-bold text-bg hover:bg-brand hover:text-brand-ink"
        >
          {open === "all" ? <X className="size-5" aria-hidden="true" /> : <Menu className="size-5" aria-hidden="true" />}
          Menu
        </button>
      </div>
      <nav id="all-pages" aria-label="All pages" hidden={open !== "all"} className="min-[72rem]:hidden edge absolute inset-x-0 top-full max-h-[calc(100dvh-4rem)] overflow-y-auto overscroll-contain border-x-0 border-t-0 border-border bg-bg shadow-lg">
        <div className="shell pt-6 sm:hidden">
          <a href={DRIVE.href} className="flex min-h-16 items-center gap-3 rounded-md bg-lane-moto px-4 font-display text-h3 font-extrabold text-[#14191f] no-underline">
            <BusFront className="size-7" aria-hidden="true" />
            Drive my bus <span aria-hidden="true" className="ml-auto">→</span>
          </a>
        </div>
        <div className="shell py-4">
          {menu.map((g) => (
            <details key={g.title} name="topics" open={g === here} className="edge group border-x-0 border-t-0 border-border last:border-b-0">
              <summary className="flex min-h-14 cursor-pointer items-center justify-between gap-4 rounded-md font-display text-h3 font-extrabold hover:text-brand">
                {g.title}
                <ChevronDown className="size-6 shrink-0 group-open:rotate-180" aria-hidden="true" />
              </summary>
              <ul className="grid gap-x-6 pb-3 sm:grid-cols-2">
                {g.pages.map((p) => (
                  <li key={p.href}>
                    <PageLink page={p} onClick={() => setOpen(null)} aria-current={pathname === p.href ? "page" : undefined} className="-mx-2 block rounded-md px-2 py-2 text-text no-underline hover:bg-sunk aria-[current]:bg-sunk">
                          <span className="block leading-snug font-bold text-brand underline decoration-2 underline-offset-4">{p.text}</span>
                          <span className="mt-0.5 block text-small leading-snug text-muted">{p.note}</span>
                        </PageLink>
                  </li>
                ))}
              </ul>
            </details>
          ))}
        </div>
      </nav>
    </header>
  );
}
