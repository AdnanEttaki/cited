"""Animated 16:9 Swiss VSL from the storyboard (build.py) + one full ElevenLabs VO (audio/vo_lina_full.mp3).
Scene timing comes from forced alignment (audio/align.json): each storyboard frame starts when its VO line starts.
Steps:  python3 video.py html   -> video.html + timeline.json
        node render_video.mjs [--preview t1,t2] -> build/ch_video.mp4
        python3 video.py mix    -> out/ch_vsl_16x9.mp4
"""
import json, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
studio = os.path.abspath(os.path.join(here, "..", ".."))
build = os.path.join(studio, "build")
ns = {"__file__": os.path.join(here, "build.py")}
exec(open(os.path.join(here, "build.py")).read(), ns)
frames, CHAPTERS, K, O = ns["frames"], ns["CHAPTERS"], ns["K"], ns["O"]
BASE_CSS = ns["CSS"].replace("{{", "{").replace("}}", "}")
BASE_CSS = re.sub(r"body\{[^}]*\}", "", BASE_CSS, count=1)
LINES = json.load(open(os.path.join(here, "vo_lines.json")))
VO = os.path.join(here, "audio", "vo_lina_full.mp3")
assert len(LINES) == len(frames), (len(LINES), len(frames))

ANIM_CSS = """
body{width:1920px;height:1080px;margin:0;background:#ECE6DA;overflow:hidden}
#stage{width:960px;height:540px;zoom:2;position:relative;overflow:hidden;background:#ECE6DA}
#stage .fr{position:absolute;inset:0;opacity:0}
#stage .fr.on{opacity:1}
.fr *{animation-fill-mode:both;animation-play-state:paused}
.fr .vis{animation:push var(--dur) linear both}
@keyframes push{from{scale:1}to{scale:1.04}}
@keyframes fadeIn{from{opacity:0;translate:0 -8px}}
@keyframes fadeUp{from{opacity:0;translate:0 22px}}
@keyframes pop{from{scale:0;opacity:0}}
@keyframes phIn{from{translate:0 120px;opacity:0;scale:.92}}
@keyframes barIn{from{translate:-115% 0}}
@keyframes numIn{from{translate:0 80px;opacity:0}}
@keyframes stamp{from{scale:2.8;opacity:0}}
@keyframes keyIn{from{translate:0 -60px;opacity:0}}
@keyframes grow{from{scale:1 0}}
@keyframes bob{from{rotate:-.8deg}to{rotate:.8deg}}
@keyframes wig{from{rotate:-2.5deg}to{rotate:2.5deg}}
@keyframes sway{to{translate:8px 0}}
@keyframes drift{to{translate:-26px 0}}
@keyframes beat{0%,100%{scale:1}15%{scale:1.14}30%{scale:1}}
@keyframes kb{from{scale:1.12;translate:2% 0}to{scale:1;translate:-1% 0}}
@keyframes slideL{from{translate:120px 0;opacity:0}}
@keyframes msgIn{from{opacity:0;translate:0 14px;scale:.85}}
@keyframes shake{0%,100%{translate:0 0}15%{translate:-6px 3px}30%{translate:5px -4px}45%{translate:-4px 2px}60%{translate:3px -2px}80%{translate:-2px 1px}}
@keyframes conf{from{translate:0 0;rotate:0deg;opacity:1}75%{opacity:1}to{translate:var(--x) var(--y);rotate:var(--r);opacity:0}}
@keyframes ripple{from{scale:.2;opacity:.9}to{scale:9;opacity:0}}
@keyframes blink{50%{opacity:0}}
@keyframes typeW{from{clip-path:inset(0 100% 0 0)}}
.num{animation:numIn .9s cubic-bezier(.2,.8,.2,1) calc(0ms - var(--pre)) both,drift 5s linear calc(900ms - var(--pre)) infinite alternate none}
header{animation:fadeIn .5s ease calc(0ms - var(--pre)) both}
.row{animation:barIn .7s cubic-bezier(.2,.9,.3,1.12) calc(var(--k,0)*110ms + 120ms - var(--pre)) both,sway 2.6s ease-in-out calc(1000ms + var(--k,0)*90ms - var(--pre)) infinite alternate none}
.lbl{animation:fadeIn .4s ease calc(var(--k,0)*150ms - var(--pre)) both}
.card{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*220ms + 60ms - var(--pre)) both,bob 2.4s ease-in-out calc(900ms - var(--pre)) infinite alternate none}
.tag{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(var(--k,0)*220ms + 750ms - var(--pre)) both,wig 1.5s ease-in-out calc(1200ms - var(--pre)) infinite alternate none}
.badge{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(500ms - var(--pre)) both,beat .9s ease-in-out calc(1000ms - var(--pre)) infinite none}
.stamp{animation:stamp .32s cubic-bezier(.5,0,.8,.5) calc(650ms - var(--pre)) both}
.vis.shake{animation:push var(--dur) linear both,shake .45s linear calc(960ms - var(--pre)) both}
.col{transform-origin:bottom;animation:grow .6s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*110ms + 100ms - var(--pre)) both}
.key{animation:keyIn .6s cubic-bezier(.2,.9,.3,1.2) calc(60ms - var(--pre)) both}
.hy{animation:phIn .75s cubic-bezier(.2,.9,.3,1.1) calc(40ms - var(--pre)) both}
.hy .nt{animation:msgIn .35s cubic-bezier(.2,.9,.3,1.3) calc(650ms + var(--i,0)*550ms - var(--pre)) both}
.cw{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(40ms - var(--pre)) both}
.cw .cm{animation:msgIn .35s cubic-bezier(.2,.9,.3,1.3) calc(500ms + var(--i,0)*650ms - var(--pre)) both}
.srch{animation:phIn .6s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*280ms + 60ms - var(--pre)) both}
.srch > span{display:inline-block;animation:typeW .7s steps(18) calc(var(--k,0)*280ms + 450ms - var(--pre)) both}
.srch .cur{animation:blink .8s steps(1) calc(0ms - var(--pre)) infinite none}
.qm{animation:pop .5s cubic-bezier(.2,.9,.3,1.6) calc(500ms - var(--pre)) both,beat 1.1s ease-in-out calc(1100ms - var(--pre)) infinite none}
.arrow{animation:slideL .5s ease calc(450ms - var(--pre)) both}
.stars{animation:pop .5s cubic-bezier(.2,.9,.3,1.6) calc(700ms - var(--pre)) both}
.photo{animation:fadeIn .6s ease calc(0ms - var(--pre)) both}
.photo .pimg{animation:kb var(--dur) linear calc(0ms - var(--pre)) both}
.hero{animation:fadeUp .7s cubic-bezier(.2,.9,.3,1.1) calc(250ms - var(--pre)) both}
.sub{animation:fadeUp .6s ease calc(500ms - var(--pre)) both}
.lap,.mph{animation:phIn .8s cubic-bezier(.2,.9,.3,1.1) calc(60ms - var(--pre)) both}
.mph{animation-delay:calc(350ms - var(--pre))}
.botb{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(1100ms - var(--pre)) both}
.slot{animation:phIn .6s cubic-bezier(.2,.9,.3,1.2) calc(var(--k,0)*150ms + 100ms - var(--pre)) both}
.map{animation:fadeIn .6s ease calc(300ms - var(--pre)) both}
.pin{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(var(--k,0)*160ms + 900ms - var(--pre)) both}
.me{animation:slideL .8s cubic-bezier(.2,.9,.3,1.1) calc(300ms - var(--pre)) both}
.cf{position:absolute;left:50%;top:45%;width:9px;height:14px;border-radius:2px;background:var(--c);z-index:6;animation:conf 1.3s cubic-bezier(.15,.7,.4,1) calc(var(--cd) - var(--pre)) both}
.cap{z-index:5}
.w{display:inline-block;animation:wordIn .26s cubic-bezier(.2,.9,.3,1.3) var(--wd) both}
@keyframes wordIn{from{opacity:0;translate:0 16px;scale:.6}}
.cap .hl,.cap .hlo{background:linear-gradient(var(--hb),var(--hb)) no-repeat 0 0/0% 100%;color:#1B1B1B;animation:wipe var(--wl,.3s) linear var(--wd) both}
.cap .hl{--hb:#1B1B1B}.cap .hlo{--hb:#D8541E}
@keyframes wipe{to{background-size:100% 100%;color:#fff}}
.scrub .knob{animation:slideK .6s cubic-bezier(.3,.9,.3,1) both}
@keyframes slideK{from{left:var(--from)}}
.scrub .prog{animation:slideP .6s cubic-bezier(.3,.9,.3,1) both}
@keyframes slideP{from{width:var(--pfrom)}}
.aidis{position:absolute;right:40px;top:12px;font:600 9px Inter;color:#8a8273;letter-spacing:.06em}
"""


