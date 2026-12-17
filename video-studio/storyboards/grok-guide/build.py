"""Paper-data style storyboard: connect a Grok bot to your page via webhook. Based on the DM setter engine (12 frames, 9:16). Chats shown on an Instagram-style DM screen.
Style: cream paper + grid, editorial header, tactile 3D bars/cards/stickers, big black captions, 24h scrubber.
Usage: python3 build.py  -> storyboard.html (render with shoot.mjs)"""
import os

here = os.path.dirname(os.path.abspath(__file__))
O, T, M, A, K = "#D8541E", "#1E9E95", "#D9257E", "#F2A33A", "#1B1B1B"  # orange teal magenta amber ink


def bar(w, color, h=46, label="", inner="", z=""):
    return (f'<div class="bar" style="width:{w}px;height:{h}px;--c:{color};{z}">'
            f'{f"<b>{label}</b>" if label else ""}{inner}</div>')


def card(html, x, y, w, rot=0, extra=""):
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">{html}</div>'


def tag(txt, color, x, y, rot=0):
    return f'<div class="tag" style="left:{x}px;top:{y}px;background:{color};transform:rotate({rot}deg)">{txt}</div>'


def bubble(who, txt, lead=True):
    av = "L" if lead else "S"
    return (f'<div class="bub"><div class="who"><i class="{"" if lead else "ai"}">{av}</i>{who}<span>now</span></div>'
            f'<div class="txt">{txt}</div></div>')


ICON = {
 "back": '<svg viewBox="0 0 24 24"><path d="M15 4l-8 8 8 8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "phone": '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 "video": '<svg viewBox="0 0 24 24"><rect x="2.5" y="6" width="13" height="12" rx="3" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M15.5 10.5l6-3.5v10l-6-3.5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 "mic": '<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>',
 "img": '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="#fff" stroke-width="1.8"/><circle cx="9" cy="9" r="1.8" fill="#fff"/><path d="M4 18l5-5 4 4 3-3 4 4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 "heart": '<svg viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0112 7.4 4.3 4.3 0 0119.5 10c0 5.4-7.5 10-7.5 10z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 "cam": '<svg viewBox="0 0 24 24"><path d="M4 8h3l2-2.5h6L17 8h3v11H4z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.2" fill="none" stroke="#fff" stroke-width="2"/></svg>',
}


def phone(msgs, x=118, y=-18, rot=-3, w=304, h=478, typing=False, seen=True, hl=None, name="Jake | Coach"):
    """Instagram-style dark DM screen (lead's view). msgs: list of (side, text); side 'in' = coach account, 'out' = lead."""
    rows = []
    for i, (side, txt) in enumerate(msgs):
        last_in = side == "in" and (i + 1 == len(msgs) or msgs[i + 1][0] != "in")
        av = '<i class="av"></i>' if last_in else '<i class="av sp"></i>' if side == "in" else ""
        cls = "b " + side + (" hlb" if hl == i else "")
        rows.append(f'<div class="m {side}" style="--i:{i}">{av}<div class="{cls}">{txt}</div></div>')
    if seen and msgs and msgs[-1][0] == "out":
        rows.append(f'<div class="seen" style="--i:{len(msgs)}">Seen</div>')
    if typing:
        rows.append(f'<div class="m in" style="--i:{len(msgs)}"><i class="av"></i><div class="b in typing"><u></u><u></u><u></u></div></div>')
    return f'''<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="scr">
<div class="sb"><b>9:41</b><span class="isl"></span><em><s></s><s></s><s></s><s></s></em></div>
<div class="hd">{ICON["back"]}<i class="pav"></i><div><b>{name}</b><small>Active now</small></div><span>{ICON["phone"]}{ICON["video"]}</span></div>
<div class="th">{"".join(rows)}</div>
<div class="in-bar"><i class="cam">{ICON["cam"]}</i><span>Message...</span>{ICON["mic"]}{ICON["img"]}{ICON["heart"]}</div>
</div></div>'''


