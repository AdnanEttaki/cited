"""Proof-first video (v3) in 3 formats: 16x9 (VSL), 9x16 (reels/stories), 4x5 (feed).
usage: python3 build2.py 16x9|9x16|4x5"""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont

FMT = sys.argv[1] if len(sys.argv) > 1 else '16x9'
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
YEL = (255, 205, 17, 255); WHT = (255, 255, 255, 255); BLK = (17, 17, 17, 255)

# layout per format: canvas, headline y/size, media box (x,y,w,h), caption y/size, logo y, text max width, big-number scale
L = {
    '9x16': dict(W=1080, H=1920, hy=150, hs=86, box=(0, 560, 1080, 900), cy=1500, cs=52, ly=1730, mw=960, k=1.0),
    '4x5':  dict(W=1080, H=1350, hy=90,  hs=68, box=(60, 330, 960, 640), cy=1010, cs=44, ly=1210, mw=980, k=0.8),
    '16x9': dict(W=1920, H=1080, hy=125, hs=72, box=(260, 245, 1400, 610), cy=880, cs=44, ly=40, mw=1700, k=0.75),
}[FMT]
W, H = L['W'], L['H']
OV, SEG = f'ov3_{FMT}', f'seg3_{FMT}'
os.makedirs(OV, exist_ok=True); os.makedirs(SEG, exist_ok=True)
LOGO = Image.open('../logo_icon.png').convert('RGBA').crop((180, 180, 1020, 1020))

def stripes(d, h=30):
    for y0 in (0, H - h):
        d.rectangle([0, y0, W, y0 + h], fill=BLK)
        for x in range(-2 * h, W + 2 * h, 2 * h):
            d.polygon([(x, y0 + h), (x + h, y0 + h), (x + 2 * h, y0), (x + h, y0)], fill=YEL)

