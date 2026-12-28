import type { Source } from "@/content/ideas";

/** A link to where a fact comes from. */
export default function Src({ s }: { s: Source }) {
  return (
    <a href={s.href} target="_blank" rel="noopener noreferrer" className="inline-flex min-h-11 items-center text-small text-current underline underline-offset-4">
      {s.name}
      <span className="sr-only"> (opens in a new tab)</span>
    </a>
  );
}
