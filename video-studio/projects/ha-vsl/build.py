"""Heavy Acquisition VSL (16:9) - Heavy Duty style. Builds vsl.html + timeline.json.
Voice: ElevenLabs v4, Atlas (CUFzAnEQmwKo5fWiMylE), 116.96 s. Timings below come from the Scribe transcript.
Usage: python3 build.py && node render.mjs [--preview 0,10,20]"""
import json, os, re

here = os.path.dirname(os.path.abspath(__file__))
END = 119.6
Y, K = "#FFCD11", "#111111"

# ---------------- captions: (start, end, text) ; [..] = yellow box ----------------
CAPS = [
 (0.15, 1.45, "[Excavation] owners."), (1.52, 3.4, "[10 booked calls] in 90 days,"), (3.44, 4.6, "or you [don't pay.]"),
 (4.92, 6.36, "And at the end, we'll show you"), (6.4, 8.64, "the [one search] that brings the jobs."),
 (8.92, 10.2, "Before we promise anything,"), (10.24, 11.32, "here's [proof.]"),
 (11.36, 13.2, "This is our own machinery website,"), (13.28, 14.46, "straight from [Google.]"),
 (14.52, 16.4, "[759] clicks."), (16.44, 18.95, "[19,300] impressions."), (19.04, 21.44, "Average position: [5.9]"),
 (21.52, 24.82, "That turned into [289] buyer inquiries."), (24.88, 25.98, "Even a request for a"),
 (26.04, 27.78, "[500-ton] excavator."), (27.84, 29.58, "Now, your business."), (29.64, 30.86, "Most excavation companies"),
 (30.88, 32.26, "live on [word of mouth.]"), (32.32, 33.26, "Good month."), (33.32, 34.18, "[Slow] month."),
 (34.2, 35.5, "You never really know."), (35.57, 37.13, "Your crew is [standing around.]"),
 (37.16, 38.58, "Your machines are [parked.]"), (38.6, 40.44, "And at home, someone asks:"),
 (40.48, 41.92, "is next month [okay?]"), (42.3, 43.72, "Meanwhile, your [competitor's] trucks"),
 (43.76, 45.02, "drive past your yard,"), (45.04, 47.4, "on the way to jobs that could have been [yours.]"),
 (47.49, 48.86, "So here's our [promise.]"), (48.88, 50.98, "[10 booked calls] in 90 days."),
 (51.04, 52.2, "Or you [don't pay.]"), (52.24, 53.62, "You don't learn marketing."),
 (53.64, 55.06, "You just [take the calls.]"), (55.11, 56.04, "The old way:"),
 (56.08, 57.88, "wait for the phone and [hope.]"), (57.92, 59.96, "The new way, in [3 steps.]"),
 (60.0, 61.55, "One: we build your [website]"), (61.56, 63.56, "for the searches in your area."),
 (63.6, 65.08, "Two: we set up [Google,]"), (65.12, 67.08, "so you show up when people look."),
 (67.12, 68.9, "Three: customers [book a call]"), (69.0, 70.38, "straight into your calendar."),
 (70.4, 72.12, "Live in [7 days.]"), (72.2, 73.72, "And that search we promised?"),
 (73.75, 75.45, "[\"Excavation near me.\"]"), (75.52, 77.32, "People type it [every single day,]"),
 (77.36, 78.52, "in your city."), (78.56, 81.62, "In a minute: the question every owner asks us."),
 (81.87, 83.32, "Picture [90 days] from now."), (83.36, 84.4, "The phone [rings.]"),
 (84.43, 86.0, "Your calendar has [jobs] in it."), (86.03, 87.32, "The crew is [busy.]"),
 (87.33, 88.22, "And for once,"), (88.24, 90.4, "[you pick] the jobs you actually want."),
 (90.48, 92.34, "The question every owner asks:"), (92.36, 93.78, "do I have to do [anything?]"),
 (93.84, 94.38, "[No.]"), (94.4, 96.06, "We build it, we run it,"), (96.08, 97.3, "you [take the calls.]"),
 (97.36, 98.66, "What if it doesn't work?"), (98.68, 99.56, "You [don't pay.]"), (99.6, 100.62, "How fast?"),
 (100.64, 102.2, "Live in [7 days.]"), (102.24, 103.16, "And the price?"), (103.17, 104.36, "It depends on your area,"),
 (104.4, 105.94, "so we go through it on the call."), (106.0, 107.98, "We only take [3 new companies] a month,"),
 (108.04, 110.34, "because we build every system ourselves."), (110.4, 112.6, "Book your [free 15-minute call] below."),
 (112.63, 113.8, "We'll show you how many people"), (113.84, 115.96, "search for [excavation] in your area."),
 (116.0, END, "[Book below.]"),
]

