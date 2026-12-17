"""Animated paper-style videos: one shared body (storyboard frames 2-12) + one hook per video.
Steps:  python3 video.py vo        -> ElevenLabs VO per scene (build/vo/paper_*.mp3/json)
        python3 video.py html      -> video_<hook>.html + timeline_<hook>.json for hooks A, B, C
then    node render_video.mjs <hook> ; python3 video.py mix <hook>
"""
import json, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
studio = os.path.abspath(os.path.join(here, "..", ".."))
build = os.path.join(studio, "build")
ns = {"__file__": os.path.join(here, "build.py")}
exec(open(os.path.join(here, "build.py")).read(), ns)  # storyboard components + frames
K, O, T_, M, A = ns["K"], ns["O"], ns["T"], ns["M"], ns["A"]
bar, tag, frames = ns["bar"], ns["tag"], ns["frames"]
BASE_CSS = re.search(r"<style>(.*?)</style>", ns["html"], re.S).group(1)
VOICE = "EXAVITQu4vr4xnSDxMaL"  # Sarah

VOICE = "TX3LPaxmHKxFdv7VOQHJ"  # Liam - energetic social media creator (the bot character's voice)
HOOKS = {"A": dict(frames[0], vo="This lead got a call in thirty-five seconds. Nobody touched a phone.")}
BODY_VO = ["Most leads wait until morning. Let's fix that in three steps.",
           "Step one. Create a webhook, and copy the URL and the header.",
           "Step two. Your VSL, landing page, or product page sends the form to it.",
           "Step three. The leader bot reads the booking.",
           "Then four helpers work at once. CRM, caller, email, and calendar.",
           "All done in under one minute.",
           "Every step is in one free guide.",
           "Comment GROK, and I'll send it to you."]
BODY_SFX = [[(0.2, "whoosh", -16), (0.65, "pop", -12)], [(0.1, "pop", -13), (0.75, "pop", -13)],
            [(0.15, "pop", -13), (0.3, "pop", -13), (0.45, "pop", -13), (0.9, "whoosh", -14)], [(0.1, "pop", -13), (0.75, "ding", -12)],
            [(0.1, "pop", -13), (0.25, "pop", -13), (0.75, "pop", -13)], [(0.3, "boom", -8), (0.6, "ding", -12)],
            [(0.2, "ding", -13), (0.5, "ding", -14), (0.8, "ding", -15)], [(0.15, "whoosh", -14), (1.1, "click", -6)]]
HOOK_SFX = {"A": [(0.0, "boom", -7), (0.35, "pop", -12), (0.6, "riser", -16)]}

