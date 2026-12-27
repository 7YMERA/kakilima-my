"""What an iPhone shows while a 3D page added to the home screen opens. Run after tools/make-icon.mjs, from the repo root (needs Pillow)."""
import glob, re
from PIL import Image, ImageDraw, ImageFont
full = Image.open('docs/icons/kakilima-1024.png').convert('RGBA')
font = 'node_modules/@fontsource-variable/overpass/files/overpass-latin-wght-normal.woff2'
def face(size, wght): f = ImageFont.truetype(font, size); f.set_variation_by_axes([wght]); return f
for p in glob.glob('assets/pwa/splash/*.png'):  # what an iPhone shows while a 3D page added to the home screen opens
    w, h = map(int, re.search(r'(\d+)x(\d+)', p).groups()); u = min(w, h); o = Image.new('RGB', (w, h), '#14181d'); d = ImageDraw.Draw(o); n = int(u * .34); q = full.resize((n, n), 1); y = int(h / 2 - u * .32)
    o.paste(q, ((w - n) // 2, y), q); d.text((w / 2, y + n + u * .1), 'KakiLima', font=face(int(u * .1), 800), fill='#ffffff', anchor='mm'); d.text((w / 2, y + n + u * .19), 'Lintas dengan selamat dan tak harapkan nasib', font=face(int(u * .038), 500), fill='#ffc20e', anchor='mm')
    o.quantize(256, dither=0).save(p, optimize=True)
