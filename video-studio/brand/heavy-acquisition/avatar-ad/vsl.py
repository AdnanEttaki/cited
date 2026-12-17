"""Heavy Acquisition VSL, 16:9 for the landing page (~2 min).
Avatar on the right (or centred when nothing else is on screen), proof / offer cards on the left.
Reuses the graphics + card builders from edit2.py."""
import os, re, json, subprocess
SRC_TXT = open('edit2.py').read()
exec(SRC_TXT[:SRC_TXT.index('# ---------- timeline')])          # helpers, fonts, panels, SCRIPT/NUM/HL
exec(SRC_TXT[SRC_TXT.index('# ---------- render card media ----------'):SRC_TXT.index('cardfiles = []')]
     .split('# ---------- render card media ----------')[1])      # search/imagine panels + make()

VW, VH = 1920, 1080
CARD_W, CARD_H = 1166, 1080            # 1080x1000 card scaled into the left area
LEFT_W = 1312; AV_W = 608              # avatar panel 608x1080 at x=1312

SCRIPT.update({
 'h6': [("Every week, buyers search for your machines...", 'search'),
        ("and call your competitor instead.", 'rival')],
 'm1': [("Here's how it works.", None),
        ("One: we put you on Google, right where buyers already search.", 'step1'),
        ("Two: a page built to turn clicks into calls.", 'step2'),
        ("Three: a calendar that books them, with instant reminders.", 'step3'),
        ("That's the Buyer Search System.", 'system')],
 'f1': [("We built this for our own machinery company first.", 'own'),
        ("Now we build it for yours.", None),
        ("Live in seven days.", 'offer'),
        ("Ten booked calls in ninety days, or you don't pay.", 'offer')],
 'f2': [("Burned by an agency before?", 'burned'),
        ("That's why you don't pay unless it works.", 'burned'),
        ("On the call, I'll show you who's searching for machines in your area.", 'search'),
        ("Only three companies a month.", 'spots'),
        ("Grab your spot below!", 'cta')],
})
HL |= {'one:', 'two:', '3:', 'google,', 'calls.', 'books', 'buyer', 'search', 'system.', 'own', 'yours.', 'works.', 'spot', 'below!'}
clips = ['e1', 'e2', 'h6', 'e3', 'm1', 'f1', 'f2']

STEPS = [('1', 'Get found on Google', 'right where buyers already search'),
         ('2', 'A page that converts', 'built to turn clicks into calls'),
         ('3', 'A calendar that books', 'with instant reminders')]
def method_panel(name, upto, final=False):
    im = Image.new('RGBA', (W, PH), BLK); d = ImageDraw.Draw(im); stripes(d, 0)
    centered(d, 'The Buyer Search System' if final else 'How it works', font(FB, 74), 62,
             {'buyer', 'search', 'system'} if final else {'works'})
    for i, (n, t, s) in enumerate(STEPS):
        y = 230 + i * 240; on = final or i <= upto; cur = (i == upto and not final)
        col = YEL if on else (70, 70, 70, 255)
        d.rounded_rectangle([70, y, 210, y + 140], radius=26, fill=col)
        d.text((140 - d.textlength(n, font=font(FB, 96)) / 2, y + 12), n, font=font(FB, 96), fill=BLK)
        d.text((250, y + 10), t, font=font(FB, 62), fill=WHT if on else (90, 90, 90, 255))
        d.text((252, y + 86), s, font=font(FX, 40), fill=YEL if cur or final else ((170, 170, 170, 255) if on else (70, 70, 70, 255)))
    d.rectangle([0, PH - 6, W, PH], fill=YEL)
    p = f'build/p_{name}.png'; im.save(p); return p

_make = make
def make(k, d_):
    if k in ('step1', 'step2', 'step3'): return method_panel(k, int(k[-1]) - 1)
    if k == 'system': return method_panel(k, 2, final=True)
    return _make(k, d_)