ANIM_CSS = """
#stage{width:540px;height:960px;zoom:2;position:relative;overflow:hidden;background:#ECE6DA}
body{width:1080px;height:1920px;padding:0;display:block;background:#ECE6DA}
.fr{position:absolute;inset:0;opacity:0}
.fr.on{opacity:1}
.fr *{animation-fill-mode:both;animation-play-state:paused}
.fr{animation:push var(--dur) linear both paused}
@keyframes push{from{scale:1}to{scale:1.06}}
.num{animation:numIn .9s cubic-bezier(.2,.8,.2,1) calc(0ms - var(--pre)) both}
@keyframes numIn{from{translate:0 80px;opacity:0}}
header{animation:fadeIn .5s ease calc(0ms - var(--pre)) both}
@keyframes fadeIn{from{opacity:0;translate:0 -8px}}
.row{animation:barIn .7s cubic-bezier(.2,.9,.3,1.12) calc(var(--k,0)*70ms + 80ms - var(--pre)) both}
@keyframes barIn{from{translate:-115% 0}}
.bar.fall{animation:fall .65s cubic-bezier(.5,0,.9,.4) calc(1300ms + var(--f,0)*110ms - var(--pre)) both}
@keyframes fall{to{translate:60px 900px;rotate:24deg;opacity:.0}}
.lbl{animation:fadeIn .4s ease calc(var(--k,0)*150ms - var(--pre)) both}
.ph{animation:phIn .75s cubic-bezier(.2,.9,.3,1.1) calc(40ms - var(--pre)) both}
@keyframes phIn{from{translate:0 140px;opacity:0;scale:.9}}
.card{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*150ms + 40ms - var(--pre)) both}
.m{animation:msgIn .32s cubic-bezier(.2,.9,.3,1.3) calc(350ms + var(--i,0)*380ms - var(--pre)) both}
.seen{animation:fadeIn .3s ease calc(350ms + var(--i,0)*380ms - var(--pre)) both}
@keyframes msgIn{from{opacity:0;translate:0 14px;scale:.85}}
.badge{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(320ms - var(--pre)) both}
.tag{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(var(--k,0)*160ms + 650ms - var(--pre)) both}
.tag.xl{font-size:22px;padding:10px 16px 10px 28px;animation-delay:calc(150ms - var(--pre))}
@keyframes pop{from{scale:0;opacity:0}}
.slot{animation:phIn .6s cubic-bezier(.2,.9,.3,1.2) calc(var(--k,0)*120ms + 80ms - var(--pre)) both}
.flag{animation:pop .4s cubic-bezier(.2,.9,.3,1.6) calc(1950ms - var(--pre)) both}
.stamp{animation:stamp .32s cubic-bezier(.5,0,.8,.5) calc(520ms - var(--pre)) both}
@keyframes stamp{from{scale:2.8;opacity:0}}
.vis.shake{animation:shake .45s linear calc(840ms - var(--pre)) both}
@keyframes shake{0%,100%{translate:0 0}15%{translate:-7px 4px}30%{translate:6px -5px}45%{translate:-5px 3px}60%{translate:4px -2px}80%{translate:-2px 1px}}
.col{transform-origin:bottom;animation:grow .6s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*90ms + 100ms - var(--pre)) both}
@keyframes grow{from{scale:1 0}}
.cut{animation:fadeIn .4s ease calc(800ms - var(--pre)) both}
.key{animation:keyIn .6s cubic-bezier(.2,.9,.3,1.2) calc(60ms - var(--pre)) both}
@keyframes keyIn{from{translate:0 -60px;opacity:0}}
.key.press{animation:keyIn .6s cubic-bezier(.2,.9,.3,1.2) calc(60ms - var(--pre)) both,press .28s ease calc(1050ms - var(--pre)) both}
@keyframes press{50%{scale:.94 .9}}
.cbox{animation:fadeUp .5s ease calc(450ms - var(--pre)) both}
@keyframes fadeUp{from{opacity:0;translate:0 20px}}
.huge{font:900 64px Inter;letter-spacing:-.04em}
.cap{z-index:5}
.ph,.card,.slot.up,.key{animation-composition:replace}
.ph{animation:phIn .75s cubic-bezier(.2,.9,.3,1.1) calc(40ms - var(--pre)) both,bob 2.6s ease-in-out calc(800ms - var(--pre)) infinite alternate none}
.card{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*150ms + 40ms - var(--pre)) both,bob 2.2s ease-in-out calc(800ms - var(--pre)) infinite alternate none}
.tag{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(var(--k,0)*160ms + 650ms - var(--pre)) both,wig 1.4s ease-in-out calc(1100ms - var(--pre)) infinite alternate none}
.tag.xl{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(150ms - var(--pre)) both,wig 1.2s ease-in-out calc(600ms - var(--pre)) infinite alternate none}
.badge{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(320ms - var(--pre)) both,beat .9s ease-in-out calc(800ms - var(--pre)) infinite none}
@keyframes bob{from{rotate:-.9deg}to{rotate:.9deg}}
@keyframes wig{from{rotate:-3deg}to{rotate:3deg}}
@keyframes beat{0%,100%{scale:1}15%{scale:1.14}30%{scale:1}}
.b.hlb{animation:glow 1s ease-in-out calc(700ms + var(--i,0)*380ms - var(--pre)) infinite alternate none}
@keyframes glow{to{box-shadow:0 0 0 3.5px #F2A33A,0 0 34px rgba(242,163,58,.9)}}
.num{animation:numIn .9s cubic-bezier(.2,.8,.2,1) calc(0ms - var(--pre)) both,drift 4s linear calc(900ms - var(--pre)) infinite alternate none}
@keyframes drift{to{translate:-26px 0}}
.row{animation:barIn .7s cubic-bezier(.2,.9,.3,1.12) calc(var(--k,0)*70ms + 80ms - var(--pre)) both,sway 2.4s ease-in-out calc(900ms + var(--k,0)*90ms - var(--pre)) infinite alternate none}
@keyframes sway{to{translate:10px 0}}
.wipe{position:absolute;inset:-10%;z-index:20;pointer-events:none;opacity:0}
.cf{position:absolute;left:50%;top:45%;width:9px;height:14px;border-radius:2px;background:var(--c);z-index:6;
 animation:conf 1.3s cubic-bezier(.15,.7,.4,1) calc(var(--cd) - var(--pre)) both}
@keyframes conf{from{translate:0 0;rotate:0deg;opacity:1}75%{opacity:1}to{translate:var(--x) var(--y);rotate:var(--r);opacity:0}}
.key.press::after{content:"";position:absolute;left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;border:4px solid #fff;animation:ripple .6s ease-out calc(1080ms - var(--pre)) both}
@keyframes ripple{from{scale:.2;opacity:.9}to{scale:9;opacity:0}}

.w{display:inline-block;animation:wordIn .26s cubic-bezier(.2,.9,.3,1.3) var(--wd) both}
@keyframes wordIn{from{opacity:0;translate:0 18px;scale:.6}}
.cap .hl,.cap .hlo{background:linear-gradient(var(--hb),var(--hb)) no-repeat 0 0/0% 100%;color:#1B1B1B;animation:wipe .3s ease var(--wd) both}
.cap .hl{--hb:#1B1B1B}.cap .hlo{--hb:#D8541E}
@keyframes wipe{to{background-size:100% 100%;color:#fff}}
.scrub .knob{animation:slideK .5s cubic-bezier(.3,.9,.3,1) both}
@keyframes slideK{from{left:var(--from)}}
.scrub .prog{animation:slideP .5s cubic-bezier(.3,.9,.3,1) both}
@keyframes slideP{from{width:var(--pfrom)}}
.wp{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(var(--k,0)*140ms + 60ms - var(--pre)) both,bob 2.4s ease-in-out calc(900ms - var(--pre)) infinite alternate none}
.bolt,.lg{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(520ms - var(--pre)) both}
.big35{animation:pop .5s cubic-bezier(.2,.9,.3,1.5) calc(700ms - var(--pre)) both}
.hook{animation:phIn .7s cubic-bezier(.2,.9,.3,1.1) calc(500ms - var(--pre)) both}
.arw{animation:fadeIn .4s ease calc(450ms - var(--pre)) both}
.ck{animation:pop .45s cubic-bezier(.2,.9,.3,1.6) calc(var(--k,0)*180ms + 600ms - var(--pre)) both}
.gs{animation:fadeUp .4s ease calc(var(--k,0)*110ms + 300ms - var(--pre)) both}
.scrub .r{display:none}
#bot{position:absolute;left:412px;top:726px;width:124px;height:124px;z-index:30}
#bot .bd{position:absolute;inset:0;background:url(char/bot_sheet.png) 0 0/1500% 1000% no-repeat}
#bot .sh{position:absolute;left:22px;right:22px;bottom:-4px;height:12px;border-radius:50%;background:rgba(0,0,0,.2);filter:blur(4px)}
"""