G, P, R, W = "#1FA35B", "#7C5CF0", "#E8541E", "#FBFAF6"  # agent colours: leader green, caller purple, email red
Y = "#F2A33A"  # CRM amber


def blur(w, dark=False):
    return f'<i class="blr{" dk" if dark else ""}" style="width:{w}px"></i>'


def routine_row(k, v):
    return f'<div class="rr"><small>{k}</small><div>{v}</div></div>'


def shot(src, x, y, w, h, rot=0, pos="top"):
    """Real (blurred) screenshot inside the phone frame."""
    return (f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="scr">'
            f'<img src="shots/{src}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div></div>')


def page(kind, x, y, w=210, rot=0, z=""):
    """Mini mock web page: vsl / landing / product."""
    top = '<div class="pbar"><i></i><i></i><i></i><span>yourbrand.com</span></div>'
    if kind == "vsl":
        body = ('<div class="ph1"></div><div class="ph2"></div>'
                '<div class="vid"><b></b><span>12:47</span></div><div class="pbtn">Book my call</div>')
        name = "VSL page"
    elif kind == "landing":
        body = ('<div class="ph1"></div><div class="ph1 s"></div><div class="ph2"></div>'
                '<div class="pf"></div><div class="pf"></div><div class="pbtn">Get my quote</div>')
        name = "Landing page"
    else:
        body = ('<div class="prod"><i></i></div><div class="ph1 s"></div><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
                '<div class="pbtn">Buy now</div><div class="ask">Questions? Ask us &#8594;</div>')
        name = "Product page"
    return (f'<div class="wp" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{z}">{top}'
            f'<div class="pb">{body}</div><div class="pn">{name}</div></div>')

frames = []

# 1 HOOK - result first: pages -> lead called in 35s
frames.append(dict(label="Real lead", right="Webhook → call", num="35",
    vis=page("vsl", 8, 40, 160, -6) + page("landing", 188, 14, 165, 0, "z-index:2") + page("product", 368, 40, 160, 6)
        + '<div class="bolt">&#9889;</div>'
        + '<div class="lg" style="left:40px;top:372px;transform:rotate(-3deg)"><small>connected to</small><img src="shots/grokbot_logo.png"></div>'
        + '<div class="big35" style="left:300px;top:335px">35<small>sec</small><em>to a call</em></div>',
    cap='This lead got a call in <span class="hl">35 seconds.</span>'))

# 2 problem
frames.append(dict(label="The problem", right="Every night", num="zZ",
    vis=f'<div class="lbl" style="top:60px">LEAD FILLS THE FORM</div><div class="row" style="top:86px;left:-20px">{bar(250, K, 70, inner="<span class=\'big pl\'>9:14 PM</span>")}</div>'
        f'<div class="lbl" style="top:210px">YOU REPLY</div><div class="row" style="top:236px;left:-20px">{bar(490, M, 70, inner="<span class=\'big pl\'>next morning</span>")}</div>'
        + tag("lead gone cold", A, 250, 340, -4) + tag("fixed in 3 steps &#8595;", O, 40, 400, 3),
    cap='Most leads wait <span class="g">until morning.</span>'))

# 3 step 1 - real webhook screen (URL/key blurred)
frames.append(dict(label="Step 1", right="Webhook", num="1",
    vis=shot("webhook", 90, 0, 360, 400, -2) + tag("copy URL + header", O, 250, 400, 5),
    cap='Step 1: create a <span class="hl">webhook.</span>'))

# 4 step 2 - VSL / landing / product page forms post to the webhook
frames.append(dict(label="Step 2", right="Any page", num="2",
    vis=page("vsl", 18, -10, 150, -3) + page("landing", 30, 232, 150, 2) + page("product", 200, 110, 150, -2)
        + '<div class="arw" style="left:362px;top:230px;width:36px"></div>'
        + '<div class="hook" style="left:410px;width:100px;font-size:26px">WEBHOOK</div>' + tag("on submit", T, 250, 420, -4),
    cap='Step 2: your page <span class="hlo">sends</span> the form.'))

