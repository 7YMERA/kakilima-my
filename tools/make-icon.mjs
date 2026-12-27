// Draws the KakiLima mark (a street with a lane each for buses, motorbikes and bicycles) and cuts every icon file from it.
//   NODE_PATH=$(npm root -g) node tools/make-icon.mjs      then: python tools/make-splash.py
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
// every line runs to one vanishing point, so the lanes read as one road
const VX = 46, VY = -40, B = 54, T = 10, f = (n) => +n.toFixed(2);
const x = (xb, y) => VX + (xb - VX) * (y - VY) / (B - VY);
const quad = (a, b, y0, y1, c) => `<path d="M${f(x(a, y0))} ${y0}L${f(x(b, y0))} ${y0} ${f(x(b, y1))} ${y1} ${f(x(a, y1))} ${y1}z" fill="${c}" stroke="${c}"/>`;
const dashes = [[54, 45.5], [39.5, 32], [26.8, 20.4], [15.9, 10]].map(([a, b]) => quad(9, 13.4, a, b, '#fff')).join('');
const lanes = `<g stroke-width="1.4" stroke-linejoin="round">${dashes}${quad(18.6, 34.4, B, T, '#2f7bf0')}${quad(38, 46.6, B, T, '#ffc20e')}${quad(50.2, 55.4, B, T, '#1fb57f')}</g>`;
const tile = (r, scale = 1) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="t" x2="0" y2="1"><stop stop-color="#39424c"/><stop offset="1" stop-color="#1f252c"/></linearGradient></defs><rect width="64" height="64" rx="${r}" fill="url(#t)"/><g transform="translate(${32 - 33 * scale} ${32 - 32 * scale}) scale(${scale})">${lanes}</g></svg>\n`;
for (const p of ['app/icon.svg', 'public/img/logo.svg']) fs.writeFileSync(p, tile(14));
const out = [['app/apple-icon.png', 180, 0, .96], ['assets/pwa/apple-touch-icon.png', 180, 0, .96], ['assets/pwa/icon-192.png', 192, 14, 1], ['assets/pwa/icon-512.png', 512, 14, 1], ['assets/pwa/icon-maskable-512.png', 512, 0, .8], ['docs/icons/kakilima-1024.png', 1024, 14, 1]];
const b = await chromium.launch(), p = await b.newPage();
for (const [file, n, r, k] of out) { await p.setViewportSize({ width: n, height: n }); await p.setContent(`<style>body{margin:0}svg{display:block;width:${n}px}</style>${tile(r, k)}`); await p.screenshot({ path: file, omitBackground: true }); }
await b.close();