def wrap(d, text, font, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def draw_text(d, text, font, y, hl=None, lh=1.08):
    for ln in wrap(d, text, font, L['mw']):
        words = ln.split(); widths = [d.textlength(w + ' ', font=font) for w in words]
        x = (W - (sum(widths) - d.textlength(' ', font=font))) / 2
        for w, wd in zip(words, widths):
            c = YEL if (hl and w.strip('.,!?:;"“”').lower() in hl) else WHT
            d.text((x, y), w, font=font, fill=c); x += wd
        y += int(font.size * lh)
    return y

def lockup(im, d):
    if FMT == '16x9':  # top-right, small
        s = 64; x0 = W - 330; y0 = L['ly']
    else:
        s = 110 if FMT == '9x16' else 84; x0 = W // 2 - (190 if FMT == '9x16' else 150); y0 = L['ly']
    im.alpha_composite(LOGO.resize((s, s), Image.LANCZOS), (x0, y0))
    d.text((x0 + s + 14, y0 + int(s * .05)), 'HEAVY', font=ImageFont.truetype(FB, int(s * .47)), fill=WHT)
    d.text((x0 + s + 15, y0 + int(s * .56)), 'ACQUISITION', font=ImageFont.truetype(FX, int(s * .2)), fill=YEL)

def overlay(name, head=None, hl=None, cap=None, caphl=None, center=False, hs=None, cs=None, stamp=None):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); stripes(d)
    hf = ImageFont.truetype(FB, hs or L['hs']); cf = ImageFont.truetype(FX, cs or L['cs'])
    if center:  # text-only card, vertically centred block
        hl_lines = len(wrap(d, head, hf, L['mw'])) if head else 0
        cl_lines = len(wrap(d, cap, cf, L['mw'])) if cap else 0
        gap = int(cf.size * .6) if cap else 0
        total = hl_lines * hf.size * 1.08 + gap + cl_lines * cf.size * 1.12
        y = (H - total) / 2 - (hf.size * .12)
        if head: y = draw_text(d, head, hf, y, hl) + gap
        if cap: draw_text(d, cap, cf, y, caphl, lh=1.12)
    else:
        if head: draw_text(d, head, hf, L['hy'], hl)
        if cap: draw_text(d, cap, cf, L['cy'], caphl, lh=1.12)
    if stamp:
        bx, by, bw, bh = L['box']
        sf = ImageFont.truetype(FB, int(110 * L['k']))
        tw = d.textlength(stamp, font=sf); pad = int(40 * L['k'])
        st = Image.new('RGBA', (int(tw + 2 * pad), int(sf.size * 1.5)), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([0, 0, st.width - 1, st.height - 1], radius=18, fill=YEL)
        sd.text((pad, int(sf.size * .2)), stamp, font=sf, fill=BLK)
        st = st.rotate(-6, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(st, (bx + (bw - st.width) // 2, by + (bh - st.height) // 2))
    lockup(im, d)
    im.save(f'{OV}/{name}.png')

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def fit(cw, ch):
    bx, by, bw, bh = L['box']; s = min(bw / cw, bh / ch)
    w, h = int(cw * s) // 2 * 2, int(ch * s) // 2 * 2
    return w, h, bx + (bw - w) // 2, by + (bh - h) // 2

def seg(name, dur, ov, src=None, ss=0, crop=None, still=False, zoom=False):
    inp = ['-f', 'lavfi', '-i', f'color=c=0x111111:s={W}x{H}:d={dur}:r=30']
    if src:
        inp += (['-loop', '1', '-t', str(dur), '-i', src] if still else ['-ss', str(ss), '-t', str(dur), '-i', src])
    inp += ['-loop', '1', '-t', str(dur), '-i', f'{OV}/{ov}.png']
    if src:
        cw, ch, cx, cy = map(int, crop.split(':')); w, h, x, y = fit(cw, ch)
        f = f'[1:v]crop={crop},scale={w}:{h}'
        if zoom:
            f = (f'[1:v]crop={crop},scale={w*2}:{h*2},zoompan=z=\'min(1+0.0010*on,1.10)\':d=1:'
                 f'x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':s={w}x{h}:fps=30')
        f += f',drawbox=x=0:y=0:w=iw:h=ih:color=0xFFCD11:t=4[m];[0:v][m]overlay={x}:{y}[a];[a][2:v]overlay=0:0[v]'
        nxt = '[v]'
    else:
        f = '[0:v][1:v]overlay=0:0[v]'
    f += f';[v]fade=t=in:st=0:d=0.2,fade=t=out:st={dur-0.2}:d=0.2,format=yuv420p[o]'
    run(['ffmpeg', '-y'] + inp + ['-filter_complex', f, '-map', '[o]', '-r', '30', '-c:v', 'libx264',
         '-crf', '17', '-preset', 'fast', '-an', f'{SEG}/{name}.mp4'])


def dimbig(name, big, sub):
    """Translucent block over the media box with a huge number on it."""
    im = Image.open(f'{OV}/{name}.png'); d = ImageDraw.Draw(im)
    bx, by, bw, bh = L['box']
    shade = Image.new('RGBA', (bw, bh), (17, 17, 17, 175)); im.alpha_composite(shade, (bx, by))
    bf = ImageFont.truetype(FB, int(300 * L['k'])); sf = ImageFont.truetype(FX, int(70 * L['k']))
    tw = d.textlength(big, font=bf); y = by + bh // 2 - int(bf.size * .75)
    d.text(((W - tw) / 2, y), big, font=bf, fill=YEL)
    tw2 = d.textlength(sub, font=sf); d.text(((W - tw2) / 2, y + int(bf.size * 1.08)), sub, font=sf, fill=WHT)
    im.save(f'{OV}/{name}.png')

def recap(name):
    """Three proof rows with yellow check badges."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); stripes(d)
    rows = [('759', 'clicks from Google'), ('289+', 'buyer inquiries'), ('Deals', 'closed')]
    k = L['k'] * (1.0 if FMT == '9x16' else 0.9)
    nf, tf = ImageFont.truetype(FB, int(120 * k)), ImageFont.truetype(FX, int(62 * k))
    rh = int(190 * k); total = rh * 3 + int(150 * k); y = (H - total) // 2
    widths = [int(110 * k) + 30 + d.textlength(a + ' ', font=nf) + d.textlength(b, font=tf) for a, b in rows]
    x0 = (W - max(widths)) // 2
    for a, b in rows:
        s = int(110 * k); cy = y + (rh - s) // 2
        d.rounded_rectangle([x0, cy, x0 + s, cy + s], radius=int(20 * k), fill=YEL)
        d.line([(x0 + s * .24, cy + s * .52), (x0 + s * .43, cy + s * .72), (x0 + s * .78, cy + s * .3)], fill=BLK, width=max(6, int(14 * k)), joint='curve')
        x = x0 + s + 30; d.text((x, cy - int(12 * k)), a, font=nf, fill=YEL)
        d.text((x + d.textlength(a + ' ', font=nf), cy + int(36 * k)), b, font=tf, fill=WHT)
        y += rh
    zf = ImageFont.truetype(FB, int(84 * k)); z = 'Zero cold calls.'
    d.text(((W - d.textlength(z, font=zf)) / 2, y + int(30 * k)), z, font=zf, fill=WHT)
    lockup(im, d); im.save(f'{OV}/{name}.png')

# ---- v3 script: numbers first, proof all the way through ----
K = L['k']
overlay('p1', head='One website. Real buyers.', hl={'real', 'buyers.'}, cap='Here’s the proof.', caphl={'proof.'})
dimbig('p1', '289+', 'buyers asked for machines')
overlay('p2', head='Google Search Console.', hl={'google'}, cap='759 clicks · 19,000+ impressions', caphl={'759', '19,000+'})
overlay('p3', head='Average position 5.9.', hl={'5.9.'}, cap='That’s page one of Google.', caphl={'page', 'one'})
overlay('p4', head='The website buyers land on.', hl={'buyers'}, cap='Real machines. Live right now.', caphl={'real'})
overlay('p5', head='Every listing. Full inspection report.', hl={'inspection'}, cap='Specs · photos · downloadable PDF')
overlay('p6', head='Buyers message directly.', hl={'directly.'}, cap='“I’m looking for an excavator 500t”', caphl={'500t”'})
overlay('p7', head='That lead became a deal.', hl={'deal.'}, stamp='DEAL CLOSED')
recap('p8')
overlay('p9', head='Now I build the same system for your excavation business.', hl={'same', 'system', 'excavation'},
        cap='10 booked calls in 90 days, or you don’t pay.', caphl={'10', '90', 'don’t', 'pay.'}, center=True,
        hs=int(80 * (1 if FMT == '9x16' else .9)), cs=int(56 * (1 if FMT == '9x16' else .85)))

VO = 'vo3'
LEAD, PAD = 0.15, 0.4
def vlen(n): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{VO}/{n}.mp3']))
names = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9']
D = {n: round(LEAD + vlen(n) + PAD, 2) for n in names}
D['p9'] += 1.0
seg('p1', D['p1'], 'p1', 'src/siteA.mp4', 6.0, '864:714:288:138')
seg('p2', D['p2'], 'p2', 'src/sc.mp4', 0.4, '1371:509:329:66')
seg('p3', D['p3'], 'p3', 'src/sc.mp4', 0.4, '651:104:329:66')
seg('p4', D['p4'], 'p4', 'src/siteA.mp4', 9.0, '864:714:288:138')
seg('p5', D['p5'], 'p5', 'src/siteB.mp4', 7.0, '720:565:360:192')
seg('p6', D['p6'], 'p6', 'src/lead_blur.png', 0, '470:280:275:160', still=True, zoom=True)
seg('p7', D['p7'], 'p7', 'src/lead_blur.png', 0, '470:280:275:160', still=True)
seg('p8', D['p8'], 'p8'); seg('p9', D['p9'], 'p9')
open(f'list3_{FMT}.txt', 'w').write(''.join(f"file '{SEG}/{n}.mp4'\n" for n in names))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', f'list3_{FMT}.txt', '-c', 'copy', f'{SEG}/silent.mp4'])
ins, fl, t = [], [], 0.0
for i, n in enumerate(names):
    ins += ['-i', f'{VO}/{n}.mp3']; fl.append(f'[{i+1}:a]adelay={int((t+LEAD)*1000)}:all=1[a{i}]'); t += D[n]
fl.append(''.join(f'[a{i}]' for i in range(len(names))) + f'amix=inputs={len(names)}:normalize=0,'
          'highpass=f=70,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=7,apad[out]')
run(['ffmpeg', '-y', '-i', f'{SEG}/silent.mp4'] + ins + ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[out]',
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', str(round(t, 3)), '-movflags', '+faststart', f'proof3_{FMT}.mp4'])
print('ok', FMT, round(t, 1), 's')
