import { computeLayout } from '../play3d.js';
import { normalizeElements } from '../play3d-elements.js';

/** Three streets to start from: today's, one with another car lane, and mine. Lanes are per side, widths in metres. */
export const PRESETS = {
  federal: {
    cars: 3,
    bus: false,
    moto: false,
    bike: false,
    wall: false,
    walk: 1.75,
    rain: false,
    stops: 0, tunnel: false, zebra: 0, bridge: false, bikepark: false, lrt: false, haze: false
  },
  widen: {
    cars: 4,
    bus: false,
    moto: false,
    bike: false,
    wall: false,
    walk: 1.5,
    rain: false,
    stops: 0, tunnel: false, zebra: 0, bridge: false, bikepark: false, lrt: false, haze: false
  },
  charter: {
    cars: 2,
    bus: true,
    moto: true,
    bike: true,
    wall: true,
    walk: 2.3,
    rain: false,
    stops: 2, tunnel: true, zebra: 2, bridge: true, bikepark: true, lrt: true, haze: false
  }
};

/** A rough model for comparing streets with each other, not a traffic forecast. */
export function evaluateStreet(cfg) {
  const L = computeLayout(cfg);
  const E = normalizeElements(cfg, L);

  // Per-mode people/hour (both directions), grounded in NACTO/ITDP ranges + induced demand saturation
  const carPphDir = L.cars <= 3 ? L.cars * 1250 : 3 * 1250 + 950; // 4th lane suffers diminishing return
  const carPph = Math.round(carPphDir * 2);
  const busPph = L.bus ? 9000 : 900; // Defended 2-3 min headway bus lane vs stuck mixed-lane bus
  const motoPph = L.moto ? 4800 : 1400; // Separated 50 km/h lane vs gutter weaving
  const bikePph = L.bike ? (L.walk >= 2.2 ? 2100 : 1800) : 150;
  const walkPph = Math.round(1100 + Math.max(0, L.walk - 1.5) * 900 + (L.walk >= 2.2 ? 500 : 0));
  let totalPph = carPph + busPph + motoPph + bikePph + walkPph;
  // Street elements (each only counts when its lane exists)
  const motoPphE = motoPph + (E.tunnel ? 1200 : 0);
  const bikePphE = bikePph + (E.bikepark ? 600 : 0);
  const walkPphE = walkPph + (E.bridge ? 400 : 0) + E.zebra * 150;
  const busPphE = busPph + E.stops * 500 + (E.lrt ? 3200 : 0);
  totalPph = carPph + busPphE + motoPphE + bikePphE + walkPphE;

  // 18 km morning bus time door to door (60-90 min today, 75 in the middle; about 40 with a bus lane, a projection)
  let busMin = 75;
  if (L.bus) {
    busMin = (L.wall || L.cars <= 2 ? 40 : 42) + (E.stops ? 0 : 1);
  } else if (L.cars >= 4) {
    busMin = 78; // Induced demand fills widened road & lengthens signal queues
  } else if (L.cars === 1) {
    busMin = 70;
  }

  // Illustrative street-edge noise (6-step noise hierarchy; trees alone cut only ~1-2 dB)
  let noiseDb = 74 + L.cars * 2.5 + (L.bus ? -3.0 : 2.5);
  if (L.wall) noiseDb -= 11.0;
  if (L.bike) noiseDb -= 1.5;
  if (L.walk >= 2.2) noiseDb -= 2.0; // Setback + foliage feel
  noiseDb = Math.round(Math.max(56, Math.min(89, noiseDb)));

  // Shade & 4:30 p.m. Hujan rain comfort (0..100%)
  let shade = 14;
  if (L.walk >= 2.0) shade += 34;
  if (L.walk >= 2.3) shade += 12;
  if (L.walk >= 3.2) shade += 8;
  if (L.bus) shade += 18; // Sheltered island stop canopy
  if (L.bike) shade += 6;
  if (L.wall) shade += 4;
  if (L.overTotal > 0.1) shade -= 18; // Shophouse five-foot way encroached
  if (cfg.rain && !L.bus && L.walk < 2.2) shade -= 10; // Exposed puddle discomfort during Hujan
  shade += (E.lrt ? 3 : 0) + Math.min(2, E.stops) * 3 + (E.bridge ? 2 : 0) + (E.bikepark ? 1 : 0);
  shade = Math.round(Math.max(5, Math.min(98, shade)));

  // Safety grade for pedestrians & motorcyclists (PDRM/MIROS + WHO)
  let score = 20;
  if (L.bus) score += 20;
  if (L.moto) score += 26;
  if (L.bike) score += 14;
  if (L.wall) score += 12;
  if (L.walk >= 2.2) score += 14;
  if (L.cars >= 4) score -= 14;
  if (L.overTotal > 0.1) score -= 12;
  if (E.tunnel) score += 10;
  score += Math.min(3, E.zebra) * 4 + (E.bridge ? 5 : 0) + E.stops * 3;
  const safetyGrade = score >= 82 ? 'A' : score >= 62 ? 'B' : score >= 42 ? 'C' : 'D';

  return {
    layout: L,
    elements: E,
    carPph,
    busPph: busPphE,
    motoPph: motoPphE,
    bikePph: bikePphE,
    walkPph: walkPphE,
    totalPph,
    busMin,
    noiseDb,
    shade,
    safetyGrade
  };
}