# 5 step 3 - real booking message (data blurred)
frames.append(dict(label="Step 3", right="Leader bot", num="3",
    vis=shot("booking", 110, -10, 320, 460, 2) + tag("leader bot", G, 20, 60, -6) + tag("data blurred", K, 330, 420, 4),
    cap='Step 3: the <span class="hl">leader bot</span> reads it.'))

# 6 team - real members list + agents working (blurred)
team = [("CRM", "saves the lead", Y), ("Caller", "confirms the call", P), ("Email", "sends confirmation", R), ("Calendar", "books slot + Meet", K)]
frames.append(dict(label="The team", right="In parallel", num="4",
    vis=shot("members", 20, 20, 270, 250, -4) + shot("team2", 250, 40, 270, 430, 3)
        + tag("1 leader + 4 helpers", O, 30, 330, -5),
    cap='Then <span class="hlo">4 helpers</span> work at once.'))

# 7 payoff - done
frames.append(dict(label="Real run", right="Webhook → call", num="✓",
    vis='<div class="cnt"><b data-count="35" data-cd="250">35</b><small>sec</small></div>'
        + "".join(f'<div class="ck" style="left:{60 + i * 108}px;--c:{c}">&#10003;<small>{n}</small></div>' for i, (n, _, c) in enumerate(team))
        + tag("my own system", O, 320, 40, 6),
    cap='All done in <span class="hl">under 1 minute.</span>'))

# 8 guide
steps = ["Create the webhook", "Copy URL + key", "Add it to your form", "Write the leader prompt", "Give each helper 1 job", "Test with your own lead"]
frames.append(dict(label="Free guide", right="6 steps", num="6",
    vis=card('<img class="glg" src="shots/grokbot_logo.png"><div class="gh">Connect a Grok bot to your page</div>' + "".join(f'<div class="gs"><i>{i + 1}</i>{s}</div>' for i, s in enumerate(steps)), 60, 10, 420, -2)
        + tag("free", T, 400, 470, -6),
    cap='Every step in <span class="hl">one guide.</span>'))

# 9 CTA
frames.append(dict(label="Your turn", right="Now", num="→",
    vis='<div class="key">GROK</div><div class="cbox"><i></i>Add a comment…<b>&#10148;</b></div>' + tag("I'll DM you", O, 350, 40, 10),
    cap='Comment <span class="hl">"GROK"</span>'))