# ---------------- scenes ----------------
# start, chapter label, transition into this scene
SC = []
def scene(start, label, trans, html):
    SC.append(dict(start=start, label=label, trans=trans, html=html))

def a(cls, at, inner="", style="", s0=0.0, anim=""):
    """element with entrance animation at absolute time `at` (scene start s0 subtracted later via --d)"""
    return f'<div class="{cls}" data-at="{at}" style="{style}">{inner}</div>'

ICON = '<img src="assets/logo_badge.png" style="width:100%;height:100%;display:block">'
MACH = re.sub(r'<rect width="200" height="200" rx="28" fill="#FFCD11"/>', '', open(os.path.join(here, "assets", "logo_icon.svg")).read())
MACH = MACH.replace('width="200" height="200"', 'width="100%" height="100%"').replace('#111111', '#8a8a8a').replace('fill="#FFCD11"', 'fill="#1d1d1d"')

def stripes(cls="haz"):
    return f'<div class="{cls}"></div>'

# 0 HOOK ------------------------------------------------------------
scene(0.0, "01 · THE OFFER", "none", f"""
<div class="big k1 slam" data-at="-0.5" style="left:48px;top:92px">EXCAVATION</div>
<div class="big k1 slam y" data-at="-0.2" style="left:48px;top:166px">OWNERS.</div>
<div class="card pop" data-at="1.5" style="left:560px;top:84px;width:350px;height:178px">
  <div class="cl">BOOKED CALLS</div>
  <div class="mega"><span class="cnt" data-at="1.55" data-to="10" data-dur="0.9">10</span></div>
  <div class="sub pop" data-at="2.5" style="left:200px;top:96px;">IN <b>90</b><br>DAYS</div>
</div>
<div class="stamp slam2" data-at="3.55" style="left:560px;top:290px">OR YOU DON'T PAY</div>
<div class="sbar up" data-at="4.95" style="left:48px;top:300px;width:470px">
  <span class="mag"></span><span class="blur">excavation ███ ██</span>
</div>
<div class="tag pop wig" data-at="6.75" style="left:330px;top:276px">THE ONE SEARCH ↓ AT THE END</div>
""")

# 1 PROOF -----------------------------------------------------------
scene(8.65, "02 · THE PROOF", "slash", f"""
<div class="tag pop" data-at="10.2" style="left:48px;top:76px;background:{Y};color:{K}">HERE'S PROOF</div>
<div class="tag2 pop" data-at="10.5" style="left:192px;top:76px">REAL DATA · NOT A MOCKUP</div>
<div class="brow up" data-at="11.3" style="left:48px;top:112px;width:560px;height:290px">
  <div class="bbar"><i></i><i></i><i></i><span>etk machinery website</span></div>
  <div class="bimg" style="background-image:url(assets/site1.jpg)"></div>
  <div class="bimg swap" data-at="13.6" style="background-image:url(assets/gsc.jpg);background-position:23% 0;background-size:230% auto"></div>
  <div class="gsclbl pop" data-at="13.75">GOOGLE SEARCH CONSOLE</div>
</div>
<div class="stat sl" data-at="14.5" style="left:636px;top:112px;--c:#4285F4"><div class="sl1">TOTAL CLICKS</div><div class="sv"><span class="cnt" data-at="14.55" data-to="759" data-dur="1.2">759</span></div></div>
<div class="stat sl" data-at="16.42" style="left:636px;top:210px;--c:#7B3FE4"><div class="sl1">IMPRESSIONS · TOTAL</div><div class="sv"><span class="cnt" data-at="16.47" data-to="19300" data-dur="1.6" data-fmt="comma">19,300</span></div></div>
<div class="stat sl" data-at="19.0" style="left:636px;top:308px;--c:#E8710A"><div class="sl1">AVG. POSITION</div><div class="sv"><span class="cnt" data-at="19.6" data-from="40" data-to="5.9" data-dur="1.4" data-fmt="dec1">5.9</span></div></div>
<div class="tag pop wig" data-at="20.6" style="left:790px;top:330px;background:{Y};color:{K}">PAGE 1</div>
""")

