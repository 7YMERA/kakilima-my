"""Cuts every icon file from the two renders of blender/scripts/icon.py.
  python blender/scripts/icon_files.py <city 1024.png> <city-small 512.png>      (needs Pillow, run from the repo root)"""
import glob, re, sys
from PIL import Image, ImageDraw, ImageFont
full, small = (Image.open(p).convert('RGB') for p in sys.argv[1:3])
def rounded(m, n, r=.22):
    k = Image.new('L', (n * 4, n * 4), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, n * 4 - 1, n * 4 - 1), int(n * 4 * r), fill=255)
    m = m.resize((n, n), 1).convert('RGBA'); m.putalpha(k.resize((n, n), 1)); return m
small.save('docs/icons/kakilima-small-512.png', optimize=True); full.save('docs/icons/kakilima-1024.png', optimize=True)
rounded(small, 96).save('app/icon.png', optimize=True)          # browser tab
full.resize((180, 180), 1).save('app/apple-icon.png', optimize=True)  # iPhone home screen, which rounds it itself
rounded(small, 128).save('public/img/logo.webp', quality=90, method=6)  # beside the name in the header
for n in (192, 512): rounded(full, n).save(f'assets/pwa/icon-{n}.png', optimize=True)
full.resize((512, 512), 1).save('assets/pwa/icon-maskable-512.png', optimize=True)
full.resize((180, 180), 1).save('assets/pwa/apple-touch-icon.png', optimize=True)
font = 'node_modules/@fontsource-variable/overpass/files/overpass-latin-wght-normal.woff2'
def face(size, wght): f = ImageFont.truetype(font, size); f.set_variation_by_axes([wght]); return f
for p in glob.glob('assets/pwa/splash/*.png'):  # what an iPhone shows while a 3D page added to the home screen opens
    w, h = map(int, re.search(r'(\d+)x(\d+)', p).groups()); u = min(w, h); o = Image.new('RGB', (w, h), '#14181d'); d = ImageDraw.Draw(o); n = int(u * .34); q = rounded(full, n); y = int(h / 2 - u * .32)
    o.paste(q, ((w - n) // 2, y), q); d.text((w / 2, y + n + u * .1), 'KakiLima', font=face(int(u * .1), 800), fill='#ffffff', anchor='mm'); d.text((w / 2, y + n + u * .19), 'Lintas dengan selamat dan tak harapkan nasib', font=face(int(u * .038), 500), fill='#ffc20e', anchor='mm')
    o.quantize(256, dither=0).save(p, optimize=True)