EXTRA_CSS = """
.wp{position:absolute;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 6px 0 #d0c8b8,0 20px 30px rgba(0,0,0,.2)}
.pbar{height:22px;background:#ECE6DA;display:flex;align-items:center;gap:4px;padding:0 8px}.pbar i{width:7px;height:7px;border-radius:50%;background:#c9c0b0}
.pbar span{margin-left:8px;font:700 9px Inter;color:#9A9286;background:#fff;border-radius:5px;padding:2px 8px;flex:1}
.pb{padding:12px}.ph1{height:12px;border-radius:4px;background:#1B1B1B;margin-bottom:6px}.ph1.s{width:70%}
.ph2{height:8px;width:85%;border-radius:4px;background:#d6cfc1;margin-bottom:10px}
.vid{position:relative;height:86px;border-radius:8px;background:linear-gradient(135deg,#2a2a2a,#111);margin-bottom:10px;display:grid;place-items:center}
.vid b{width:34px;height:34px;border-radius:50%;background:#D8541E;position:relative}.vid b::after{content:"";position:absolute;left:13px;top:10px;border-left:12px solid #fff;border-top:7px solid transparent;border-bottom:7px solid transparent}
.vid span{position:absolute;right:8px;bottom:6px;font:700 9px Inter;color:#bbb}
.pf{height:22px;border:1.5px solid #d6cfc1;border-radius:6px;margin-bottom:6px}
.pbtn{text-align:center;font:800 13px Inter;color:#fff;background:#D8541E;border-radius:7px;padding:8px;box-shadow:0 3px 0 #8f3510}
.prod{height:86px;border-radius:8px;background:radial-gradient(circle at 50% 60%,#F2A33A 0 26%,transparent 27%),linear-gradient(135deg,#F4F0E8,#E2DBCD);margin-bottom:8px}
.stars{font:900 12px Inter;color:#F2A33A;margin-bottom:8px;letter-spacing:2px}.ask{margin-top:7px;font:800 10px Inter;color:#1E9E95;text-align:center}
.pn{font:800 12px Inter;letter-spacing:.08em;text-transform:uppercase;text-align:center;padding:7px;background:#1B1B1B;color:#fff}
.bolt{position:absolute;left:238px;top:300px;width:64px;height:64px;border-radius:50%;background:#F2A33A;display:grid;place-items:center;font-size:34px;box-shadow:0 5px 0 #a86a17,0 14px 20px rgba(0,0,0,.25);z-index:3}
.big35{position:absolute;font:900 120px/1 Inter;letter-spacing:-.06em;color:#1B1B1B}.big35 small{font:800 28px Inter;letter-spacing:0;margin-left:4px}
.big35 em{display:block;font:800 16px Inter;font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:#fff;background:#D8541E;padding:4px 10px;border-radius:5px;width:max-content;margin-top:4px}
.lg{position:absolute;background:#fff;border-radius:12px;padding:10px 16px 12px;box-shadow:0 5px 0 #d0c8b8,0 16px 24px rgba(0,0,0,.18)}
.lg small{display:block;font:800 11px Inter;letter-spacing:.12em;color:#9A9286;text-transform:uppercase;margin-bottom:4px}.lg img{display:block;height:44px}
.glg{display:block;height:30px;margin-bottom:10px}
.blr{display:inline-block;height:14px;border-radius:7px;background:linear-gradient(90deg,#cfc7b8,#e4ddd0,#cfc7b8);filter:blur(2.5px);vertical-align:middle;margin-left:10px}
.blr.dk{background:linear-gradient(90deg,#bdb4a4,#d9d1c3,#bdb4a4)}
.pgt{display:flex;gap:6px;margin-bottom:16px}.pgt span{font:800 13px Inter;padding:6px 10px;border-radius:6px;background:#ECE6DA;color:#7d766a}.pgt .on{background:#1B1B1B;color:#fff}
.fld{font:700 16px Inter;color:#6D665B;padding:12px 14px;border:1.5px solid #d6cfc1;border-radius:10px;margin-bottom:10px;background:#fff;display:flex;align-items:center}
.sbm{margin-top:8px;text-align:center;font:800 22px Inter;color:#fff;background:#D8541E;border-radius:10px;padding:14px;box-shadow:0 5px 0 #8f3510}
.rth{font:800 22px Inter;margin-bottom:12px}
.rr{padding:12px 0;border-top:1px solid #e4ddd0}.rr small{display:block;font:800 11px Inter;letter-spacing:.12em;color:#9A9286;margin-bottom:4px}.rr div{font:600 17px Inter;display:flex;align-items:center}.rr b{font:800 19px Inter}
.pg{position:absolute;left:40px;width:200px;height:96px;border-radius:12px;background:#FBFAF6;box-shadow:0 5px 0 #d0c8b8,0 16px 24px rgba(0,0,0,.15);padding:18px}
.pg b{display:block;font:800 20px Inter}.pg span{font:600 14px Inter;color:#9A9286}
.arw{position:absolute;left:250px;width:90px;height:4px;background:#1B1B1B}.arw::after{content:"";position:absolute;right:-4px;top:-8px;border-left:14px solid #1B1B1B;border-top:10px solid transparent;border-bottom:10px solid transparent}
.hook{position:absolute;left:350px;top:40px;width:150px;height:336px;border-radius:16px;display:grid;place-items:center;writing-mode:vertical-rl;color:#fff;font:900 34px Inter;letter-spacing:.12em;background:linear-gradient(180deg,#E8703C,#D8541E 50%,#B9441A);box-shadow:0 10px 0 #7f2e0d,0 30px 40px rgba(0,0,0,.25)}
.ag{display:flex;align-items:center;gap:10px;margin-bottom:14px}.ag i{width:34px;height:34px;border-radius:50%}.ag b{font:800 20px Inter}.ag span{margin-left:auto;font:700 13px Inter;color:#9A9286}
.nb{font:900 15px Inter;letter-spacing:.12em;color:#fff;background:#1FA35B;display:inline-block;padding:6px 10px;border-radius:6px;margin-bottom:12px}
.sub{margin-left:auto;font:700 16px Inter;opacity:.9;white-space:nowrap}
.cnt{position:absolute;left:0;right:0;top:60px;text-align:center;font:900 190px/1 Inter;letter-spacing:-.06em}.cnt small{font:800 40px Inter;letter-spacing:0;margin-left:8px}
.ck{position:absolute;top:300px;width:92px;height:92px;border-radius:18px;background:var(--c);color:#fff;font:900 46px/92px Inter;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.3),0 18px 24px rgba(0,0,0,.18)}
.ck small{position:absolute;left:0;right:0;top:100px;font:800 13px Inter;letter-spacing:.06em;color:#1B1B1B;line-height:1.2}
.gh{font:800 24px/1.15 Inter;letter-spacing:-.02em;margin-bottom:14px}
.gs{display:flex;align-items:center;gap:12px;font:700 19px Inter;padding:11px 0;border-top:1px solid #e4ddd0}.gs i{width:30px;height:30px;border-radius:50%;background:#1B1B1B;color:#fff;font:800 14px/30px Inter;font-style:normal;text-align:center;flex:none}
"""

