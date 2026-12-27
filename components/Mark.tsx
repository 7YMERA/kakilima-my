// The site's icon: a street with its own bus lane, a bike lane, and a wheelchair user on a level sidewalk.
// Made by blender/scripts/icon.py and icon_files.py.
export function Mark({ className = "" }: { className?: string }) {
  return <img src="/img/logo.webp" alt="" width={128} height={128} className={className} />;
}

// Goal numbers sit on the yellow shield that marks Malaysian federal routes.
export function RouteShield({ n }: { n: number }) {
  return (
    <svg viewBox="0 0 48 52" className="h-14 w-13 shrink-0" role="img" aria-label={`Goal ${n}`}>
      <path d="M24 2 45 13v26L24 50 3 39V13z" fill="#ffc20e" stroke="#14191f" strokeWidth="3" strokeLinejoin="round" />
      <text x="24" y="36" textAnchor="middle" fontSize="28" fontWeight="900" fill="#14191f" style={{ fontFamily: "var(--font-display)" }}>
        {n}
      </text>
    </svg>
  );
}
