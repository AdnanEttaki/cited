"""Heavy Acquisition avatar ad, 9:16. Avatar talks (Seedance clips gen/c1..c4.mp4),
proof cuts in on top half while he keeps talking underneath. Captions timed by
character position inside each clip's speech span (no word aligner available)."""
import subprocess, json, os, re
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
PE = '../proof-edit'
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
YEL = (255, 205, 17, 255); WHT = (255, 255, 255, 255); BLK = (17, 17, 17, 255)
os.makedirs('build', exist_ok=True)
LOGO = Image.open(f'{PE}/../logo_icon.png').convert('RGBA').crop((180, 180, 1020, 1020))
PH = 1000  # proof panel height (top). Avatar crop sits below it.

# (text spoken, card shown while this phrase plays or None = full avatar)
SCRIPT = {
 'e1': [("Two hundred eighty-nine buyers asked for machines.", 'n289'),
        ("From ONE website!", 'siteA'),
        ("Let me show you the proof.", None)],
 'e2': [("This is Google Search Console.", 'sc'),
        ("Seven hundred fifty-nine clicks.", 'sc'),
        ("Nineteen thousand impressions. Page one.", 'scpos'),
        ("And buyers message directly.", 'lead'),
        ("\"I'm looking for a five hundred ton excavator.\"", 'lead'),
        ("That lead? Deal closed!", 'closed')],
 'e3': [("Now imagine that every month.", 'imagine'),
        ("Buyers asking for your machines while you're out on the job site.", 'imagine'),
        ("Every buyer you miss is a machine you didn't sell and a rental you didn't book.", 'miss')],
 'e4': [("So we build you the same system.", None),
        ("Live in seven days.", 'offer'),
        ("Ten booked calls in ninety days, or you don't pay.", 'offer'),
        ("Click the button, pick a time, let's go!", 'cta')],
}
NUM = {'three': '3', 'seven hundred fifty-nine': '759', 'nineteen thousand': '19,000', 'Two hundred eighty-nine': '289',
       'five hundred ton': '500-ton', 'Ten': '10', 'ninety': '90', 'seven': '7'}
HL = {'own', 'yours.', 'burned', 'works.', 'three', '3', 'spot', 'below!', 'area.', 'competitor', 'likes.', 'search.', 'stop', 'one', 'month.', 'miss', 'sell', 'book.', 'go!', 'website!', 'one.', 'excavators,', 'google', 'proof.', 'real', '759', '19,000', 'directly.', '289', '500-ton', 'closed', 'system.',
      '10', '90', 'pay.', '7', 'button', 'begging.', 'deal.'}