PHONE_CSS = """
.ph{position:absolute;border-radius:40px;background:#0b0b0b;padding:9px;box-shadow:inset 0 0 0 2px #2b2b2b,0 0 0 1px #000,0 30px 50px rgba(50,30,10,.35),0 6px 0 #1a1a1a}
.scr{position:relative;width:100%;height:100%;border-radius:32px;overflow:hidden;background:#000;color:#fff;font-family:Inter,-apple-system,sans-serif;display:flex;flex-direction:column}
.sb{height:30px;display:flex;align-items:center;justify-content:space-between;padding:0 20px 0 24px;font:700 11px Inter;position:relative}
.sb .isl{position:absolute;left:50%;top:6px;width:72px;height:20px;margin-left:-36px;border-radius:12px;background:#111}
.sb em{display:flex;gap:2px;align-items:flex-end}.sb s{width:3px;background:#fff;border-radius:1px}.sb s:nth-child(1){height:4px}.sb s:nth-child(2){height:6px}.sb s:nth-child(3){height:8px}.sb s:nth-child(4){height:10px}
.hd{height:46px;display:flex;align-items:center;gap:9px;padding:0 12px;border-bottom:1px solid #1f1f1f}
.hd svg{width:20px;height:20px;flex:none}.hd .pav{width:30px;height:30px;border-radius:50%;flex:none;background:radial-gradient(circle at 50% 38%,#d9b59a 0 28%,transparent 29%),radial-gradient(circle at 50% 100%,#3b4a5c 0 45%,transparent 46%),#8a9bb0}
.hd b{display:block;font:700 14px Inter}.hd small{display:block;font:400 10px Inter;color:#a8a8a8}
.hd span{margin-left:auto;display:flex;gap:14px}
.th{flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:5px;overflow:hidden;padding:10px 10px 8px}
.m{display:flex;align-items:flex-end;gap:6px}.m.out{justify-content:flex-end}
.av{width:20px;height:20px;border-radius:50%;flex:none;background:radial-gradient(circle at 50% 38%,#d9b59a 0 28%,transparent 29%),radial-gradient(circle at 50% 100%,#3b4a5c 0 45%,transparent 46%),#8a9bb0}.av.sp{visibility:hidden}
.b{max-width:78%;padding:8px 12px;border-radius:18px;font:500 13.5px/1.3 Inter;letter-spacing:-.005em}
.b.in{background:#262626}
.b.out{background:linear-gradient(135deg,#3797F0 0%,#5B51F0 55%,#A033FF 100%)}
.b.hlb{box-shadow:0 0 0 2.5px #F2A33A,0 0 22px rgba(242,163,58,.55)}
.seen{align-self:flex-end;font:400 9.5px Inter;color:#a8a8a8;margin:1px 4px 0}
.typing{display:flex;gap:3px;padding:10px 12px}.typing u{width:6px;height:6px;border-radius:50%;background:#8e8e8e}
.in-bar{margin:6px 10px 14px;height:38px;border-radius:19px;background:#262626;display:flex;align-items:center;gap:10px;padding:0 12px 0 4px;font:400 11.5px Inter;color:#a8a8a8}
.in-bar .cam{width:30px;height:30px;border-radius:50%;background:#3797F0;display:grid;place-items:center}.in-bar .cam svg{width:17px;height:17px}
.in-bar span{flex:1}.in-bar>svg{width:18px;height:18px}
"""

