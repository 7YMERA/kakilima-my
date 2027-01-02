// Every page on the site, in one place. The bar at the top, the menu, the footer and the stops at the bottom of each page all come from here.
export type Page = { href: string; text: string; note: string; /** A static 3D page outside the Next router, so it needs a full page load. */ plain?: boolean };

export const menu: { title: string; pages: Page[] }[] = [
  {
    title: "Streets and homes",
    pages: [
      { href: "/jalan-kita", text: "Jalan Kita", note: "The plan for 2036" },
      { href: "/oku-safety", text: "OKU safety", note: "Front door to train seat, no steps" },
      { href: "/courtyard-flats", text: "Courtyard flats", note: "Homes around a shared garden" },
      { href: "/ideas", text: "Map of ideas", note: "Every idea as one network" },
    ],
  },
  {
    title: "Buses and trains",
    pages: [
      { href: "/bring-back-brt", text: "Bring back the BRT", note: "KL to Klang, past the jam" },
      { href: "/why-trains", text: "“Trains lose money”", note: "So do roads. Here’s the bill" },
      { href: "/tolls", text: "Why do we still stop to pay?", note: "Swap toll booths for cameras" },
      { href: "/who-decides", text: "Who’s in charge?", note: "One boss for trains, buses and roads" },
    ],
  },
  {
    title: "Energy and money",
    pages: [
      { href: "/clean-energy", text: "Clean energy", note: "Why I’d run trains on nuclear" },
      { href: "/nuclear-101", text: "Nuclear crash course", note: "How it works, with a quiz" },
      { href: "/worth-it", text: "Is it worth the money?", note: "What doing nothing costs" },
    ],
  },
  {
    title: "Play in 3D",
    pages: [
      { href: "/explore", text: "Explore in 3D", note: "All of them, with pictures" },
      { href: "/3d/drive", text: "Drive my bus", note: "Pick people up on the way to KL", plain: true },
      { href: "/3d/play", text: "Build your street", note: "You have 36 metres", plain: true },
      { href: "/3d/klang-valley", text: "Klang Valley map", note: "Fly over it, 2026 or 2036", plain: true },
      { href: "/3d/brt", text: "Inside a BRT stop", note: "Flyover, crossing or underground?", plain: true },
      { href: "/3d/asia-jaya", text: "The stop they cancelled", note: "Their picture in 3D, with my changes", plain: true },
      { href: "/3d/map", text: "Home to KL", note: "Six stops, two years", plain: true },
      { href: "/3d/buses", text: "Run the bus stop", note: "How often should it come?", plain: true },
    ],
  },
  {
    title: "About",
    pages: [
      { href: "/trailer", text: "Trailer", note: "All of it in 38 seconds" },
      { href: "/people", text: "People", note: "They were doing this first" },
      { href: "/early-days", text: "Early days", note: "How both sites looked before" },
      { href: "/about", text: "About", note: "Me, and the name" },
    ],
  },
];

/** The game, which gets its own button on every page. */
export const DRIVE = menu.flatMap((g) => g.pages).find((p) => p.href === "/3d/drive")!;

/** The reading order, for the previous and next stops. */
export const route: Page[] = [
  { href: "/", text: "KakiLima", note: "Back to the start" },
  ...["/jalan-kita", "/oku-safety", "/courtyard-flats", "/ideas", "/bring-back-brt", "/why-trains", "/tolls", "/who-decides", "/clean-energy", "/nuclear-101", "/worth-it", "/explore", "/people", "/early-days", "/trailer", "/about"].map(
    (h) => menu.flatMap((g) => g.pages).find((p) => p.href === h)!,
  ),
];

/** My other sites. Each clip is a silent loop, copied from my portfolio or the site itself. */
export const MY_SITES = [
  { name: "Mind the Train", note: "Three rail lines I’d love to ride, with stations you can roll into", href: "https://mindthetrain-my.vercel.app", clip: { video: "/video/mind-the-train.mp4", poster: "/img/mind-the-train.webp" } },
  { name: "Alif Najmi", note: "My portfolio: who I am and what else I’ve made", href: "https://7ymera.github.io", clip: { video: "/video/portfolio.mp4", poster: "/img/portfolio.webp" } },
  { name: "halcyon", note: "My lab: fly behind a kingfisher, and every stop is something I can do", href: "https://halcyon-xy.vercel.app/", clip: { video: "/video/halcyon.mp4", poster: "/img/halcyon.webp" } },
];