def line_spans():
    al = json.load(open(os.path.join(here, "audio", "align.json")))
    ch = al["characters"]
    text = "".join(c["text"] for c in ch)
    norm = lambda s: re.sub(r"\s+", " ", s.replace("289", "zweihundertneunundachtzig").replace("in 90 Tagen", "in neunzig Tagen")
                            .replace("gratis 15-Minuten", "gratis Fünfzehn-Minuten")).strip()
    flat = re.sub(r"\s", " ", text)
    pos, out = 0, []
    for ln in LINES:
        key = norm(ln)[:18]
        i = flat.find(key, pos)
        assert i >= 0, key
        j = i + len(norm(ln))
        words, cur, s = [], "", None
        for c in ch[i:j]:
            if c["text"].isspace():
                if cur: words.append(s)
                cur = ""
            else:
                if not cur: s = c["start"]
                cur += c["text"]
        if cur: words.append(s)
        out.append(dict(start=ch[i]["start"], end=ch[min(j, len(ch)) - 1]["end"], words=words))
        pos = j
    return out


def caption_html(cap, wtimes, t0):
    parts, pos = [], 0
    for m in re.finditer(r'<span class="(hl|hlo)">(.*?)</span>', cap):
        if m.start() > pos: parts.append((cap[pos:m.start()], None))
        parts.append((m.group(2), m.group(1))); pos = m.end()
    if pos < len(cap): parts.append((cap[pos:], None))
    toks = [w for txt, _ in parts for w in txt.split()]
    n, nv = len(toks), len(wtimes)
    delay = [max(0.0, wtimes[min(nv - 1, round(k * nv / n))] - t0) for k in range(n)]
    html, k = [], 0
    for txt, cls in parts:
        ws = txt.split()
        if not ws: continue
        inner = " ".join(f'<span class="w" style="--wd:{int(delay[k + j] * 1000)}ms">{w}</span>' for j, w in enumerate(ws))
        if cls:
            span = max(0.3, delay[k + len(ws) - 1] - delay[k] + 0.3)
            inner = f'<span class="{cls}" style="--wd:{int(delay[k] * 1000)}ms;--wl:{int(span * 1000)}ms">{inner}</span>'
        html.append(inner); k += len(ws)
    return " ".join(html)