def words_of(alignment):
    ch, st = alignment["characters"], alignment["character_start_times_seconds"]
    out, cur, s = [], "", 0
    for i, c in enumerate(ch):
        if c == " ":
            if cur: out.append(s)
            cur = ""
        else:
            if not cur: s = st[i]
            cur += c
    if cur: out.append(s)
    return out, alignment["character_end_times_seconds"][-1]


def caption_html(cap, wtimes, vo_at):
    # tokenise into (text, cls) chunks
    parts, pos = [], 0
    for m in re.finditer(r'<span class="(hl|hlo|g)">(.*?)</span>', cap):
        if m.start() > pos: parts.append((cap[pos:m.start()], None))
        parts.append((m.group(2), m.group(1))); pos = m.end()
    if pos < len(cap): parts.append((cap[pos:], None))
    toks = [(w, cls) for txt, cls in parts for w in txt.split()]
    n, nv = len(toks), len(wtimes)
    delay = [vo_at + wtimes[min(nv - 1, round(k * nv / n))] for k in range(n)]
    html, k = [], 0
    for txt, cls in parts:
        ws = txt.split()
        if not ws: continue
        inner = " ".join(f'<span class="w" style="--wd:{int(delay[k + j] * 1000)}ms">{w}</span>' for j, w in enumerate(ws))
        if cls in ("hl", "hlo"):
            inner = f'<span class="{cls}" style="--wd:{int(delay[k] * 1000)}ms">{inner}</span>'
        elif cls == "g":
            inner = f'<span class="g">{inner}</span>'
        html.append(inner); k += len(ws)
    return " ".join(html)


