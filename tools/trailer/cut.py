"""Cuts the trailer: python cut.py WORK_FOLDER wide|tall OUT.mp4   (frames from ride.cjs and drive.cjs, words from captions.cjs, raw.wav from audio.py)
30 frames a second, 120 beats a minute: 60 frames to a bar, so every cut is on the beat."""
import subprocess, sys, os
W, SZ, OUT = sys.argv[1:]; HERE = os.path.dirname(os.path.abspath(__file__)); w, h = (1920, 1080) if SZ == 'wide' else (1080, 1920)
GREY = ',eq=saturation=.38:contrast=1.06:brightness=-.05,colorbalance=bs=.05:bm=.03'
film = lambda n: f'{HERE}/../../public/video/{n}-{SZ}.mp4'
# name, frames, source, look, words: (picture, first frame, last frame)
CUT = [('jam', 120, None, GREY, [('ask', 8, 116)]), ('jamseat', 60, None, GREY, [('ask2', 6, 50)]), ('sweep', 120, None, '', [('wel', 14, 92)]), ('home', 120, None, '', [('home', 6, 116)]),
  ('park', 120, (film('carpark'), 3.4, 21.4), '', [('park', 6, 116)]), ('flats', 120, (film('courtyard'), 2.5, 26.6), '', [('flats', 6, 116)]), ('lane', 60, None, '', [('bus', 6, 60)]), ('seat', 60, None, '', [('bus', -20, 56)]),
  ('power', 120, None, '', [('power', 6, 116)]), ('map', 120, None, '', [('slogan', 8, 120)]), ('end', 120, 'card', '', [])]
inp, fc, n, tags = [], [], 0, []
for name, frames, src, look, words in CUT:
    if src == 'card': inp += ['-loop', '1', '-framerate', '30', '-t', '4', '-i', f'{W}/c-end-{SZ}.png']; pre = 'format=yuv420p'
    elif src:
        f, a, b = src; k = (b - a) / (frames / 30); inp += ['-ss', str(a), '-t', str(b - a), '-i', f]
        # a fast-forward: blend the frames it skips, so it glides and doesn't flicker
        pre = f'tmix=frames={max(1, round(k * .6))},setpts=PTS/{k},fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}'
    else: inp += ['-framerate', '30', '-i', f'{W}/f/{name}-{SZ}-%03d.jpg']; pre = f'scale={w}:{h}'
    if name == 'jam': pre = f"scale={w * 2}:{h * 2},zoompan=z='1+.07*on/{frames}':x='(iw-iw/zoom)*.42':y='(ih-ih/zoom)*.62':d=1:s={w}x{h}:fps=30"  # a slow push in
    cur = f'v{n}'; fc.append(f'[{n}]{pre},setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={frames},setpts=PTS-STARTPTS{look},format=yuv420p[{cur}]'); n += 1
    for pic, a, b in words:
        inp += ['-loop', '1', '-framerate', '30', '-t', str(frames / 30), '-i', f'{W}/c-{pic}-{SZ}.png']; t0, t1 = a / 30, b / 30
        fi = f'fade=in:st={t0}:d=0.2:alpha=1,' if a >= 0 else ''; fo = f'fade=out:st={t1 - .17}:d=0.17:alpha=1' if b < frames else 'null'
        fc.append(f'[{n}]format=rgba,{fi}{fo}[w{n}]'); fc.append(f"[{cur}][w{n}]overlay=x=0:y='46*pow(1-clip((t-{t0})/.36,0,1),3)':format=auto:shortest=1,format=yuv420p[o{n}]"); cur = f'o{n}'; n += 1
    tags.append(cur)
# hard cuts on the beat; the end card wipes in from the left, like the yellow line
fc.append(''.join(f'[{t}]' for t in tags[:-1]) + f'concat=n={len(tags) - 1}:v=1[body]')
total = sum(c[1] for c in CUT); s = (total - CUT[-1][1]) / 30
fc.append(f"[body]tpad=stop_mode=clone:stop_duration=4[bp];[{tags[-1]}]setpts=PTS+{s}/TB[cd];[bp][cd]overlay=x='min(0,-w+w*pow(clip((t-{s}+.03)/.36,0,1),.6))':y=0:eof_action=pass:enable='gte(t,{s}-.03)',trim=end_frame={total},fade=in:st=0:d=0.25,format=yuv420p[v]")
probe = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{W}/raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
import json; m = json.loads(probe[probe.rindex('{'):probe.rindex('}') + 1])
fc.append(f"[{n}]loudnorm=I=-14:TP=-1.2:LRA=9:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-i', f'{W}/raw.wav', '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-r', '30', '-t', str(total / 30), '-c:v', 'libx264', '-crf', '23', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
print(OUT, os.path.getsize(OUT) // 1024, 'KB', total / 30, 's')