# 2 INQUIRIES -------------------------------------------------------
pings = "".join(f'<div class="ping up" data-at="{22.4 + i*0.32}" style="left:48px;top:{250 + i*38}px"><b>NEW INQUIRY</b><span>buyer · {["machinery","excavator","dozer","loader"][i]}</span></div>' for i in range(4))
scene(21.45, "02 · THE PROOF", "punch", f"""
<div class="mega2 pop" data-at="21.6" style="left:48px;top:70px"><span class="cnt" data-at="22.3" data-to="289" data-dur="1.6">289</span><span class="y">+</span></div>
<div class="cl2 up" data-at="23.5" style="left:54px;top:205px">BUYER INQUIRIES</div>
{pings}
<div class="chat up" data-at="24.85" style="left:380px;top:84px;width:540px;height:270px">
  <div class="chimg" style="background-image:url(assets/lead.jpg);filter:blur(6px) saturate(.6);inset:-12px"></div><div class="priv">CUSTOMER DETAILS HIDDEN</div><div class="kb pop" data-at="25.3" style="left:18px;top:98px">I'm looking for an excavator 500t</div>
  <div class="ring pop" data-at="26.0" style="left:12px;top:92px;width:292px;height:44px"></div>
</div>
<div class="tag pop wig" data-at="26.05" style="left:470px;top:335px;background:{Y};color:{K};font-size:20px">500-TON EXCAVATOR REQUEST</div>
<div class="note pop" data-at="26.4" style="left:700px;top:372px">real inquiry · private info hidden</div>
""")