N = len(frames)
STEP = 460 / (N - 1)
FLAG = 6
TICKS = [(0, "HOOK"), (1, "RETAIN"), (6, "REWARD")]


def frame(i, f):
    knob = 40 + i * STEP
    ticks = "".join(f'<span style="left:{40 + j * STEP}px">{h}</span>' for j, h in TICKS)
    return f'''<section class="fr">
<div class="num">{f["num"]}</div>
<header><div class="rule"></div><span>{f["label"]}</span><em>{f["right"]}</em></header>
<div class="vis">{f["vis"]}</div>
<div class="cap">{f["cap"]}</div>
<div class="scrub"><div class="line"></div><div class="prog" style="width:{knob - 40}px"></div><div class="fl" style="left:{40 + FLAG * STEP}px"></div>
<div class="knob" style="left:{knob - 9}px"></div>{ticks}<small class="l">Details blurred for privacy</small><small class="r">Frame {i + 1} of {N}</small></div>
</section>'''


html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Paper Data Storyboard</title><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1a1a1a;font-family:Inter,sans-serif;width:2744px;padding:12px;display:grid;grid-template-columns:repeat(5,540px);gap:4px}}
.fr{{position:relative;width:540px;height:960px;overflow:hidden;color:{K};
 background:radial-gradient(120% 90% at 50% 40%,#F4F0E8 0%,#ECE6DA 70%,#E2DBCD 100%)}}
.fr::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.035) 0 1px,transparent 1px 36px),repeating-linear-gradient(90deg,rgba(0,0,0,.035) 0 1px,transparent 1px 36px)}}
.num{{position:absolute;left:-20px;bottom:-120px;font:800 430px/1 Inter;letter-spacing:-.06em;color:rgba(60,45,25,.06);white-space:nowrap}}
header{{position:absolute;left:40px;right:40px;top:78px;border-top:1px solid {K};padding-top:10px;display:flex;justify-content:space-between;font:800 13px Inter;letter-spacing:.08em;text-transform:uppercase}}
header .rule{{position:absolute;left:0;top:-3px;width:46px;height:5px;background:{K}}}
header em{{font-style:normal}}
.vis{{position:absolute;left:0;right:0;top:125px;height:470px}}
.cap{{position:absolute;left:40px;right:40px;top:620px;font:800 44px/1.08 Inter;letter-spacing:-.035em}}
.hl,.hlo{{color:#fff;background:{K};padding:0 .12em;border-radius:.08em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.hlo{{background:{O}}}
.g{{color:#9A9286}}
.scrub{{position:absolute;left:0;right:0;top:820px;height:70px;font:700 11px Inter;color:#6D665B}}
.scrub .line{{position:absolute;left:40px;right:40px;top:0;height:2px;background:#bdb5a7}}
.scrub .prog{{position:absolute;left:40px;top:-1px;height:4px;background:{K}}}.scrub .prog::after{{content:"";position:absolute;left:{FLAG*STEP}px;right:0;top:0;bottom:0;background:{O}}}
.scrub .knob{{position:absolute;top:-8px;width:18px;height:18px;border-radius:50%;background:{K};box-shadow:0 3px 6px rgba(0,0,0,.3)}}
.scrub .fl{{position:absolute;top:-26px;width:2px;height:26px;background:{O}}}.scrub .fl::after{{content:"";position:absolute;left:2px;top:0;border-left:14px solid {O};border-top:6px solid transparent;border-bottom:6px solid transparent}}
.scrub span{{position:absolute;top:14px;transform:translateX(-50%)}}
.scrub small{{position:absolute;top:34px;font:500 10px Inter}}.scrub .l{{left:40px}}.scrub .r{{right:40px}}
.row{{position:absolute}}
.bar{{position:relative;border-radius:7px;display:flex;align-items:center;padding:0 18px;color:#fff;
 background:linear-gradient(180deg,color-mix(in srgb,var(--c),#fff 22%) 0%,var(--c) 45%,color-mix(in srgb,var(--c),#000 18%) 100%);
 box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 8px 0 color-mix(in srgb,var(--c),#000 40%),0 22px 30px rgba(50,30,10,.28)}}
.bar b{{font:800 18px Inter}}
.dm{{display:flex;align-items:center;gap:10px;font:700 19px Inter;white-space:nowrap}}
.dm em{{width:24px;height:24px;border-radius:6px;background:rgba(255,255,255,.9);box-shadow:inset 0 0 0 5px rgba(0,0,0,.15)}}
.pl{{padding-left:24px}}
.big{{font:800 30px Inter;letter-spacing:-.02em;white-space:nowrap}}.big2{{font:800 28px Inter;letter-spacing:-.02em}}
.chk{{width:34px;height:34px;border-radius:50%;background:#fff;color:{K};display:grid;place-items:center;font:900 20px Inter;margin-right:14px}}
.lbl{{position:absolute;left:40px;font:800 13px Inter;letter-spacing:.12em}}
.badge{{position:absolute;min-width:62px;height:62px;padding:0 12px;border-radius:31px;background:{O};color:#fff;font:800 30px Inter;display:grid;place-items:center;box-shadow:0 5px 0 #8f3510,0 14px 24px rgba(0,0,0,.3);border:3px solid #fff}}
.tag{{position:absolute;padding:8px 14px 8px 22px;border-radius:6px;color:#fff;font:800 17px Inter;white-space:nowrap;box-shadow:0 4px 0 rgba(0,0,0,.25),0 12px 20px rgba(0,0,0,.2)}}
.tag::before{{content:"";position:absolute;left:8px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#F4F0E8}}
.card{{position:absolute;background:#FBFAF6;border-radius:16px;padding:18px;box-shadow:0 2px 0 #d8d1c3,0 24px 40px rgba(70,50,20,.22)}}
.bub .who{{display:flex;align-items:center;gap:10px;font:800 14px Inter;letter-spacing:.04em;text-transform:uppercase;margin-bottom:10px}}
.bub .who i{{width:30px;height:30px;border-radius:50%;background:{K};color:#fff;font:800 12px Inter;font-style:normal;display:grid;place-items:center}}
.bub .who i.ai{{background:{O}}}
.bub .who span{{margin-left:auto;font-weight:500;color:#9A9286;text-transform:none}}
.bub .txt{{font:700 26px/1.25 Inter;letter-spacing:-.02em}}
mark{{background:{K};color:#fff;padding:0 .1em;border-radius:.1em}}mark.o{{background:{O}}}
.ptag{{position:absolute;width:190px;padding:22px 16px 18px;border-radius:10px 10px 10px 10px;background:#F7F3EA;border:2px solid {K};font:800 34px Inter;text-align:center;box-shadow:0 6px 0 #c9c0b0,0 20px 30px rgba(0,0,0,.2)}}
.ptag::before{{content:"";position:absolute;left:50%;top:9px;width:12px;height:12px;margin-left:-6px;border-radius:50%;border:2px solid {K};background:#ECE6DA}}
.ptag small{{display:block;font:600 14px Inter;color:#7d766a;margin-top:4px}}.ptag s{{text-decoration-thickness:4px;text-decoration-color:{O}}}
.ptag.dark{{background:{K};color:#fff;font-size:30px}}.ptag.dark small{{color:#bdb5a7}}
.slot{{position:absolute;top:140px;width:140px;height:170px;border-radius:14px;background:#FBFAF6;box-shadow:0 6px 0 #d0c8b8,0 20px 30px rgba(0,0,0,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.slot small{{font:800 12px Inter;letter-spacing:.12em;color:#8a8275}}.slot b{{font:800 42px Inter;letter-spacing:-.03em}}
.slot.up{{top:96px;background:{O};color:#fff;box-shadow:0 8px 0 #8f3510,0 28px 40px rgba(0,0,0,.28);transform:rotate(-3deg)}}.slot.up small{{color:#ffe1d3}}
.slot em{{font:800 12px Inter;font-style:normal;background:#fff;color:{O};padding:3px 8px;border-radius:4px;text-transform:uppercase;letter-spacing:.1em}}
.flag{{position:absolute;width:3px;height:60px;background:{K}}}.flag::after{{content:"";position:absolute;left:3px;top:0;border-left:30px solid {O};border-top:12px solid transparent;border-bottom:12px solid transparent}}
.cal .calh{{background:{O};color:#fff;font:800 15px Inter;letter-spacing:.12em;padding:12px 16px;border-radius:10px 10px 0 0;margin:-18px -18px 0}}
.cal .calb{{padding:26px 4px 10px}}.cal b{{display:block;font:800 72px Inter;letter-spacing:-.05em}}.cal span{{font:600 18px Inter;color:#7d766a}}
.stamp{{position:absolute;left:230px;top:250px;padding:10px 22px;border:6px solid {O};color:{O};font:900 50px Inter;letter-spacing:.06em;border-radius:12px;transform:rotate(-12deg);background:rgba(244,240,232,.6)}}
.chart{{position:absolute;left:40px;top:40px;width:460px;height:380px}}
.col{{position:absolute;bottom:40px;width:50px;border-radius:6px 6px 2px 2px;background:linear-gradient(90deg,color-mix(in srgb,var(--c),#fff 15%),var(--c));box-shadow:6px 0 0 color-mix(in srgb,var(--c),#000 40%),0 16px 22px rgba(0,0,0,.2)}}
.col span{{position:absolute;top:-30px;left:0;right:0;text-align:center;font:800 20px Inter;color:{K}}}
.base{{position:absolute;left:-10px;right:-10px;bottom:30px;height:10px;border-radius:4px;background:{K}}}
.cut{{position:absolute;top:0;bottom:30px;border-left:2px dashed {O}}}.cut i{{position:absolute;top:-6px;left:6px;background:{O};color:#fff;font:800 13px Inter;font-style:normal;padding:4px 8px;border-radius:4px;white-space:nowrap}}
.key{{position:absolute;left:60px;top:90px;width:420px;height:170px;border-radius:26px;display:grid;place-items:center;color:#fff;font:900 76px Inter;letter-spacing:-.02em;
 background:linear-gradient(180deg,#E8703C,{O} 50%,#B9441A);box-shadow:inset 0 3px 0 rgba(255,255,255,.4),0 16px 0 #7f2e0d,0 40px 50px rgba(0,0,0,.3)}}
.key.big{{font-size:110px;top:70px;height:200px}}
.cbox{{position:absolute;left:60px;top:320px;width:420px;height:58px;border-radius:29px;background:#FBFAF6;border:1px solid #d6cfc1;display:flex;align-items:center;gap:12px;padding:0 10px;font:500 19px Inter;color:#8a8275;box-shadow:0 10px 20px rgba(0,0,0,.12)}}
.cbox i{{width:38px;height:38px;border-radius:50%;background:{K}}}.cbox b{{margin-left:auto;color:{K}}}
{PHONE_CSS}{EXTRA_CSS}</style></head><body>{"".join(frame(i, f) for i, f in enumerate(frames))}</body></html>'''
open(os.path.join(here, "storyboard.html"), "w").write(html)
print("ok", len(frames))
