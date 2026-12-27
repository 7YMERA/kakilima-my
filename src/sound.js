/*
 * The site's music and street sounds, shared by the pages and the 3D ones. It's on by default. Browsers
 * keep a page silent until the first tap, click or key press, so nothing downloads before the browser allows sound.
 * Two music tracks play in step: `tune` always, `tune-2036` louder as the street gets better. One bed of street sound sits under them.
 * mood({ band: 0..1, jam: 0..1, day: 0..1, night: 0..1 }) sets the mix. The files come from tools/make-audio.py.
 */
const KEY = 'kakilima-sound', EDGE = 0.25; // seconds of padding on each end of a file
const FILES = { base: ['tune', 0.9], band: ['tune-2036', 0.9], jam: ['street-2026', 1], day: ['street-2036', 1], night: ['street-night', 1] };
const Ctx = typeof window !== 'undefined' && (window.AudioContext || window.webkitAudioContext);
const heard = new Set();
const LOUD = 0.85;
let ctx, master, gains, loading, disarm, on = false, held = false, want = { band: 0.6, jam: 0, day: 0.4, night: 0 };

const tell = () => heard.forEach((f) => f(on));
const glide = (p, v, secs) => { const t = ctx.currentTime; p.cancelScheduledValues(t); p.setTargetAtTime(v, t, secs / 3); };
function mix(secs = 2.4) { if (gains) for (const k in FILES) glide(gains[k].gain, (k === 'base' ? 1 : want[k] ?? 0) * FILES[k][1], secs); }

const saved = () => { try { return localStorage.getItem(KEY); } catch { return null; /* storage can be blocked */ } };
export const remember = (v) => { try { localStorage.setItem(KEY, v ? 'on' : 'off'); } catch { /* storage can be blocked */ } };

/**
 * Calls run() once, at the first moment the browser allows sound. A tap, click or key press always counts. Scrolling or moving
 * the mouse counts only where the browser already trusts the site, so those just ask. Never runs after the visitor turned sound off,
 * or on a phone that's saving data. Sound buttons and videos handle their own taps.
 */
export function startWhenAllowed(run) {
  if (!Ctx || (navigator.connection?.saveData && saved() !== 'on')) return () => {};
  const TAPS = ['pointerup', 'touchend', 'click', 'keydown'], MOVES = ['wheel', 'touchmove', 'pointermove'], how = { capture: true, passive: true };
  let probe;
  const off = () => { for (const e of [...TAPS, ...MOVES]) removeEventListener(e, poke, how); probe?.close(); probe = null; };
  const go = () => { if (held || document.hidden || saved() === 'off') return; off(); run(); };
  function poke(e) {
    if (!e.isTrusted || saved() === 'off' || e.target.closest?.('[data-sound], [data-quiet], video')) return;
    const active = navigator.userActivation;
    if (TAPS.includes(e.type)) { if (active ? active.isActive : e.key !== 'Escape') go(); }
    else if (active?.hasBeenActive) go();
    else if (!probe) { probe = new Ctx(); const ask = () => { if (probe?.state === 'running') go(); }; probe.onstatechange = ask; ask(); }
  }
  for (const e of [...TAPS, ...MOVES]) addEventListener(e, poke, how);
  return off;
}

function load() {
  return (loading ??= (async () => {
    const got = await Promise.all(Object.entries(FILES).map(async ([k, [f]]) => {
      const r = await fetch(`/audio/${f}.mp3`); if (!r.ok) throw new Error(f);
      const bytes = await r.arrayBuffer(); return [k, await new Promise((ok, no) => { ctx.decodeAudioData(bytes, ok, no); })];
    }));
    gains = {}; const start = ctx.currentTime + 0.08;
    for (const [k, buffer] of got) {
      const g = ctx.createGain(), s = ctx.createBufferSource(), len = k === 'base' || k === 'band' ? 24 * 4 * 60 / 84 : 24;
      g.gain.value = 0; Object.assign(s, { buffer, loop: true, loopStart: EDGE / 2, loopEnd: EDGE / 2 + len }); s.connect(g).connect(master); s.start(start, EDGE / 2); gains[k] = g;
    }
    mix(1.2);
  })().catch((e) => { loading = null; throw e; }));
}