def confetti(n=30, seed=3, delay=600):
    import random
    r = random.Random(seed); cols = ["#D8541E", "#1E9E95", "#D9257E", "#F2A33A", "#1B1B1B"]
    return "".join(f'<i class="cf" style="--c:{r.choice(cols)};--x:{r.uniform(-260, 260):.0f}px;--y:{r.uniform(-330, 120):.0f}px;'
                   f'--r:{r.uniform(-540, 540):.0f}deg;--cd:{delay + r.randint(0, 120)}ms"></i>' for _ in range(n))


def index_classes(vis):
    for cls in ("row", "slot", "col", "tag", "card", "lbl", "wp", "ck", "gs"):
        n = [0]
        def sub(m):
            n[0] += 1
            return m.group(0).replace('style="', f'style="--k:{n[0] - 1};', 1)
        vis = re.sub(rf'<div class="{cls}[^"]*" style="', sub, vis)
    return vis


def scenes_for(hook):
    return [dict(HOOKS[hook], id=f"grok_hook{hook}", sfx=HOOK_SFX[hook])] + [
        dict(frames[i + 1], id=f"grok_body{i + 2:02d}", vo=BODY_VO[i], sfx=BODY_SFX[i]) for i in range(len(BODY_VO))]


def cmd_vo():
    os.makedirs(os.path.join(build, "vo"), exist_ok=True)
    allsc = scenes_for("A")
    for i, s in enumerate(allsc):
        p = os.path.join(build, "vo", s["id"])
        if os.path.exists(p + ".json"): continue
        body = {"text": s["vo"], "model_id": "eleven_multilingual_v2",
                "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}}
        json.dump(body, open(p + ".req", "w"))
        subprocess.run(["curl", "-sS", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
                        "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "-d", "@" + p + ".req", "-o", p + ".json"], check=True)
        d = json.load(open(p + ".json")); assert "audio_base64" in d, d
        import base64
        open(p + ".mp3", "wb").write(base64.b64decode(d.pop("audio_base64"))); json.dump(d, open(p + ".json", "w"))
        print(s["id"], round(d["alignment"]["character_end_times_seconds"][-1], 2))


def cmd_html(hook):
    sc = scenes_for(hook)
    t, secs, cues, sfx = 0.0, [], [], []
    n = len(sc)
    for i, s in enumerate(sc):
        al = json.load(open(os.path.join(build, "vo", s["id"] + ".json")))["alignment"]
        wt, vdur = words_of(al)
        pre = 1200 if i == 0 else 0
        vo_at = 0.12 if i else 0.05
        dur = max(1.9, vo_at + vdur + 0.5) + (1.4 if i == n - 1 else 0)
        ST = ns["STEP"]; knob = 40 + i * ST
        prev = 40 + max(0, i - 1) * ST
        ticks = "".join(f'<span style="left:{40 + j * ST}px">{h}</span>' for j, h in ns["TICKS"])
        vis = index_classes(s["vis"])
        vis_cls = "vis shake" if "stamp" in vis else "vis"
        if "stamp" in vis: vis += confetti(34, 5, 600)
        if "24/7" in s["vis"] and "key big" in s["vis"]: vis += confetti(30, 9, 250)
        if 'class="key' in vis and "GROK" in vis: vis += confetti(22, 7, 1100)
        if 'class="cnt"' in vis: vis += confetti(30, 4, 1000)
        vis = re.sub(r'(<div class="col" style="--k:(\d+);[^"]*"><span>)(\d+)(</span>)',
                     lambda m: f'{m.group(1)}<b data-count="{m.group(3)}" data-cd="{int(m.group(2)) * 90 + 100}">{m.group(3)}</b>{m.group(4)}', vis)
        if "class=\"key\"" in vis and "GROK" in vis: vis = vis.replace('class="key"', 'class="key press"')
        secs.append(f'''<section class="fr" data-t0="{t:.3f}" data-pre="{pre}" style="--dur:{dur:.2f}s;--pre:{pre}ms">
<div class="num">{s["num"]}</div>
<header><div class="rule"></div><span>{s["label"]}</span><em>{s["right"]}</em></header>
<div class="{vis_cls}">{vis}</div>
<div class="cap">{caption_html(s["cap"], wt, vo_at - (0.6 if i == 0 else 0))}</div>
<div class="scrub"><div class="line"></div><div class="prog" style="width:{knob - 40}px;--pfrom:{prev - 40}px"></div><div class="fl" style="left:{40 + ns["FLAG"] * ST}px"></div>
<div class="knob" style="left:{knob - 9}px;--from:{prev - 9}px"></div>{ticks}<small class="l">Details blurred for privacy</small><small class="r">Frame {i + 1} of {n}</small></div>
</section>''')
        cues.append({"id": s["id"], "at": round(t + vo_at, 3), "end": round(t + vo_at + vdur, 3)})
        for off, f, g in s["sfx"]: sfx.append({"file": f, "at": round(t + off, 3), "gain": g})
        if i: sfx.append({"file": "whoosh", "at": round(t - 0.12, 3), "gain": -15})
        t += dur
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Paper Video {hook}</title><style>{BASE_CSS}{ANIM_CSS}</style></head>
<body><div id="stage">{"".join(secs)}<div id="bot"><div class="sh"></div><div class="bd"></div></div></div>
<script>
const S=[...document.querySelectorAll('.fr')].map(el=>({{el,t0:+el.dataset.t0}}));
window.ready=(async()=>{{await document.fonts.ready;S.forEach(s=>s.anims=s.el.getAnimations({{subtree:true}}));S.forEach(s=>s.anims.forEach(a=>a.pause()));}})();
const TALK={json.dumps([[c["at"], c["end"]] for c in cues])},BOT=document.getElementById('bot'),BD=BOT.querySelector('.bd');
function bot(t){{const ci=TALK.findIndex(([a,b])=>t>=a&&t<=b),pop=Math.min(1,t/0.35+0.6);let f=32;
 if(ci===0)f=Math.min(149,Math.round((t-TALK[0][0])*30));else if(ci>0)f=30+Math.floor(t*30)%110;
 BD.style.backgroundPosition=`${{(f%15)*100/14}}% ${{Math.floor(f/15)*100/9}}%`;
 BOT.style.transform=`translateY(${{Math.sin(t*2.3)*4}}px) rotate(${{Math.sin(t*1.7)*3}}deg) scale(${{pop}})`}}
const ease=x=>x>=1?1:1-Math.pow(2,-10*x),TR=.34,TYPES=['left','up','zoom'];
window.render=t=>{{bot(t);let cur=0;S.forEach((s,i)=>{{if(t>=s.t0)cur=i}});
 const lt=t-S[cur].t0,inT=cur>0&&lt<TR,p=ease(lt/TR),ty=TYPES[cur%3];
 S.forEach((s,i)=>{{const on=i===cur||(inT&&i===cur-1);s.el.classList.toggle('on',on);s.el.style.transform='';s.el.style.filter='';s.el.style.zIndex=i===cur?2:1;
  if(!on)return;const loc=(t-s.t0)*1000;s.anims.forEach(a=>a.currentTime=Math.max(0,loc));
  s.el.querySelectorAll('[data-count]').forEach(e=>{{const q=Math.min(1,Math.max(0,(loc-(+e.dataset.cd))/800));e.textContent=Math.round(+e.dataset.count*(1-Math.pow(1-q,3)))}});}});
 if(inT){{const a=S[cur].el,b=S[cur-1].el;
  if(ty==='left'){{a.style.transform=`translateX(${{(1-p)*100}}%) rotate(${{(1-p)*4}}deg)`;b.style.transform=`translateX(${{-p*60}}%) rotate(${{-p*3}}deg)`;b.style.filter=`blur(${{p*6}}px)`}}
  else if(ty==='up'){{a.style.transform=`translateY(${{(1-p)*100}}%)`;b.style.transform=`translateY(${{-p*40}}%) scale(${{1-p*.1}})`;b.style.filter=`blur(${{p*6}}px)`}}
  else{{a.style.transform=`scale(${{.7+.3*p}})`;a.style.opacity=p;b.style.transform=`scale(${{1+p*.6}})`;b.style.filter=`blur(${{p*10}}px)`}}
 }} else S.forEach(s=>s.el.style.opacity='');}};
</script></body></html>'''
    open(os.path.join(here, f"video_{hook}.html"), "w").write(html)
    json.dump({"duration": round(t, 3), "fps": 30, "cues": cues, "sfx": sfx}, open(os.path.join(here, f"timeline_{hook}.json"), "w"), indent=1)
    print(hook, "duration", round(t, 2))


def cmd_mix(hook):
    T = json.load(open(os.path.join(here, f"timeline_{hook}.json"))); dur = T["duration"]
    inputs, filt, vo, fx = [], [], [], []
    def inp(p, loop=False):
        if loop: inputs.extend(["-stream_loop", "-1"])
        inputs.extend(["-i", p]); return len([x for x in inputs if x == "-i"]) - 1
    for c in T["cues"]:
        i = inp(os.path.join(build, "vo", c["id"] + ".mp3")); ms = int(c["at"] * 1000)
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]"); vo.append(f"[v{i}]")
    for s in T["sfx"]:
        i = inp(os.path.join(build, "sfx", s["file"] + ".mp3")); ms = int(s["at"] * 1000)
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={s['gain']}dB,adelay={ms}|{ms}[x{i}]"); fx.append(f"[x{i}]")
    mi = inp(os.path.join(build, "bed.mp3"), loop=True)
    filt.append(f"[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur},volume=-20dB,afade=t=in:d=0.4,afade=t=out:st={dur - 2}:d=2[mus]")
    filt.append(f"{''.join(vo)}amix=inputs={len(vo)}:normalize=0,apad,atrim=0:{dur},asplit=2[vo][vk]")
    filt.append("[mus][vk]sidechaincompress=threshold=0.02:ratio=12:attack=20:release=350[musd]")
    filt.append(f"{''.join(fx)}amix=inputs={len(fx)}:normalize=0,apad,atrim=0:{dur}[fx]")
    filt.append("[vo]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,equalizer=f=3500:t=q:w=1:g=2[vop]")
    filt.append(f"[vop][musd][fx]amix=inputs=3:normalize=0,atrim=0:{dur},loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000[out]")
    mix = os.path.join(build, f"grok_mix_{hook}.m4a")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-c:a", "aac", "-b:a", "256k", mix], check=True)
    out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
    final = os.path.join(out, f"grok_hook{hook}_9x16.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(build, f"grok_video_{hook}.mp4"), "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", final], check=True)
    print("final ->", final)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "vo": cmd_vo()
    elif c == "html": [cmd_html(h) for h in (sys.argv[2:] or "A")]
    elif c == "mix": cmd_mix(sys.argv[2])