# 3 PAIN ------------------------------------------------------------
hs = [120, 40, 150, 60, 30, 135, 55, 95]
bars = "".join(f'<div class="vb grow" data-at="{29.7 + i*0.09}" style="left:{70 + i*62}px;height:{h}px;{"background:"+Y if h > 130 else ""}"></div>' for i, h in enumerate(hs))
months = "".join(f'<div class="mo" style="left:{70 + i*62}px">{m}</div>' for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG".split()))
scene(27.75, "03 · THE PROBLEM", "slash", f"""
<div class="h2 slam" data-at="28.3" style="left:48px;top:78px">YOUR BUSINESS<span class="y">?</span></div>
<div class="chart">{bars}{months}</div>
<div class="tag2 pop" data-at="30.9" style="left:600px;top:120px;font-size:16px">WORD OF MOUTH</div>
<div class="tag pop wig" data-at="32.3" style="left:155px;top:150px;background:{Y};color:{K}">GOOD MONTH</div>
<div class="tag pop wig" data-at="33.3" style="left:300px;top:300px;background:#E5484D">SLOW MONTH</div>
<div class="qm pop" data-at="34.25" style="left:700px;top:150px">?</div>
<div class="cl2 up" data-at="34.4" style="left:640px;top:330px;font-size:20px">YOU NEVER REALLY KNOW</div>
""")

# 4 CREW / MACHINES / HOME ------------------------------------------
scene(35.45, "03 · THE PROBLEM", "punch", f"""
<div class="ic up" data-at="35.6" style="left:48px;top:96px"><div class="ico">⛑</div><div class="il">YOUR CREW</div><div class="iv">STANDING AROUND</div><div class="zz">idle</div></div>
<div class="ic up" data-at="37.25" style="left:330px;top:96px"><div class="ico">{MACH}</div><div class="il">YOUR MACHINES</div><div class="iv">PARKED</div><div class="zz">z z z</div></div>
<div class="bub up" data-at="39.5" style="left:612px;top:120px"><div class="bh">HOME</div>Is next month okay?<span class="tm">21:47</span></div>
<div class="bub2 pop" data-at="41.0" style="left:700px;top:240px">…</div>
""")

# 5 COMPETITOR ------------------------------------------------------
scene(42.0, "03 · THE PROBLEM", "slash", f"""
<div class="road"></div>
<div class="yard pop" data-at="42.1" style="left:70px;top:150px"><div class="yh">YOUR YARD</div><div class="ico" style="width:90px;height:90px;opacity:.6">{MACH}</div></div>
<div class="truck drive" data-at="43.3"><div class="tbody">COMPETITOR</div><div class="tcab"></div><i style="left:18px"></i><i style="left:92px"></i><i style="left:150px"></i></div>
<div class="h2 slam" data-at="45.55" style="left:430px;top:300px;font-size:34px">JOBS THAT COULD'VE<br>BEEN <span class="y">YOURS.</span></div>
""")

# 6 PROMISE ---------------------------------------------------------
scene(47.4, "04 · THE PROMISE", "slash", f"""
<div class="seal spin" data-at="47.5" style="left:58px;top:92px"><div class="sealin">GUARANTEE<br><b>10</b>CALLS</div></div>
<div class="big2 slam" data-at="48.88" style="left:380px;top:96px">10 BOOKED CALLS</div>
<div class="big2 slam y" data-at="50.0" style="left:380px;top:160px">IN 90 DAYS.</div>
<div class="stamp slam2" data-at="51.04" style="left:384px;top:232px;font-size:30px">OR YOU DON'T PAY</div>
<div class="row2 up" data-at="52.24" style="left:384px;top:322px"><s>YOU DON'T LEARN MARKETING</s></div>
<div class="row2 up y" data-at="53.64" style="left:384px;top:360px">→ YOU JUST TAKE THE CALLS.</div>
""")

# 7 OLD WAY ---------------------------------------------------------
scene(55.05, "05 · THE PLAN", "punch", f"""
<div class="grey">
<div class="tag2 pop" data-at="55.15" style="left:48px;top:80px;font-size:18px">THE OLD WAY</div>
<div class="phone up" data-at="55.3" style="left:110px;top:120px"><div class="pscr"><div class="pt">Recent calls</div><div class="pz">0</div><div class="pn">new calls today</div></div></div>
<div class="h2 slam" data-at="56.1" style="left:420px;top:150px">WAIT<br>FOR THE PHONE…</div>
<div class="h2 slam" data-at="57.3" style="left:420px;top:280px;color:#777">&amp; HOPE.</div>
</div>
""")

# 8 NEW WAY: 3 STEPS ------------------------------------------------
scene(57.9, "05 · THE PLAN", "slash", f"""
<div class="h3 slam" data-at="58.0" style="left:48px;top:72px">THE NEW WAY · <span class="y">3 STEPS</span></div>
<div class="line grow2" data-at="59.9" style="left:60px;top:136px;width:840px"></div>
<div class="step up" data-at="60.0" style="left:48px;top:112px"><div class="sn">1</div><div class="st">WEBSITE</div><div class="sd">built for the searches in your area</div><div class="simg" style="background-image:url(assets/site2.jpg)"></div></div>
<div class="step up" data-at="63.6" style="left:338px;top:112px"><div class="sn">2</div><div class="st">GOOGLE</div><div class="sd">you show up when people look</div>
  <div class="mres"><div class="mr top"><b>Your Company</b> · Excavation &amp; Site Work<span>★★★★★</span></div><div class="mr">Other contractor</div><div class="mr">Other contractor</div></div></div>
<div class="step up" data-at="67.1" style="left:628px;top:112px"><div class="sn">3</div><div class="st">CALENDAR</div><div class="sd">customers book a call with you</div>
  <div class="slots"><div class="slot">9:00</div><div class="slot pk pop" data-at="68.5">10:30<em>BOOKED</em></div><div class="slot">2:00</div></div></div>
<div class="badge slam2" data-at="70.4" style="left:360px;top:400px">LIVE IN 7 DAYS</div>
""")

# 9 SEARCH ----------------------------------------------------------
scene(72.15, "06 · THE SEARCH", "punch", f"""
<div class="h3 up" data-at="72.2" style="left:48px;top:72px">THE SEARCH WE PROMISED:</div>
<div class="sbar2 up" data-at="72.4" style="left:130px;top:112px"><span class="mag"></span><span class="typ" data-at="73.75" data-text="excavation near me" data-cps="14"></span><span class="caret"></span></div>
<div class="res up" data-at="75.5" style="left:130px;top:190px"><div class="rr top"><div class="r1">#1 · YOUR COMPANY</div><div class="r2">Excavation, grading &amp; site work · Call now</div></div><div class="rr"><div class="r1">Another contractor</div><div class="r2">…</div></div><div class="rr"><div class="r1">Another contractor</div><div class="r2">…</div></div></div>
<div class="tag pop wig" data-at="76.2" style="left:720px;top:200px;background:{Y};color:{K}">EVERY SINGLE DAY</div>
<div class="tag2 pop" data-at="77.4" style="left:740px;top:244px">IN YOUR CITY</div>
<div class="tag2 pop wig" data-at="78.6" style="left:430px;top:370px;font-size:14px;border-color:{Y};color:{Y}">NEXT: THE QUESTION EVERY OWNER ASKS →</div>
""")

# 10 PICTURE --------------------------------------------------------
cal = "".join(f'<div class="cd">{d}</div>' for d in "MON TUE WED THU FRI".split())
jobs = [(0, 0, "Site prep"), (1, 1, "Trenching"), (2, 0, "Grading"), (3, 2, "Foundation dig"), (4, 1, "Driveway"), (1, 2, "Septic"), (3, 0, "Land clearing"), (0, 2, "Demo")]
jb = "".join(f'<div class="job pop" data-at="{84.7 + i*0.18}" style="left:{6 + c*84}px;top:{34 + r*50}px">{n}</div>' for i, (c, r, n) in enumerate(jobs))
scene(81.6, "07 · 90 DAYS FROM NOW", "slash", f"""
<div class="h3 slam" data-at="81.9" style="left:48px;top:72px">PICTURE <span class="y">90 DAYS</span> FROM NOW</div>
<div class="phone up ringing" data-at="83.3" style="left:70px;top:118px"><div class="pscr call"><div class="pt">Incoming call</div><div class="pav">☎</div><div class="pn">New customer</div><div class="pbtn"><i></i><i class="g"></i></div></div></div>
<div class="calw up" data-at="84.4" style="left:330px;top:118px">{cal}{jb}</div>
<div class="tag pop wig" data-at="86.2" style="left:345px;top:310px;background:{Y};color:{K}">CREW: BUSY</div>
<div class="h3 slam" data-at="88.25" style="left:520px;top:340px;font-size:26px">YOU PICK THE JOBS.</div>
""")

# 11 FAQ ------------------------------------------------------------
faq = [(90.5, 93.84, "Do I have to do anything?", "NO. We build it, we run it, you take the calls."),
       (97.36, 98.68, "What if it doesn't work?", "You don't pay."),
       (99.6, 100.64, "How fast?", "Live in 7 days.")]
fq = "".join(f'<div class="fq up" data-at="{q}" style="left:{48 + (i%2)*440}px;top:{110 + (i//2)*150}px"><div class="q">Q · {qq}</div><div class="an wipe" data-at="{an}">{aa}</div></div>' for i, (q, an, qq, aa) in enumerate(faq))
scene(90.4, "08 · QUESTIONS", "slash", f"""
<div class="h3 slam" data-at="90.45" style="left:48px;top:68px">THE QUESTIONS EVERY OWNER ASKS</div>
{fq}
""")

# 12 CTA A: scarcity ------------------------------------------------
rows = "".join(f'<div class="cap-row up" data-at="{106.75 + i*0.22}"><span class="cn">SPOT {i+1}</span><span class="cbar"><i class="grow2" data-at="{106.9 + i*0.22}"></i></span><span class="cs">OPEN</span></div>' for i in range(3))
scene(105.95, "09 · LIMITED SPOTS", "slash", f"""
<div class="h3 slam" data-at="106.0" style="left:48px;top:84px;font-size:34px">ONLY</div>
<div class="only3 slam2" data-at="106.62" style="left:40px;top:108px">3</div>
<div class="h3 slam" data-at="106.88" style="left:200px;top:160px;font-size:40px;line-height:1.02">NEW COMPANIES<br><span class="y">A MONTH.</span></div>
<div class="capbox up" data-at="106.5" style="left:600px;top:96px"><div class="cbh">THIS MONTH</div>{rows}</div>
<div class="why up" data-at="108.0" style="left:48px;top:330px">WHY? <b>WE BUILD EVERY SYSTEM OURSELVES.</b></div>
<div class="uline grow2" data-at="108.6" style="left:48px;top:362px;width:560px"></div>
""")

# 13 CTA B: book ----------------------------------------------------
chk = [(112.63, 'How many people search <span class="y">"excavation"</span> in your area'),
       (113.9, 'Your plan to <span class="y">10 booked calls</span> in 90 days'),
       (115.0, 'No pressure. <span class="y">15 minutes.</span>')]
cl = "".join(f'<div class="chk sl" data-at="{t}" style="top:{238 + i*38}px"><i class="pop" data-at="{t+0.1}">✓</i><span>{x}</span></div>' for i, (t, x) in enumerate(chk))
days = "".join(f'<div class="dd{" on" if i == 2 else ""}"><b>{d}</b>{n}</div>' for i, (d, n) in enumerate([("MON", 8), ("TUE", 9), ("WED", 10), ("THU", 11), ("FRI", 12)]))
scene(110.35, "09 · BOOK YOUR CALL", "punch", f"""
<div class="tag pop" data-at="110.4" style="left:48px;top:74px;background:#FFCD11;color:#111">FREE · 15 MINUTES</div>
<div class="bigcta slam" data-at="110.42" style="left:48px;top:104px">BOOK YOUR<br><span class="y">FREE CALL.</span></div>
<div class="chks">{cl}</div>
<div class="bk up" data-at="110.7" style="left:600px;top:78px">
  <div class="bkh"><div class="bkl">{ICON}</div><div><b>Free 15-min call</b><span>Heavy Acquisition · phone</span></div></div>
  <div class="bkd">{days}</div>
  <div class="bks"><div class="ts">9:00 AM</div><div class="ts pick">10:30 AM</div><div class="ts">2:00 PM</div><div class="ts">4:30 PM</div></div>
  <div class="bkok pop" data-at="112.35">✓ BOOKED</div>
  <div class="cur"></div>
</div>
<div class="bb drop" data-at="115.95" style="left:48px;top:388px"><div class="bbi">BOOK BELOW</div><div class="bba">↓</div></div>
""")

# ---------------- page ----------------
for i, s in enumerate(SC):
    s["end"] = SC[i + 1]["start"] if i + 1 < len(SC) else END
    # convert absolute data-at -> per-scene animation delay
    s["html"] = re.sub(r'data-at="([\d.]+)"', lambda m: f'data-at="{m.group(1)}" style-d="{(float(m.group(1)) - s["start"]) * 1000:.0f}"', s["html"])
    s["html"] = re.sub(r'style-d="(-?\d+)"( style="([^"]*)")?', lambda m: f'style="--d:{m.group(1)}ms;{m.group(3) or ""}"', s["html"])

def cap_html(c):
    st, en, txt = c
    parts = re.split(r"(\[[^\]]+\])", txt)
    words = []
    for p in parts:
        if not p: continue
        hl = p.startswith("[")
        for w in p.strip("[]").split():
            words.append((w, hl))
    n = len(words); span = max(0.3, (en - st) * 0.8)
    out = []
    for k, (w, hl) in enumerate(words):
        t = st + span * k / max(1, n)
        out.append(f'<span class="w{" hlw" if hl else ""}" data-t="{t:.2f}">{w}</span>')
    return f'<div class="cap" data-s="{st}" data-e="{en}">{" ".join(out)}</div>'

CSS = open(os.path.join(here, "style.css")).read()
JS = open(os.path.join(here, "engine.js")).read()
sections = "\n".join(f'<section class="sc" data-s="{s["start"]}" data-e="{s["end"]}" data-tr="{s["trans"]}" data-label="{s["label"]}">'
                     f'<div class="bgn">{i+1:02d}</div><div class="cam"><div class="vis">{s["html"]}</div></div></section>' for i, s in enumerate(SC))
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="stage">
 <div class="bg"></div>
 {sections}
 <header><div class="logo">{ICON}</div><div class="brand"><span>HEAVY</span><b>ACQUISITION</b></div><div id="chap"></div></header>
 <div class="topstripe"></div>
 <div id="caps">{"".join(cap_html(c) for c in CAPS)}</div>
 <div id="prog"><i></i></div>
 <div id="slash"><div class="s1"></div><div class="s2"></div></div>
 <div id="flash"></div>
</div>
<script>window.END={END};{JS}</script></body></html>"""
open(os.path.join(here, "vsl.html"), "w").write(html)
json.dump(dict(fps=30, duration=END, w=1920, h=1080, cuts=[s["start"] for s in SC[1:]], trans=[s["trans"] for s in SC[1:]]),
          open(os.path.join(here, "timeline.json"), "w"))
print("scenes", len(SC), "caps", len(CAPS), "dur", END)