def confetti(n=30, seed=3, delay=650):
    import random
    r = random.Random(seed); cols = ["#D8541E", "#1E9E95", "#D9257E", "#F2A33A", "#1B1B1B"]
    return "".join(f'<i class="cf" style="--c:{r.choice(cols)};--x:{r.uniform(-420, 420):.0f}px;--y:{r.uniform(-300, 120):.0f}px;'
                   f'--r:{r.uniform(-540, 540):.0f}deg;--cd:{delay + r.randint(0, 120)}ms"></i>' for _ in range(n))


def index_classes(vis):
    for cls in ("row", "slot", "col", "tag", "card", "lbl", "srch", "pin"):
        n = [0]
        def sub(m):
            n[0] += 1
            return m.group(0).replace('style="', f'style="--k:{n[0] - 1};', 1)
        vis = re.sub(rf'<div class="{cls}[^"]*" style="', sub, vis)
    return vis


def sfx_for(vis, i):
    s = [] if i == 0 else [(-0.1, "whoosh", -17)]
    if "stamp" in vis: s.append((0.65, "boom", -10))
    if 'class="hy' in vis: s += [(0.65 + k * 0.55, "ding", -15) for k in range(vis.count('class="nt'))]
    if 'class="cw' in vis: s += [(0.5 + k * 0.65, "pop", -15) for k in range(vis.count('class="cm'))]
    if 'class="row' in vis: s += [(0.12 + k * 0.11, "pop", -17) for k in range(min(6, vis.count('class="row')))]
    if 'class="srch' in vis: s += [(0.45 + k * 0.28, "click", -12) for k in range(vis.count('class="srch'))]
    if 'class="qm' in vis: s.append((0.5, "pop", -12))
    if i == 0: s += [(0.0, "boom", -9), (0.25, "riser", -20)]
    return s


def cmd_html():
    spans = line_spans()
    total = spans[-1]["end"] + 2.0
    t0s = [0.0] + [max(0.0, sp["start"] - 0.18) for sp in spans[1:]]
    N = len(frames)
    secs, sfx = [], []
    for i, f in enumerate(frames):
        t0 = t0s[i]; t1 = t0s[i + 1] if i + 1 < N else total; dur = t1 - t0
        prog = 40 + (i / (N - 1)) * 880; prev = 40 + (max(0, i - 1) / (N - 1)) * 880
        chaps = "".join(f'<span class="{"on" if j == f["ch"] else "done" if j < f["ch"] else ""}">{c}</span>' for j, c in enumerate(CHAPTERS))
        note = f'<small class="l">{f["note"]}</small>' if f["note"] else ""
        vis = index_classes(f["vis"])
        vcls = "vis shake" if "stamp" in vis else "vis"
        if "stamp" in vis: vis += confetti(34, 5 + i, 650)
        pre = 0
        secs.append(f'''<section class="fr" data-t0="{t0:.3f}" style="--dur:{dur:.2f}s;--pre:{pre}ms">
<div class="num">{f["num"]}</div>
<header><div class="rule"></div><span>{f["label"]}</span><em>{"" if re.fullmatch(r"[0-9]:[0-9][0-9]", f["right"]) else f["right"]}</em></header>
<div class="{vcls}">{vis}</div>
<div class="cap">{caption_html(f["cap"], spans[i]["words"], t0)}</div>
<div class="scrub"><div class="line"></div><div class="prog" style="width:{prog - 40}px;--pfrom:{prev - 40}px"></div><div class="knob" style="left:{prog - 8}px;--from:{prev - 8}px"></div>
<div class="chs">{chaps}</div>{note}<small class="r">KI-Stimme</small></div>
</section>''')
        for off, fl, g in sfx_for(vis, i): sfx.append({"file": fl, "at": round(max(0, t0 + off), 3), "gain": g})
    html = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><title>CH VSL</title><style>{BASE_CSS}{ANIM_CSS}</style></head>