# ---------- timeline ----------
t, cards, caps = 0.0, [], []
for c in clips:
    f = f'gen/{c}.mp4'; d = dur(f); s0, s1 = speech_span(f)
    full = ' '.join(p for p, _ in SCRIPT[c]); n = len(full); pos = 0
    for phrase, card in SCRIPT[c]:
        a = t + s0 + (s1 - s0) * pos / n; pos += len(phrase) + 1; b = t + s0 + (s1 - s0) * pos / n
        if card: cards.append([a, b, card])
        disp = phrase
        for k, v in NUM.items(): disp = re.sub(r'\b' + k + r'\b', v, disp, flags=re.I)
        ws = disp.split(); groups = [ws[i:i + 3] for i in range(0, len(ws), 3)]
        L = sum(len(' '.join(g)) for g in groups); q = a
        for g in groups:
            e = q + (b - a) * len(' '.join(g)) / L; caps.append([q, e, ' '.join(g)]); q = e
    t += d
TOTAL = t
merged = []
for a, b, k in cards:
    if merged and merged[-1][2] == k and a - merged[-1][1] < 0.6: merged[-1][1] = b
    else: merged.append([a, b, k])
for i in range(len(merged) - 1):
    if merged[i + 1][0] - merged[i][1] < 0.4: merged[i][1] = merged[i + 1][0]
json.dump({'total': TOTAL, 'cards': merged, 'caps': caps}, open('build/timeline_vsl.json', 'w'), indent=1)

cardfiles = []
for i, (a, b, k) in enumerate(merged):
    p = make(k, round(b - a + 0.1, 2)); out = f'build/v_{k}_{i}.mp4'
    if p.endswith('.png'):
        run(['ffmpeg', '-y', '-loop', '1', '-t', str(b - a + 0.1), '-i', p, '-vf', 'format=yuv420p', '-r', '30',
             '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', out])
    else: os.replace(p, out)
    cardfiles.append((a, b, out))

# ---------- static overlays (16:9) ----------
fr = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
for y0 in (0, VH - 24):
    d.rectangle([0, y0, VW, y0 + 24], fill=BLK)
    for x in range(-48, VW + 48, 48): d.polygon([(x, y0 + 24), (x + 24, y0 + 24), (x + 48, y0), (x + 24, y0)], fill=YEL)
fr.save('build/vframe.png')
lg = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); dl = ImageDraw.Draw(lg)
lg.alpha_composite(LOGO.resize((80, 80), Image.LANCZOS), (50, 60))
dl.text((144, 62), 'HEAVY', font=font(FB, 38), fill=WHT); dl.text((145, 106), 'ACQUISITION', font=font(FX, 16), fill=YEL)
lg.save('build/vlogo.png')
btn = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(btn)
d.rounded_rectangle([1340, 900, 1890, 1030], radius=65, fill=YEL)
bf = font(FB, 50); tx = 'BOOK YOUR CALL ↓'; d.text((1615 - d.textlength(tx, font=bf) / 2, 935), tx, font=bf, fill=BLK)
btn.save('build/vbutton.png')

def vcap(i, text, size, maxw):
    f = font(FB, size); im = Image.new('RGBA', (VW, size * 2 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    words = text.split(); wd = [d.textlength(w + ' ', font=f) for w in words]
    tw = sum(wd) - d.textlength(' ', font=f)
    while tw > maxw and size > 34:
        size -= 4; f = font(FB, size); wd = [d.textlength(w + ' ', font=f) for w in words]; tw = sum(wd) - d.textlength(' ', font=f)
    x = (VW - tw) / 2; y = 20
    d.rounded_rectangle([x - 22, y - 12, x + tw + 22, y + size * 1.25], radius=16, fill=(17, 17, 17, 220))
    for w, k in zip(words, wd):
        d.text((x, y), w, font=f, fill=YEL if w.strip('.,"“”').lower() in HL else WHT); x += k
    p = f'build/vcap_{i}.png'; im.save(p); return p, im.height

# ---------- avatar track ----------
for c in clips:
    run(['ffmpeg', '-y', '-i', f'gen/{c}.mp4', '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-2:LRA=7', '-ar', '48000',
         '-c:a', 'aac', '-b:a', '192k', f'build/n_{c}.mp4'])
open('build/vclips.txt', 'w').write(''.join(f"file 'n_{c}.mp4'\n" for c in clips))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', 'build/vclips.txt', '-vf', 'fps=30,format=yuv420p',
     '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', 'build/vavatar.mp4'])

