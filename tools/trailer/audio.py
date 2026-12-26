"""Writes the trailer's soundtrack: the site's own tune and instruments (make-audio.py), sped up to 120 beats a minute.
One bar is 2 seconds, so every cut in cut.py lands on a bar. Bars 0 to 2 are the jam, the band comes in at bar 3.
  python tools/trailer/audio.py OUT.wav      (needs numpy and ffmpeg)
"""
import os, subprocess, sys, wave
HERE = os.path.dirname(os.path.abspath(__file__)); WAV = os.path.abspath(sys.argv[1]); sys.argv[1] = os.path.dirname(WAV)
exec(open(os.path.join(HERE, '../make-audio.py')).read().split('# ── the tune')[0].replace('np.random.default_rng(13)', 'np.random.default_rng(5)'))
BEAT = .5; SECS = 38; N = (SECS + 4) * SR; DROP = 6.
at = lambda bar, beat=0.: DROP + (bar * 4 + beat) * BEAT; swing = lambda b: b + (.06 if abs(b % 1 - .5) < .01 else 0)
mus, drum, fx = (np.zeros((2, N)) for _ in range(3)); tt = np.arange(N) / SR
def ramp(*pts): return np.interp(tt, [p[0] for p in pts], [p[1] for p in pts])
def street(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, '../../public/audio', name + '.mp3'), '-f', 's16le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, '<i2') / 32768; x = x[int(.25 * SR):int(24.25 * SR)]; return np.tile(x, 2)[:N] / x.std()

# ── the jam: engines, horns, a drum like a heartbeat, and a string that won't resolve ──
fx += street('street-2026') * ramp((0, 0), (.5, .085), (5, .11), (5.72, .11), (5.76, 0), (N / SR, 0))
for t0, d, f, p, g in ((.9, .14, 415, .5, .11), (1.12, .3, 415, .5, .11), (2.55, .5, 349, -.6, .1), (4, .16, 440, .2, .12), (4.25, .16, 440, .2, .12), (4.5, .9, 370, -.4, .13), (4.9, .7, 466, .6, .1)):
    q = T(d); put(fx, t0, fade(sum(np.sin(2 * np.pi * f * r * q * h) / h for r in (1, 1.26) for h in (1, 2, 3)), .012, .06), g, p)
for i in range(6): put(drum, i, kompang(1, .8), .5); put(drum, i + .28, kompang(1, .5), .34)
for i in range(22): put(mus, i * .25, gambus((50, 57, 50, 58)[i % 4], .3, .3 + i * .018), .24, .3 * (-1) ** i)
put(mus, 0, bass(38, 3, .8), .4); put(mus, 3, bass(39, 2.4, .9), .4)
q = T(1.7); r = rng.standard_normal(len(q)); r = band(r, 500, 7000) * (q / 1.7) ** 2.6; put(fx, 4.02, fade(r, .01, .02), .3)  # a rush of air, then a gap

# ── the band: bars 3 to 18, the site's tune once through each half ──
A = [(38, [57, 61, 64, 66]), (35, [57, 61, 62, 66]), (43, [54, 59, 62, 66]), (45, [55, 59, 62, 64]), (42, [57, 61, 64, 69]), (35, [57, 62, 64, 66]), (40, [55, 59, 62, 66]), (45, [55, 59, 61, 66])]
B = [(43, [59, 62, 66, 69]), (42, [57, 61, 64, 69]), (40, [55, 59, 62, 66]), (38, [54, 57, 61, 64]), (43, [59, 62, 66, 69]), (45, [55, 61, 64, 66])]
for b, (root, ch) in enumerate(A + B):
    for beat, v, d in ((0, .6, 1), (1.5, .45, .5), (3, .4, .5)) if b % 2 == 0 else ((0, .55, 1), (1.5, .4, .5), (2.5, .45, 1)):
        for j, m in enumerate(ch): put(mus, at(b, swing(beat)) + j * .006, keys(m, d * BEAT, v), .19, -.35 + j * .22)
    for beat, m, v in ((0, root, 1), (.75, root, .5), (1.5, root + 7 if root < 43 else root - 5, .7), (2, root, .85), (2.75, root + 12 if root < 40 else root, .5), (3.5, root + 2, .45)): put(mus, at(b, beat), bass(m if m > 34 else m + 12, .42, v), .3)
    for k, i in enumerate((0, 2, 1, 3, 2, 3, 1, 2)): put(mus, at(b, swing(k / 2)), gambus(ch[i] + (12 if k in (3, 5) else 0), .4, .6 if k % 4 else .85), .34, .45)
    for k in range(16): put(drum, at(b, k / 4), shaker(.55 if k % 4 == 2 else .28), .34, -.45)
    for beat, low, v in ((0, 1, 1), (.75, 0, .45), (1, 0, .7), (1.5, 1, .7), (2, 1, .9), (2.5, 0, .45), (2.75, 0, .4), (3, 0, .75), (3.5, 1, .5)) + (((3.25, 0, .4), (3.75, 0, .55)) if b % 2 else ()):
        for p, late in ((-.5, 0), (0, .006), (.5, .011)): put(drum, at(b, beat) + late, kompang(low, v), .2 if low else .36, p)  # three players, never quite together