export const sound = {
  get can() { return !!Ctx; },
  get on() { return on; },
  /** Turning it on has to happen inside a tap or a key press. */
  async set(v, byItself = false) {
    if (!Ctx || v === on) return;
    on = v; disarm?.(); tell(); if (!byItself) remember(v);
    if (!ctx) { ctx = new Ctx(); master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination); }
    if (!v) { glide(master.gain, 0, 0.4); setTimeout(() => { if (!on) ctx.suspend(); }, 700); return; }
    ctx.resume(); if (!held) glide(master.gain, LOUD, byItself ? 2.5 : 1);
    if (ctx.state !== 'running') addEventListener('pointerup', () => { if (on && !held) ctx.resume(); }, { once: true });
    try { await load(); } catch { on = false; tell(); }
  },
  mood(m) { const next = { ...want, ...m }; if (Object.keys(next).every((k) => Math.abs(next[k] - want[k]) < 0.02)) return; want = next; mix(); },
  /** Short notes for things the visitor does: 'lane', 'arrive', and on the bus 'tap', 'bell', 'door', 'horn'. In key with the music. */
  cue(name) {
    if (!on || !gains) return;
    const notes = { board: [81, 86], lane: [74, 78, 81, 86], arrive: [74, 78, 81, 86, 90], tap: [93], bell: [88, 84], door: [62, 57], horn: [57, 61] }[name]; if (!notes) return;
    notes.forEach((n, i) => { const t = ctx.currentTime + i * 0.09, o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = 440 * 2 ** ((n - 69) / 12); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.09, t + 0.008); g.gain.exponentialRampToValueAtTime(0.0008, t + 0.7); o.connect(g).connect(master); o.start(t); o.stop(t + 0.75); });
  },
  onChange(f) { heard.add(f); return () => heard.delete(f); },
  /** On by default: starts by itself as soon as the browser lets it, unless the visitor turned it off before. */
  auto() { const stop = startWhenAllowed(() => sound.set(true, true)); disarm = () => { disarm = null; stop(); tell(); }; tell(); return () => disarm?.(); },
  /** True while it's waiting for the browser to allow it. */
  get waiting() { return !!disarm && saved() !== 'off'; },
  /** Steps aside for something else with sound, like the trailer, and comes back after it. */
  hold(v) {
    if (v === held) return; held = v; if (!ctx || !on) return;
    if (v) { glide(master.gain, 0, 0.3); setTimeout(() => { if (held) ctx.suspend(); }, 500); } else { ctx.resume(); glide(master.gain, LOUD, 1.5); }
  },
};
if (Ctx) document.addEventListener('visibilitychange', () => { if (ctx) { if (document.hidden) ctx.suspend(); else if (on && !held) ctx.resume(); } });

const ICON = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4z"/><g class="w"><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M19 5a10 10 0 0 1 0 14"/></g><g class="x"><path d="m22 9-6 6"/><path d="m16 9 6 6"/></g></svg>';
/** The button on the 3D pages, which are outside React. */
export function mountSoundButton(before) {
  if (!Ctx) return;
  const b = document.createElement('button'); b.type = 'button'; b.className = 'sound'; b.dataset.sound = ''; b.innerHTML = ICON;
  const show = () => { b.setAttribute('aria-pressed', String(on)); b.setAttribute('aria-label', 'Sound'); b.title = on ? 'Turn sound off' : 'Turn sound on'; };
  b.onclick = () => sound.set(!on); sound.onChange(show); show(); before.before(b); sound.auto();
}