# ---------- composite ----------
on = '+'.join(f'between(t,{a:.2f},{b:.2f})' for a, b, _ in cardfiles) or '0'
inp = ['-i', 'build/vavatar.mp4', '-loop', '1', '-i', 'build/vframe.png', '-loop', '1', '-i', 'build/vbutton.png', '-loop', '1', '-i', 'build/vlogo.png']
fl = ['[0:v]split=3[bgs][avc][avs]',
      f'[bgs]scale={VW}:-2,crop={VW}:{VH},boxblur=30:3,eq=brightness=-0.35[bg]',
      f'[avc]scale={AV_W}:{VH}[a1]', f'[avs]scale={AV_W}:{VH}[a2]',
      f'[bg][a1]overlay={(VW - AV_W) // 2}:0:enable=\'not({on})\'[b0]',
      f'[b0][a2]overlay={LEFT_W}:0:enable=\'{on}\'[b1]',
      f'[b1]drawbox=x=0:y=0:w={LEFT_W}:h={VH}:color=0x111111:t=fill:enable=\'{on}\'[b2]',
      f'[b2][1:v]overlay=0:0[b3]', f'[b3][3:v]overlay=0:0:enable=\'not({on})\'[b4]']
last = 'b4'; idx = 4
for i, (a, b, p) in enumerate(cardfiles):
    inp += ['-itsoffset', f'{a:.3f}', '-i', p]
    fl.append(f'[{idx}:v]scale={CARD_W}:{CARD_H}[cs{i}]')
    fl.append(f'[{last}][cs{i}]overlay={(LEFT_W - CARD_W) // 2}:0:enable=\'between(t,{a:.2f},{b:.2f})\'[k{i}]'); last = f'k{i}'; idx += 1
cta = [a for a, b, p in cardfiles if 'cta' in p]
fl.append(f'[{last}][2:v]overlay=0:0:enable=\'gte(t,{(cta[0] if cta else TOTAL - 3):.2f})\'[bt]'); last = 'bt'
for i, (a, b, txt) in enumerate(caps):
    inside = any(ca <= (a + b) / 2 <= cb for ca, cb, _ in cardfiles)
    if inside:   # caption sits on the avatar panel
        p, hgt = vcap(i, txt, 50, AV_W - 70); x = LEFT_W + AV_W // 2 - VW // 2; y = 780
    else:
        p, hgt = vcap(i, txt, 66, 1200); x = 0; y = 860
    inp += ['-loop', '1', '-i', p]
    fl.append(f'[{last}][{idx}:v]overlay={x}:{y}:enable=\'between(t,{a:.3f},{b - 0.034:.3f})\'[c{i}]'); last = f'c{i}'; idx += 1
fl.append(f'[{last}]format=yuv420p[vout]')
fl.append('[0:a]highpass=f=60,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=7[aout]')
open('build/vgraph.txt', 'w').write(';\n'.join(fl))
run(['ffmpeg', '-y'] + inp + ['-filter_complex_script', 'build/vgraph.txt', '-map', '[vout]', '-map', '[aout]',
     '-t', f'{TOTAL:.3f}', '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-maxrate', '8M', '-bufsize', '16M',
     '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'heavy_acquisition_vsl_16x9.mp4'])
print('ok', round(TOTAL, 1), 's', len(cardfiles), 'cards', len(caps), 'captions')