<body><div id="stage">{"".join(secs)}</div>
<script>
const S=[...document.querySelectorAll('.fr')].map(el=>({{el,t0:+el.dataset.t0}}));
window.ready=(async()=>{{await document.fonts.ready;await Promise.all([...document.images].map(im=>im.decode().catch(()=>0)));S.forEach(s=>s.anims=s.el.getAnimations({{subtree:true}}));S.forEach(s=>s.anims.forEach(a=>a.pause()));}})();
const ease=x=>x>=1?1:1-Math.pow(2,-10*x),TR=.34,TYPES=['left','up','zoom'];
window.render=t=>{{let cur=0;S.forEach((s,i)=>{{if(t>=s.t0)cur=i}});
 const lt=t-S[cur].t0,inT=cur>0&&lt<TR,p=ease(lt/TR),ty=TYPES[cur%3];
 S.forEach((s,i)=>{{const on=i===cur||(inT&&i===cur-1);s.el.classList.toggle('on',on);s.el.style.transform='';s.el.style.filter='';s.el.style.opacity='';s.el.style.zIndex=i===cur?2:1;
  if(!on)return;const loc=(t-s.t0)*1000;s.anims.forEach(a=>a.currentTime=Math.max(0,loc));}});
 if(inT){{const a=S[cur].el,b=S[cur-1].el;
  if(ty==='left'){{a.style.transform=`translateX(${{(1-p)*100}}%) rotate(${{(1-p)*3}}deg)`;b.style.transform=`translateX(${{-p*60}}%) rotate(${{-p*2}}deg)`;b.style.filter=`blur(${{p*6}}px)`}}
  else if(ty==='up'){{a.style.transform=`translateY(${{(1-p)*100}}%)`;b.style.transform=`translateY(${{-p*40}}%) scale(${{1-p*.1}})`;b.style.filter=`blur(${{p*6}}px)`}}
  else{{a.style.transform=`scale(${{.7+.3*p}})`;a.style.opacity=p;b.style.transform=`scale(${{1+p*.6}})`;b.style.filter=`blur(${{p*10}}px)`}}
 }}}};
</script></body></html>'''
    open(os.path.join(here, "video.html"), "w").write(html)
    json.dump({"duration": round(total, 3), "fps": 30, "sfx": sfx}, open(os.path.join(here, "timeline.json"), "w"), indent=1)
    print("duration", round(total, 2), "scenes", N)


def cmd_mix():
    T = json.load(open(os.path.join(here, "timeline.json"))); dur = T["duration"]
    inputs, filt, fx = ["-i", VO], [], []
    def inp(p, loop=False):
        if loop: inputs.extend(["-stream_loop", "-1"])
        inputs.extend(["-i", p]); return len([x for x in inputs if x == "-i"]) - 1
    filt.append("[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][vk]")
    for s in T["sfx"]:
        i = inp(os.path.join(build, "sfx", s["file"] + ".mp3")); ms = int(s["at"] * 1000)
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={s['gain']}dB,adelay={ms}|{ms}[x{i}]"); fx.append(f"[x{i}]")
    mi = inp(os.path.join(build, "bed.mp3"), loop=True)
    filt.append(f"[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur},volume=-21dB,afade=t=in:d=0.4,afade=t=out:st={dur - 2}:d=2[mus]")
    filt.append("[mus][vk]sidechaincompress=threshold=0.02:ratio=12:attack=20:release=350[musd]")
    filt.append(f"{''.join(fx)}amix=inputs={len(fx)}:normalize=0[fx]")
    filt.append("[vo]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,equalizer=f=3500:t=q:w=1:g=2[vop]")
    filt.append(f"[vop][musd][fx]amix=inputs=3:normalize=0,apad,atrim=0:{dur},loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000[out]")
    mix = os.path.join(build, "ch_mix.m4a")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-c:a", "aac", "-b:a", "256k", mix], check=True)
    out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
    final = os.path.join(out, "ch_vsl_16x9.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(build, "ch_video.mp4"), "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", final], check=True)
    print("final ->", final)


if __name__ == "__main__":
    {"html": cmd_html, "mix": cmd_mix}[sys.argv[1]]()