TUNE = [(0, 0, 78, 1.5), (0, 2, 81, 1), (0, 3, 78, 1), (1, 0, 76, 2.5), (2, 0, 74, 1), (2, 1, 76, 1), (2, 2, 78, 2), (3, 1, 76, 2.5), (4, 0, 81, 1.5), (4, 2, 83, 1), (4, 3, 81, 1), (5, 0, 78, 2.5), (6, 0, 76, 1), (6, 1, 78, 1), (6, 2, 74, 2), (7, 1, 78, 2.5)]
TOP = [(8, 0, 83, 3), (9, 0, 81, 3), (10, 0, 79, 1.5), (10, 2, 78, 1.5), (11, 0, 74, 3), (12, 0, 83, 1.5), (12, 2, 86, 1.5), (13, 0, 85, 3)]
for b, beat, m, d in TUNE + TOP:
    put(mus, at(b, beat), angklung(m, d * BEAT, .9), .62, -.15); put(mus, at(b, beat), angklung(m - (4 if m % 12 in (1, 9) else 5), d * BEAT, .5), .4, .3)
for b in range(0, 14, 2): put(mus, at(b), bonang(ch[0] + 24 if b % 4 else 86, .8), .2, .4)  # a gong-chime on every new shot
for j, m in enumerate((86, 90, 93, 98)): put(mus, at(0) + j * .07, bonang(m, .7), .16, -.4 + j * .25)
# the ending: one big D chord on the title card, and let it ring
for m in (38, 50): put(mus, at(14), bass(m, 2.6, .9), .45)
for j, m in enumerate((54, 57, 61, 64, 66, 69)): put(mus, at(14) + j * .022, keys(m, 3, .75), .3, -.5 + j * .2)
for j, m in enumerate((74, 78, 81, 86, 90)): put(mus, at(14) + j * .11, bonang(m, .8), .2, -.4 + j * .2)
put(mus, at(14), angklung(86, 1.6, .9), .3, -.2); put(mus, at(14), angklung(81, 1.6, .7), .24, .25)
for p in (-.5, 0, .5): put(drum, at(14), kompang(1, 1), .3, p)
for beat, v in ((0, .9), (.5, .5), (.75, .5), (1, .8)): put(drum, at(15, beat), kompang(beat < .9 and beat > 0, v) if beat < 1 else kompang(1, 1), .3, .1)
# the better street under it: birds by day, crickets at the end, and the bus card reader
fx += street('street-2036') * ramp((0, 0), (6, 0), (6.5, .012), (26, .012), (29, 0), (N / SR, 0)) + street('street-night') * ramp((0, 0), (27, 0), (30, .014), (38, .012), (N / SR, .012))
for k in (0, .1): q = T(.16); put(fx, at(9, 0) + k, fade(np.sin(2 * np.pi * 1760 * q), .004, .05), .05, .3)

mix = room(np.stack([band(c, 40, 12000) for c in mus]), 1.9, .2) + room(drum, 1.1, .16) + fx
mix = np.tanh(mix[:, :SECS * SR] / np.abs(mix).max() * 1.9)
t = tt[:SECS * SR]; mix *= np.minimum(1, t / .05) * np.clip((SECS - .05 - t) / 1.3, 0, 1); raw = (mix.T / np.abs(mix).max() * .9 * 32767).astype('<i2').tobytes()
with wave.open(WAV, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(raw)
print('wrote', WAV)