def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def speech_span(f):
    out = subprocess.run(['ffmpeg', '-i', f, '-af', 'silencedetect=n=-26dB:d=0.25', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    d = dur(f)
    s0 = en[0] if (st and st[0] < 0.05 and en) else 0.05
    s1 = st[-1] if (st and (len(en) < len(st) or en[-1] >= d - 0.06) and st[-1] > s0) else d - 0.1
    return s0, s1

# ---------- graphics ----------
def font(p, s): return ImageFont.truetype(p, s)
def stripes(d, y0, h=24):
    d.rectangle([0, y0, W, y0 + h], fill=BLK)
    for x in range(-2 * h, W + 2 * h, 2 * h):
        d.polygon([(x, y0 + h), (x + h, y0 + h), (x + 2 * h, y0), (x + h, y0)], fill=YEL)
def centered(d, text, f, y, hl=(), maxw=980, lh=1.08):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    for ln in lines:
        ws = ln.split(); wd = [d.textlength(w + ' ', font=f) for w in ws]
        x = (W - (sum(wd) - d.textlength(' ', font=f))) / 2
        for w, k in zip(ws, wd):
            d.text((x, y), w, font=f, fill=YEL if w.strip('.,"“”').lower() in hl else WHT); x += k
        y += int(f.size * lh)
    return y
def lockup(im, d, x0, y0, s):
    im.alpha_composite(LOGO.resize((s, s), Image.LANCZOS), (x0, y0))
    d.text((x0 + s + 12, y0 + int(s * .04)), 'HEAVY', font=font(FB, int(s * .47)), fill=WHT)
    d.text((x0 + s + 13, y0 + int(s * .56)), 'ACQUISITION', font=font(FX, int(s * .2)), fill=YEL)

def panel_bg(name, head, hl):
    im = Image.new('RGBA', (W, PH), BLK); d = ImageDraw.Draw(im); stripes(d, 0)
    centered(d, head, font(FB, 74), 62, hl)
    d.rectangle([0, PH - 6, W, PH], fill=YEL)
    im.save(f'build/pbg_{name}.png'); return f'build/pbg_{name}.png'

def text_panel(name, big, sub, hl_sub=(), stamp=None):
    im = Image.new('RGBA', (W, PH), BLK); d = ImageDraw.Draw(im); stripes(d, 0)
    y = 230 if sub else 330
    bf = font(FB, 230 if len(big) < 6 else 150)
    centered(d, big, bf, y, {big.lower()})
    if sub: centered(d, sub, font(FX, 64), y + int(bf.size * 1.15), hl_sub)
    d.rectangle([0, PH - 6, W, PH], fill=YEL)
    im.save(f'build/p_{name}.png'); return f'build/p_{name}.png'

def media_panel(name, head, hl, src, ss, crop, d_, still=False, zoom=False, stamp=None):
    bg = panel_bg(name, head, hl)
    cw, ch, cx, cy = map(int, crop.split(':'))
    bx, by, bw, bh = 30, 190, 1020, 770
    s = min(bw / cw, bh / ch); w, h = int(cw * s) // 2 * 2, int(ch * s) // 2 * 2
    x, y = bx + (bw - w) // 2, by + (bh - h) // 2
    inp = ['-loop', '1', '-t', str(d_), '-i', bg]
    inp += (['-loop', '1', '-t', str(d_), '-i', src] if still else ['-ss', str(ss), '-t', str(d_), '-i', src])
    if zoom:
        m = (f"[1:v]crop={crop},scale={w*2}:{h*2},zoompan=z='min(1+0.0012*on,1.12)':d=1:"
             f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={w}x{h}:fps=30")
    else:
        m = f'[1:v]crop={crop},scale={w}:{h},fps=30'
    f = m + f',drawbox=x=0:y=0:w=iw:h=ih:color=0xFFCD11:t=5[m];[0:v][m]overlay={x}:{y}'
    if stamp:
        st = Image.new('RGBA', (W, PH), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sf = font(FB, 120); tw = sd.textlength(stamp, font=sf)
        tag = Image.new('RGBA', (int(tw + 90), 190), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.rounded_rectangle([0, 0, tag.width - 1, tag.height - 1], radius=20, fill=YEL)
        td.text((45, 25), stamp, font=sf, fill=BLK); tag = tag.rotate(-7, expand=True, resample=Image.BICUBIC)
        st.alpha_composite(tag, ((W - tag.width) // 2, by + (bh - tag.height) // 2)); st.save(f'build/stamp_{name}.png')
        inp += ['-loop', '1', '-t', str(d_), '-i', f'build/stamp_{name}.png']; f += '[v0];[v0][2:v]overlay=0:0'
    run(['ffmpeg', '-y'] + inp + ['-filter_complex', f + ',format=yuv420p[o]', '-map', '[o]', '-t', str(d_),
         '-r', '30', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', f'build/v_{name}.mp4'])
    return f'build/v_{name}.mp4'

def caption_png(i, text):
    f = font(FB, 78); im = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    words = text.split(); wd = [d.textlength(w + ' ', font=f) for w in words]
    tw = sum(wd) - d.textlength(' ', font=f); x = (W - tw) / 2; y = 60
    d.rounded_rectangle([x - 28, y - 18, x + tw + 28, y + 100], radius=18, fill=(17, 17, 17, 215))
    for w, k in zip(words, wd):
        d.text((x, y), w, font=f, fill=YEL if w.strip('.,"“”').lower() in HL else WHT); x += k
    p = f'build/cap_{i}.png'; im.save(p); return p

# ---------- timeline ----------
HOOK = os.environ.get('HOOK', '')   # '', 'h6' or 'h9': extra 5s hook clip before e1
SCRIPT['h6'] = [("Every week, buyers search for your machines...", 'search'),
                ("and call your competitor instead.", 'rival')]
SCRIPT['h9'] = [("Stop paying agencies for likes.", 'likes'),
                ("Your buyers don't scroll. They search.", 'search')]
VER = os.environ.get('VER', 'v2')   # v3 = new close (f1, f2) instead of e4
SCRIPT['f1'] = [("We built this for our own machinery company first.", 'own'),
                ("Now we build it for yours.", None),
                ("Live in seven days.", 'offer'),
                ("Ten booked calls in ninety days, or you don't pay.", 'offer')]
SCRIPT['f2'] = [("Burned by an agency before?", 'burned'),
                ("That's why you don't pay unless it works.", 'burned'),
                ("On the call, I'll show you who's searching for machines in your area.", 'search'),
                ("Only three companies a month.", 'spots'),
                ("Grab your spot below!", 'cta')]
clips = ([HOOK] if HOOK else []) + ['e1', 'e2', 'e3'] + (['f1', 'f2'] if VER == 'v3' else ['e4'])
t, cards, caps = 0.0, [], []
for c in clips:
    f = f'gen/{c}.mp4'; d = dur(f); s0, s1 = speech_span(f)
    full = ' '.join(p for p, _ in SCRIPT[c]); n = len(full); pos = 0
    for phrase, card in SCRIPT[c]:
        a = t + s0 + (s1 - s0) * pos / n; pos += len(phrase) + 1; b = t + s0 + (s1 - s0) * pos / n
        if card: cards.append([a, b, card])
        disp = phrase
        for k, v in NUM.items(): disp = re.sub(r'\b' + k + r'\b', v, disp, flags=re.I)
        ws = disp.split(); chunk = 3; groups = [ws[i:i + chunk] for i in range(0, len(ws), chunk)]
        L = sum(len(' '.join(g)) for g in groups); q = a
        for g in groups:
            e = q + (b - a) * len(' '.join(g)) / L; caps.append([q, e, ' '.join(g)]); q = e
    t += d
TOTAL = t
# merge consecutive identical cards; extend card to next card start if gap < .4s
merged = []
for a, b, k in cards:
    if merged and merged[-1][2] == k and a - merged[-1][1] < 0.6: merged[-1][1] = b
    else: merged.append([a, b, k])
for i in range(len(merged) - 1):
    if merged[i + 1][0] - merged[i][1] < 0.4: merged[i][1] = merged[i + 1][0]
json.dump({'total': TOTAL, 'cards': merged, 'caps': caps}, open('build/timeline.json', 'w'), indent=1)

# ---------- render card media ----------
SRC = f'{PE}/src'
def search_panel(name, d_):
    """Animated search: query typed into a search bar, then suggestions drop in."""
    FR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'; FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
    q = 'excavator for sale near me'
    sugg = ['excavator for sale near me', 'used excavator for sale', 'excavation company near me', 'mini excavator rental near me']
    bg = Image.open(panel_bg(name, 'Buyers are searching.', {'searching'})).convert('RGBA')
    fq, fs = font(FR, 52), font(FR, 44)
    bx0, by0, bx1, by1 = 40, 230, 1040, 360
    n = int(d_ * 30); t_type = min(2.2, d_ * 0.45)
    proc = subprocess.Popen(['ffmpeg', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{PH}', '-r', '30', '-i', '-',
                             '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', f'build/v_{name}.mp4'],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(n):
        t = i / 30; im = bg.copy(); d = ImageDraw.Draw(im)
        k = min(len(q), int(len(q) * t / t_type)); typed = q[:k]
        open_ = t > t_type + 0.15
        bottom = by1 + (len(sugg) * 110 + 30 if open_ else 0)
        d.rounded_rectangle([bx0, by0, bx1, bottom], radius=55 if not open_ else 40, fill=(255, 255, 255))
        cx, cy = bx0 + 62, (by0 + by1) // 2            # magnifier icon
        d.ellipse([cx - 20, cy - 24, cx + 12, cy + 8], outline=(110, 110, 110), width=5)
        d.line([cx + 8, cy + 4, cx + 24, cy + 20], fill=(110, 110, 110), width=6)
        tx = bx0 + 110; d.text((tx, cy - 28), typed, font=fq, fill=(32, 33, 36))
        if (i // 15) % 2 == 0 and not open_:
            cw = d.textlength(typed, font=fq); d.line([tx + cw + 4, cy - 26, tx + cw + 4, cy + 26], fill=(32, 33, 36), width=3)
        if open_:
            d.line([bx0 + 30, by1, bx1 - 30, by1], fill=(225, 225, 225), width=2)
            shown = min(len(sugg), int((t - t_type - 0.15) / 0.12) + 1)
            for j in range(shown):
                y = by1 + 26 + j * 110; sx = bx0 + 62
                d.ellipse([sx - 16, y + 14, sx + 10, y + 40], outline=(150, 150, 150), width=4)
                d.line([sx + 6, y + 36, sx + 18, y + 48], fill=(150, 150, 150), width=4)
                base, rest = (q, sugg[j][len(q):]) if sugg[j].startswith(q) else ('', sugg[j])
                d.text((tx, y + 6), base, font=fs, fill=(32, 33, 36))
                d.text((tx + d.textlength(base, font=fs), y + 6), rest, font=font(FM, 44), fill=(32, 33, 36))
        proc.stdin.write(im.convert('RGB').tobytes())
    proc.stdin.close(); proc.wait()
    return f'build/v_{name}.mp4'

def imagine_panel(name, d_):
    """Imagine-every-month: counter climbs while inquiry notifications stack in."""
    FR = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
    bg = Image.open(panel_bg(name, 'Imagine. Every month.', {'every', 'month.'})).convert('RGBA')
    notes = [('New inquiry', '30-ton excavator for sale?'), ('Rental request', 'Mini excavator, 3 weeks'),
             ('Quote request', 'Used CAT 320, delivered'), ('New inquiry', 'Dozer + operator, next month')]
    n = int(d_ * 30); proc = subprocess.Popen(['ffmpeg', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{PH}', '-r', '30', '-i', '-',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', f'build/v_{name}.mp4'],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    cf, lf = font(FB, 150), font(FX, 44); tf, bf = font(FS, 38), font(FR, 36)
    for i in range(n):
        t = i / 30; im = bg.copy(); d = ImageDraw.Draw(im)
        p = min(1, t / max(1.2, d_ * 0.7)); val = int(289 * (1 - (1 - p) ** 3))
        txt = f'{val}+'; d.text(((W - d.textlength(txt, font=cf)) / 2, 175), txt, font=cf, fill=YEL)
        lab = 'buyer inquiries'; d.text(((W - d.textlength(lab, font=lf)) / 2, 345), lab, font=lf, fill=WHT)
        shown = min(len(notes), int(t / (d_ / (len(notes) + 0.5))) + 1)
        for j in range(shown):
            age = t - j * d_ / (len(notes) + 0.5); slide = max(0, 1 - age / 0.25)
            y = 440 + (shown - 1 - j) * 104; x = 70 + int(slide * 400)
            if y > PH - 110: continue
            d.rounded_rectangle([x, y, x + 940, y + 90], radius=22, fill=(245, 245, 245))
            d.rounded_rectangle([x + 18, y + 17, x + 74, y + 73], radius=14, fill=YEL)
            d.text((x + 34, y + 20), '!', font=font(FB, 40), fill=BLK)
            d.text((x + 96, y + 8), notes[j][0], font=tf, fill=(17, 17, 17))
            d.text((x + 96, y + 47), notes[j][1], font=bf, fill=(90, 90, 90))
        proc.stdin.write(im.convert('RGB').tobytes())
    proc.stdin.close(); proc.wait(); return f'build/v_{name}.mp4'

def make(k, d_):
    if k == 'imagine': return imagine_panel(k, d_)
    if k == 'own': return media_panel(k, 'Built for our own company first.', {'own'}, f'{SRC}/siteA.mp4', 9.0, '864:714:288:138', d_)
    if k == 'burned': return text_panel(k, 'BURNED?', 'You don’t pay unless it works.', {'don’t', 'pay'})
    if k == 'spots': return text_panel(k, '3 spots', 'per month. That’s it.', {'month.'})
    if k == 'rival': return text_panel(k, 'LOST', 'to your competitor.', {'competitor.'})
    if k == 'likes': return text_panel(k, 'LIKES', 'don’t buy excavators.', {'don’t', 'buy'})
    if k == 'scpos': return media_panel(k, 'Page one of Google.', {'page', 'one'}, f'{SRC}/sc.mp4', 0.4, '651:104:329:66', d_)
    if k == 'miss': return text_panel(k, 'MISSED', 'buyer = machine not sold.', {'not', 'sold.'})
    if k == 'search': return search_panel(k, d_)
    if k == 'siteA': return media_panel(k, 'Real website. Live.', {'real', 'live.'}, f'{SRC}/siteA.mp4', 6.0, '864:714:288:138', d_)
    if k == 'siteB': return media_panel(k, 'Real inspection reports.', {'real'}, f'{SRC}/siteB.mp4', 7.0, '720:565:360:192', d_)
    if k == 'sc': return media_panel(k, 'Found on Google.', {'google.'}, f'{SRC}/sc.mp4', 0.4, '1371:509:329:66', d_)
    if k == 'lead': return media_panel(k, 'Buyers message directly.', {'directly.'}, f'{SRC}/lead_blur.png', 0, '470:280:275:160', d_, still=True, zoom=True)
    if k == 'closed': return media_panel(k, 'Deal closed.', {'closed.'}, f'{SRC}/lead_blur.png', 0, '470:280:275:160', d_, still=True, stamp='DEAL CLOSED')
    if k == 'n289': return text_panel(k, '289+', 'buyer inquiries')
    if k == 'offer': return text_panel(k, '10 calls', 'booked in 90 days, or you don’t pay.', {'90', 'don’t', 'pay.'})
    if k == 'cta': return text_panel(k, 'BOOK', 'tap the button below ↓', {'button'})
cardfiles = []
for i, (a, b, k) in enumerate(merged):
    p = make(k, round(b - a + 0.1, 2))
    if p.endswith('.png'):
        run(['ffmpeg', '-y', '-loop', '1', '-t', str(b - a + 0.1), '-i', p, '-vf', 'format=yuv420p', '-r', '30',
             '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', f'build/v_{k}_{i}.mp4']); p = f'build/v_{k}_{i}.mp4'
    else:
        os.replace(p, f'build/v_{k}_{i}.mp4'); p = f'build/v_{k}_{i}.mp4'
    cardfiles.append((a, b, p))

# frame overlay: stripes + logo for full-avatar mode, end CTA button
fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fr); stripes(d, H - 24)
lockup(fr, d, 40, 50, 70); fr.save('build/frame.png')
btn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(btn)
d.rounded_rectangle([140, 1560, 940, 1720], radius=80, fill=YEL)
bf = font(FB, 66); tx = 'BOOK YOUR CALL'; d.text(((W - d.textlength(tx, font=bf)) / 2, 1600), tx, font=bf, fill=BLK)
btn.save('build/button.png')

# ---------- avatar track ----------
for c in clips:
    run(['ffmpeg', '-y', '-i', f'gen/{c}.mp4', '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-2:LRA=7', '-ar', '48000',
         '-c:a', 'aac', '-b:a', '192k', f'build/n_{c}.mp4'])
open('build/clips.txt', 'w').write(''.join(f"file 'n_{c}.mp4'\n" for c in clips))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', 'build/clips.txt', '-vf', 'scale=1080:1920,fps=30,format=yuv420p',
     '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', 'build/avatar.mp4'])

# ---------- composite ----------
inp = ['-i', 'build/avatar.mp4', '-loop', '1', '-i', 'build/frame.png', '-loop', '1', '-i', 'build/button.png']
split_en = '+'.join(f'between(t,{a:.2f},{b:.2f})' for a, b, _ in cardfiles) or '0'
fl = ['[0:v]split[af][as]',
      # split mode: face crop under the panel (avatar 1080x1920, face ~ y 380-1000)
      f'[as]crop=1080:{H-PH}:0:240[ac]',
      f'[af][1:v]overlay=0:0:enable=\'not({split_en})\'[b0]',
      f'[b0][ac]overlay=0:{PH}:enable=\'{split_en}\'[b1]']
last = 'b1'; idx = 3
for i, (a, b, p) in enumerate(cardfiles):
    inp += ['-itsoffset', f'{a:.3f}', '-i', p]
    fl.append(f'[{last}][{idx}:v]overlay=0:0:enable=\'between(t,{a:.2f},{b:.2f})\'[k{i}]'); last = f'k{i}'; idx += 1
cta_start = [a for a, b, p in cardfiles if 'cta' in p]
cs = cta_start[0] if cta_start else TOTAL - 3
fl.append(f'[{last}][2:v]overlay=0:0:enable=\'gte(t,{cs:.2f})\'[bt]'); last = 'bt'
for i, (a, b, txt) in enumerate(caps):
    p = caption_png(i, txt); inp += ['-loop', '1', '-i', p]
    inside = any(ca <= (a + b) / 2 <= cb for ca, cb, _ in cardfiles)
    y = PH - 120 if inside else 1300
    fl.append(f'[{last}][{idx}:v]overlay=0:{y}:enable=\'between(t,{a:.3f},{b-0.034:.3f})\'[c{i}]'); last = f'c{i}'; idx += 1
fl.append(f'[{last}]format=yuv420p[vout]')
fl.append('[0:a]highpass=f=60,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=7[aout]')
open('build/graph.txt', 'w').write(';\n'.join(fl))
run(['ffmpeg', '-y'] + inp + ['-filter_complex_script', 'build/graph.txt', '-map', '[vout]', '-map', '[aout]',
     '-t', f'{TOTAL:.3f}', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-maxrate', '6M', '-bufsize', '12M', '-c:a', 'aac', '-b:a', '192k',
     '-movflags', '+faststart', f'heavy_acquisition_ad_{VER}{("_" + HOOK) if HOOK else ""}_9x16.mp4'])
print('ok', round(TOTAL, 1), 's', len(cardfiles), 'cards', len(caps), 'captions')
