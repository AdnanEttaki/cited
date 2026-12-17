"""Swiss German VSL storyboard (16:9, paper style, Heavy Acquisition Schweiz brand: cream grid + orange).
Same design language as storyboards/paper-data (DM setter), re-laid out for 960x540 design units (render zoom 2 -> 1920x1080).
Loops: L1 opens F3 ("die eine Google-Suche") -> closes F14; L2 opens F15 ("die Frage, die jeder stellt") -> closes F17.
Usage: python3 build.py && node shoot.mjs -> storyboard.jpg + frames/frame_XX.png"""
import os

here = os.path.dirname(os.path.abspath(__file__))
O, T, M, A, K = "#D8541E", "#1E9E95", "#D9257E", "#F2A33A", "#1B1B1B"
CHAPTERS = ["HOOK", "BEWEIS", "PROBLEM", "SYSTEM", "FRAGEN", "TERMIN"]


def bar(w, color, h=46, inner=""):
    return f'<div class="bar" style="width:{w}px;height:{h}px;--c:{color}">{inner}</div>'


def card(html, x, y, w, rot=0, extra=""):
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">{html}</div>'


def tag(txt, color, x, y, rot=0, cls=""):
    return f'<div class="tag {cls}" style="left:{x}px;top:{y}px;background:{color};transform:rotate({rot}deg)">{txt}</div>'


def search(q, x, y, w=520, blur=False):
    qq = f'<span class="{"blur" if blur else ""}">{q}</span>'
    return (f'<div class="srch" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<i class="g">G</i>{qq}<b class="cur"></b><em>&#9906;</em></div>')


def handy(rows, x, y, rot=-3, title="Heute"):
    """Neutral dark phone (no app logos) showing notification cards. rows: list of (icon_color, title, text, hl)."""
    items = "".join(
        f'<div class="nt{" hln" if hl else ""}" style="--i:{i}"><i style="background:{c}"></i><div><b>{t}</b><span>{s}</span></div></div>'
        for i, (c, t, s, hl) in enumerate(rows))
    return (f'<div class="hy" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)"><div class="hs">'
            f'<div class="hsb"><b>9:41</b><span class="isl"></span></div><div class="clk">{title}</div>{items}</div></div>')


def chat(msgs, x, y, w=330, rot=2, name="Garage Muster · Chat"):
    """Website chatbot widget (generic, no brand)."""
    rows = "".join(f'<div class="cm {s}" style="--i:{i}"><p>{t}</p></div>' for i, (s, t) in enumerate(msgs))
    return (f'<div class="cw" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'
            f'<div class="cwh"><i></i><b>{name}</b><small>KI-Assistent · online</small></div>{rows}'
            f'<div class="cwi">Nachricht schreiben…<b>&#10148;</b></div></div>')


MOUNT = ('<svg class="mt" viewBox="0 0 900 300" preserveAspectRatio="none">'
         '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FA6C9"/><stop offset="1" stop-color="#CFE3EE"/></linearGradient>'
         '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9B66B"/><stop offset="1" stop-color="#F6D9A4"/></linearGradient></defs>'
         '<rect width="900" height="300" fill="url(#sky)"/>'
         '<path d="M0 210 L120 120 L210 170 L330 70 L450 160 L560 95 L700 175 L800 120 L900 160 V300 H0Z" fill="url(#gold)"/>'
         '<path d="M330 70 L370 105 L345 100 L320 112Z M560 95 L600 128 L575 122 L548 132Z" fill="#fff"/>'
         '<path d="M0 240 Q450 205 900 235 V300 H0Z" fill="#F4F6F7"/>'
         + "".join(f'<rect x="{60 + k * 95}" y="{232 - k}" width="7" height="34" fill="#4a3b2e" transform="rotate(-8 {60 + k * 95} 250)"/>' for k in range(9))
         + '</svg>')

frames = []


def F(ch, label, right, num, vis, cap, note=""):
    frames.append(dict(ch=ch, label=label, right=right, num=num, vis=vis, cap=cap, note=note))


# ---------------- HOOK ----------------
F(0, "Betriebe im Rheintal", "0:00", "?",
  '<div class="photo"><img class="pimg" src="assets/stgallen_winter.jpg"></div>'
  '<div class="hero">SIND FEHLENDE AUFTRÄGE DAS, WAS<br><span class="hlo">IHREN BETRIEB BREMST?</span></div>',
  'Sind fehlende Aufträge das, was <span class="hlo">Ihren Betrieb bremst?</span>')

F(0, "Das Angebot", "0:04", "0",
  '<div class="key" style="left:60px;top:50px;width:440px;font-size:56px;line-height:1;text-align:center">GRATIS<br>WEBSITE</div>'
  '<div class="stamp" style="left:560px;top:100px">IN 7 TAGEN<br>FERTIG</div>'
  + tag("gehört Ihnen", T, 110, 250, -4) + tag("unverbindlich", K, 560, 250, 3),
  'Ihre neue Website – <span class="hl">gratis.</span> In <span class="hlo">7 Tagen</span> fertig.')

F(0, "Loop 1 · offen", "0:08", "1",
  search("&#9608;&#9608;&#9608;&#9608;&#9608; in der &#9608;&#9608;&#9608;&#9608;", 210, 90, 540, blur=True)
  + '<div class="qm" style="left:770px;top:40px">?</div>'
  + tag("am Ende des Videos", O, 300, 190, -3),
  'Am Ende: <span class="hl">die eine Google-Suche,</span> die im Rheintal Aufträge bringt.')

# ---------------- BEWEIS ----------------
proof = "".join(
    f'<div class="lbl" style="top:{14 + i * 92}px">{lb}</div><div class="row" style="top:{36 + i * 92}px;left:-20px">'
    f'{bar(w, c, 56, inner=f"<span class=big data-count>{v}</span>")}</div>'
    for i, (lb, v, w, c) in enumerate([("KLICKS AUS GOOGLE", "759", 430, K), ("MAL GESEHEN", "19'300", 620, T), ("ANFRAGEN VON KÄUFERN", "289", 520, O)]))
F(1, "Beweis · eigener Maschinenbetrieb", "Google Search Console", "289",
  proof + card('<div class="shot"><b>Search Console</b><span>Ø Position 5.9 · CTR 3.9%</span><i></i><i></i><i></i></div>', 660, 40, 250, 4)
  + tag("echte Daten", K, 700, 250, -5),
  'Unser eigener Maschinenbetrieb: <span class="hlo">289 Anfragen</span> über Google.')

# ---------------- PROBLEM ----------------
mo = [70, 30, 80, 25, 60, 20]
cols = "".join(f'<div class="col" style="left:{60 + i * 88}px;height:{v * 2.6}px;--c:{K if v > 50 else M}"><span>{m}</span></div>'
               for i, (v, m) in enumerate(zip(mo, "JAN FEB MÄR APR MAI JUN".split())))
F(2, "Mund-zu-Mund", "0:30", "~",
  f'<div class="chart" style="left:60px;width:560px">{cols}<div class="base"></div></div>'
  + tag("guter Monat", K, 640, 80, -4) + tag("ruhiger Monat", M, 660, 160, 3) + tag("?", A, 820, 230, 8),
  'Mund-zu-Mund funktioniert – <span class="hl">bis es ruhiger wird.</span>', "Beispielwerte")

F(2, "Ein Kunde sucht Sie", "0:36", "2",
  card('<div class="res"><b>Ihr Betrieb</b><span class="no">Keine Website</span><span>★★☆☆☆ · 2 Bewertungen</span></div>', 80, 50, 330, -3)
  + card('<div class="res"><b>Die Konkurrenz</b><span class="yes">Website · Anfrage-Button</span><span>★★★★★ · viele Bewertungen</span></div>', 520, 90, 340, 3)
  + '<div class="arrow" style="left:420px;top:150px">&#10230;</div>' + tag("Klick", O, 440, 230, -6),
  'Er klickt weiter – <span class="hlo">zur Konkurrenz.</span>', "Beispiel")

F(2, "Auf der Baustelle", "0:42", "3",
  handy([(M, "Verpasster Anruf", "079 ••• •• •• · vor 2 Min.", True), (M, "Verpasster Anruf", "078 ••• •• •• · vor 1 Std.", False),
         (M, "Verpasster Anruf", "071 ••• •• •• · gestern", False)], 330, -6, -3)
  + '<div class="badge" style="left:600px;top:10px">3</div>' + tag("ruft den Nächsten an", K, 620, 260, 4),
  'Auf der Baustelle? <span class="hl">Dann ist der Auftrag weg.</span>', "Beispiel")

# ---------------- SYSTEM ----------------
steps = "".join(
    f'<div class="row" style="top:{24 + i * 96}px;left:{60 + i * 40}px">{bar(560, c, 70, inner=f"<span class=chk>{n}</span><span class=big2>{t}</span>")}</div>'
    for i, (n, t, c) in enumerate([("1", "Kein Anruf geht mehr verloren", M), ("2", "Google findet Sie", O), ("3", "Jede Anfrage aufs Handy", K)]))
F(3, "Ehrlich gesagt", "0:50", "0",
  card('<div class="gp"><small>NUR WEBSITE</small><b>Ihr Betrieb</b><span>schöne Seite · aber keiner ruft an</span>'
       '<div class="gb"><u class="off">0 Anrufe</u><u class="off">0 Anfragen</u></div></div>', 70, 40, 340, -3, "filter:grayscale(1);opacity:.85")
  + '<div class="arrow" style="left:430px;top:120px">&#10230;</div>'
  + '<div class="key" style="left:540px;top:70px;width:360px;font-size:40px;line-height:1.05;text-align:center">RHEINTALER<br>AUFTRAGS-<br>SYSTEM</div>'
  + tag("Website allein reicht nicht", M, 90, 260, -3),
  'Eine Website allein <span class="hl">bringt noch keine Anrufe.</span>')

F(3, "Der neue Weg · Loop 2 offen", "0:56", "3",
  steps + tag("gleich: die Frage, die jeder stellt", A, 640, 150, 4)
  + '<div class="qm" style="left:830px;top:20px;font-size:90px">?</div>',
  'Gleich: die Frage, die <span class="hl">jeder</span> stellt. Zuerst: <span class="hlo">3 Schritte.</span>')

F(3, "Schritt 1 · ab Tag 1", "0:56", "1",
  handy([(M, "Verpasster Anruf", "079 ••• •• •• · gerade eben", False),
         (T, "SMS automatisch gesendet", "«Danke für Ihren Anruf! Wir sind gerade bei der Arbeit und rufen Sie heute noch zurück.»", True)], 130, -6, -3)
  + '<div class="stamp" style="left:560px;top:60px">AB TAG 1</div>' + tag("kein Kunde geht verloren", K, 560, 230, 4),
  'Ab Tag 1: Jeder verpasste Anruf bekommt <span class="hlo">sofort ein SMS.</span>', "Beispiel")

F(3, "Schritt 2 · Google findet Sie", "1:01", "★",
  handy([(A, "SMS · Garage Muster", "Danke für Ihren Besuch! Hätten Sie 30 Sekunden für eine Google-Bewertung?", True)], 120, -6, -3, "Nach dem Auftrag")
  + '<div class="stars">★★★★★</div>' + tag("automatisch", O, 650, 250, -4),
  'Neue Bewertungen jede Woche – <span class="hlo">Google findet Sie.</span>', "Beispiel")

F(3, "Schritt 3 · KI-Chatbot", "1:06", "24",
  chat([("in", "Haben Sie am Samstag offen?"), ("bot", "Ja, Samstag 8–12 Uhr. Soll ich Ihnen einen Termin eintragen?"),
        ("in", "Gerne, 9 Uhr."), ("bot", "Eingetragen ✓ Der Inhaber meldet sich kurz bei Ihnen.")], 300, 0, 360, -2)
  + tag("rund um die Uhr", T, 690, 70, 5) + tag("auch um 22 Uhr", K, 90, 200, -5),
  'Der Chatbot antwortet <span class="hl">rund um die Uhr.</span>', "Beispiel")

F(3, "Schritt 3 · Aufs Handy", "1:11", "7",
  handy([(O, "Neue Anfrage · Website", "Offerte für Gartenpflege in Altstätten", True), (T, "Chatbot", "Termin Samstag 9:00 eingetragen", False)], 120, -6, -3)
  + card('<div class="cal"><div class="calh">LIVE IN</div><div class="calb"><b>7 Tagen</b><span>Website · Chatbot · Google</span></div></div>', 560, 40, 300, 3)
  + '<div class="stamp" style="left:610px;top:230px;font-size:34px">LIVE</div>',
  '…und jede Anfrage landet <span class="hl">sofort auf Ihrem Handy.</span>', "Beispiel")

# ---------------- OUTCOME (what they get, visual) ----------------
SITE = ('<div class="site"><div class="snav"><b>GARAGE MUSTER</b><span>Service · Reparatur · Reifen</span><em>079 ••• •• ••</em></div>'
        '<div class="shero"><h3>Ihre Garage<br>im Rheintal.</h3><p>Service, Reparatur und Reifenwechsel – schnell und fair.</p>'
        '<div class="sbtn"><u>Jetzt anrufen</u><u class="o">Offerte anfragen</u></div></div>'
        '<div class="srev">★★★★★ <span>Google-Bewertungen</span></div></div>')
F(3, "Teil des Systems · Website", "1:10", "1",
  f'<div class="lap"><div class="lscr">{SITE}</div><div class="lbase"></div></div>'
  f'<div class="mph"><div class="mscr">{SITE}</div></div>'
  '<div class="botb">Hallo! 👋 Wie kann ich helfen?</div>'
  + tag("Ihre Fotos · Ihre Texte", K, 40, 250, -4) + tag("gratis · gehört Ihnen", O, 690, 6, 5),
  'Die Website mit Ihren Fotos – <span class="hl">gratis.</span> Sie gehört Ihnen.', "Beispiel")

F(3, "Vorher · Nachher", "1:16", "↑",
  card('<div class="gp"><small>VORHER</small><b>Ihr Betrieb</b><span>★★☆☆☆ · 2 Bewertungen</span>'
       '<div class="gb"><u class="off">Website</u><u class="off">Anfrage</u><u>Anrufen</u></div></div>', 70, 30, 330, -3,
       "filter:grayscale(1);opacity:.85")
  + '<div class="arrow" style="left:420px;top:110px">&#10230;</div>'
  + card('<div class="gp"><small class="o">NACHHER</small><b>Ihr Betrieb</b><span>★★★★★ · neue Bewertungen jede Woche</span>'
         '<div class="gb"><u class="on">Website</u><u class="on">Anfrage</u><u class="on">Anrufen</u></div></div>', 520, 50, 370, 3)
  + tag("gefunden", T, 760, 0, 6) + tag("mehr Anrufe", O, 560, 260, -4),
  'Vorher unsichtbar. <span class="hlo">Nachher gefunden.</span>', "Beispiel")

GETS = [("SMS bei verpasstem Anruf", M), ("KI-Chatbot rund um die Uhr", T), ("Google-Profil optimiert", O),
        ("Bewertungs-SMS automatisch", A), ("Website mit Ihren Fotos", K), ("Anfragen sofort aufs Handy", T)]
gets = "".join(
    f'<div class="row" style="top:{4 + (i % 3) * 92}px;left:{40 + (i // 3) * 440}px">{bar(420, c, 64, inner=f"<span class=chk>&#10003;</span><span class=big3>{t}</span>")}</div>'
    for i, (t, c) in enumerate(GETS))
F(3, "Das Rheintaler Auftrags-System", "1:22", "6",
  gets + tag("alles erledigt für Sie", K, 360, 280, -3),
  'Alles erledigt. <span class="hl">Sie nehmen nur die Anrufe.</span>')

# ---------------- LOOP 1 CLOSE ----------------
pins = "".join(f'<div class="pin sm" style="left:{x}px;top:{y}px"><b>{n}</b></div>'
               for n, x, y in [("Oberriet", 640, 60), ("Kriessern", 720, 130), ("Altstätten", 560, 170), ("Widnau", 780, 210), ("Heerbrugg", 660, 250)])
F(3, "Loop 1 · geschlossen", "1:14", "G",
  search("Garage in der Nähe", 60, 70, 470) + search("Coiffeur Altstätten", 90, 150, 470) + search("Gärtner Oberriet", 60, 230, 470)
  + '<div class="map"></div>' + pins,
  '„[Ihr Beruf] <span class="hlo">in der Nähe"</span> – jeden Tag, im Rheintal.')

# ---------------- FRAGEN ----------------
F(4, "Loop 2 · geschlossen", "1:32", "0",
  card('<div class="q sm">Muss ich<br><b>etwas tun?</b></div>', 140, 40, 320, -3)
  + '<div class="stamp" style="left:540px;top:80px;font-size:80px">NEIN</div>'
  + tag("wir richten alles ein", K, 240, 270, -2),
  'Muss ich etwas tun? <span class="hl">Nein.</span> Wir richten alles ein.')

GUAR = [("7 Tage", "In 7 Tagen live – sonst ist der erste Monat gratis.", T),
        ("90 Tage", "Keine neuen Anfragen? Wir arbeiten gratis weiter, bis sie kommen.", O),
        ("0 Bindung", "Monatlich kündbar. Keine Mindestlaufzeit.", K)]
guar = "".join(card(f'<div class="gu"><b style="color:{c}">{h}</b><span>{t}</span></div>', 40 + i * 300, 20 + (i % 2) * 30, 270, (-3, 2, -2)[i])
               for i, (h, t, c) in enumerate(GUAR))
F(4, "Unsere Garantien", "1:36", "0",
  guar + tag("wenn Sie mit dem System weitermachen", M, 260, 270, -3),
  'Kommen keine Anfragen, <span class="hlo">arbeiten wir gratis weiter.</span>', "Bedingungen im Gespräch")

F(4, "Keine Bindung", "1:42", "1",
  '<div class="lbl" style="top:40px">VERTRAG</div>'
  f'<div class="row" style="top:66px;left:-20px">{bar(300, T, 74, inner="<span class=big>monatlich</span>")}</div>'
  '<div class="lbl" style="top:180px">PREIS</div>'
  f'<div class="row" style="top:206px;left:-20px">{bar(560, K, 74, inner="<span class=big2>im Gespräch – offen, ohne Druck</span>")}</div>'
  + tag("kündbar", O, 340, 70, -4),
  'Monatlich kündbar. Den Preis besprechen wir <span class="hlo">im Gespräch.</span>')

# ---------------- TERMIN ----------------
VIL = [("GARAGE", "Oberriet"), ("COIFFEUR", "Altstätten"), ("GARTENBAU", "Widnau"), ("SCHREINEREI", "Kriessern"), ("MALER", "Heerbrugg")]
slots = "".join(f'<div class="slot" style="left:{80 + i * 164}px"><small>{b}</small><b>1</b><span class="sv">{g}</span><em>frei</em></div>' for i, (b, g) in enumerate(VIL))
F(5, "Nur 5 gratis Websites pro Monat", "1:48", "5",
  slots + tag("nur 5 pro Monat · 1 pro Branche und Gemeinde", M, 200, 255, -3),
  'Nur <span class="hlo">5 gratis Websites</span> pro Monat.', "Beispiel")

F(5, "Ihr nächster Schritt", "1:55", "→",
  '<div class="photo dim"><img class="pimg" src="assets/stgallen_winter.jpg"></div>'
  '<div class="key" style="left:200px;top:60px;width:560px;font-size:56px;text-align:center">GRATIS WEBSITE SICHERN</div>'
  '<div class="sub" style="left:200px;right:auto;width:560px;top:240px;font-size:17px;line-height:1.35;text-align:center">Gratis 15-Min.-Gespräch:<br>Ihre neue Website + Google-Check live</div>',
  'Buchen Sie unten Ihr <span class="hlo">gratis 15-Min.-Gespräch.</span>')

N = len(frames)


def frame(i, f):
    chaps = "".join(f'<span class="{"on" if j == f["ch"] else "done" if j < f["ch"] else ""}">{c}</span>' for j, c in enumerate(CHAPTERS))
    prog = 40 + (i / (N - 1)) * 880
    note = f'<small class="l">{f["note"]}</small>' if f["note"] else ""
    return f'''<section class="fr">
<div class="num">{f["num"]}</div>
<header><div class="rule"></div><span>{f["label"]}</span><em>{f["right"]}</em></header>
<div class="vis">{f["vis"]}</div>
<div class="cap">{f["cap"]}</div>
<div class="scrub"><div class="line"></div><div class="prog" style="width:{prog - 40}px"></div><div class="knob" style="left:{prog - 8}px"></div>
<div class="chs">{chaps}</div>{note}<small class="r">Szene {i + 1} / {N}</small></div>
</section>'''


CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1a1a1a;font-family:Inter,sans-serif;width:3912px;padding:12px;display:grid;grid-template-columns:repeat(4,960px);gap:4px}}
.fr{{position:relative;width:960px;height:540px;overflow:hidden;color:{K};background:radial-gradient(120% 90% at 50% 40%,#F4F0E8 0%,#ECE6DA 70%,#E2DBCD 100%)}}
.fr::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.035) 0 1px,transparent 1px 36px),repeating-linear-gradient(90deg,rgba(0,0,0,.035) 0 1px,transparent 1px 36px)}}
.num{{position:absolute;right:-10px;bottom:-90px;font:800 340px/1 Inter;letter-spacing:-.06em;color:rgba(60,45,25,.06);white-space:nowrap}}
header{{position:absolute;left:40px;right:40px;top:30px;border-top:1px solid {K};padding-top:8px;display:flex;justify-content:space-between;font:800 12px Inter;letter-spacing:.08em;text-transform:uppercase}}
header .rule{{position:absolute;left:0;top:-3px;width:46px;height:5px;background:{K}}}header em{{font-style:normal}}
.vis{{position:absolute;left:0;right:0;top:70px;height:320px}}
.cap{{position:absolute;left:40px;right:40px;top:398px;font:800 36px/1.1 Inter;letter-spacing:-.035em}}
.cap .hl,.cap .hlo,.hero .hlo{{color:#fff;background:{K};padding:0 .12em;border-radius:.08em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.cap .hlo,.hero .hlo{{background:{O}}}
.scrub{{position:absolute;left:0;right:0;top:494px;height:40px;font:700 10px Inter;color:#6D665B}}
.scrub .line{{position:absolute;left:40px;right:40px;top:0;height:2px;background:#bdb5a7}}
.scrub .prog{{position:absolute;left:40px;top:-1px;height:4px;background:{O}}}
.scrub .knob{{position:absolute;top:-7px;width:16px;height:16px;border-radius:50%;background:{K};box-shadow:0 3px 6px rgba(0,0,0,.3)}}
.chs{{position:absolute;left:40px;right:40px;top:12px;display:flex;justify-content:space-between;letter-spacing:.12em}}
.chs .on{{color:{O}}}.chs .done{{color:{K}}}
.scrub small{{position:absolute;top:28px;font:500 9px Inter}}.scrub .l{{left:40px}}.scrub .r{{right:40px}}
.row{{position:absolute}}
.bar{{position:relative;border-radius:7px;display:flex;align-items:center;padding:0 18px 0 60px;color:#fff;
 background:linear-gradient(180deg,color-mix(in srgb,var(--c),#fff 22%) 0%,var(--c) 45%,color-mix(in srgb,var(--c),#000 18%) 100%);
 box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 8px 0 color-mix(in srgb,var(--c),#000 40%),0 22px 30px rgba(50,30,10,.28)}}
.big{{font:800 30px Inter;letter-spacing:-.02em;white-space:nowrap}}.big2{{font:800 24px Inter;letter-spacing:-.02em;white-space:nowrap}}
.chk{{width:36px;height:36px;border-radius:50%;background:#fff;color:{K};display:grid;place-items:center;font:900 19px Inter;margin-right:14px;flex:none}}
.lbl{{position:absolute;left:60px;font:800 12px Inter;letter-spacing:.12em}}
.badge{{position:absolute;min-width:56px;height:56px;padding:0 12px;border-radius:28px;background:{M};color:#fff;font:800 28px Inter;display:grid;place-items:center;box-shadow:0 5px 0 #8a1450,0 14px 24px rgba(0,0,0,.3);border:3px solid #fff}}
.tag{{position:absolute;padding:7px 13px 7px 21px;border-radius:6px;color:#fff;font:800 16px Inter;white-space:nowrap;box-shadow:0 4px 0 rgba(0,0,0,.25),0 12px 20px rgba(0,0,0,.2)}}
.tag::before{{content:"";position:absolute;left:8px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#F4F0E8}}
.card{{position:absolute;background:#FBFAF6;border-radius:16px;padding:18px;box-shadow:0 2px 0 #d8d1c3,0 24px 40px rgba(70,50,20,.22)}}
.photo{{position:absolute;left:40px;right:40px;top:0;height:300px;border-radius:14px;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.25)}}
.photo .pimg{{width:100%;height:100%;object-fit:cover;object-position:center 40%;display:block}}.photo::before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,0) 60%);z-index:1}}.photo .mt{{width:100%;height:100%;display:block}}.photo.sm{{right:auto;width:440px}}.photo.dim::after{{content:"";position:absolute;inset:0;background:rgba(27,27,27,.45)}}
.photo .pl{{position:absolute;left:12px;bottom:10px;background:rgba(0,0,0,.6);color:#fff;font:700 11px Inter;letter-spacing:.06em;padding:5px 9px;border-radius:5px}}
.hero{{position:absolute;left:70px;right:70px;top:46px;text-align:center;color:#fff;font:900 44px/1.08 Inter;letter-spacing:-.035em;text-shadow:0 3px 14px rgba(0,0,0,.45)}}
.hero .hlo{{display:inline-block;margin-top:8px;padding:2px 14px;text-shadow:none}}
.key{{position:absolute;height:150px;border-radius:24px;display:grid;place-items:center;color:#fff;font:900 76px Inter;letter-spacing:-.02em;
 background:linear-gradient(180deg,#E8703C,{O} 50%,#B9441A);box-shadow:inset 0 3px 0 rgba(255,255,255,.4),0 14px 0 #7f2e0d,0 36px 46px rgba(0,0,0,.3)}}
.sub{{position:absolute;left:0;right:0;top:250px;text-align:center;color:#fff;font:700 18px Inter}}
.stamp{{position:absolute;padding:8px 20px;border:6px solid {O};color:{O};font:900 30px/1.1 Inter;letter-spacing:.04em;border-radius:12px;transform:rotate(-10deg);background:rgba(244,240,232,.7);text-align:center}}
.srch{{position:absolute;height:58px;border-radius:29px;background:#fff;border:1px solid #d6cfc1;display:flex;align-items:center;gap:14px;padding:0 20px;font:600 22px Inter;box-shadow:0 8px 0 #d0c8b8,0 20px 30px rgba(0,0,0,.15)}}
.srch .g{{font:900 24px Inter;font-style:normal;color:#4285F4}}.srch em{{margin-left:auto;font-style:normal;color:#9A9286}}
.srch .cur{{width:2px;height:26px;background:{K};margin-left:-10px}}.blur{{filter:blur(5px);color:#555}}
.qm{{position:absolute;width:120px;height:120px;border-radius:50%;background:{A};color:#fff;font:900 84px/120px Inter;text-align:center;box-shadow:0 8px 0 #a86a16,0 24px 34px rgba(0,0,0,.25);transform:rotate(10deg)}}
.lt{{display:flex;gap:14px;align-items:center}}.lt i{{width:52px;height:52px;border-radius:12px;background:{O};color:#fff;font:900 28px/52px Inter;font-style:normal;text-align:center}}
.lt b{{display:block;font:900 30px Inter;letter-spacing:-.02em}}.lt span{{font:600 15px Inter;color:#7d766a}}
.pin{{position:absolute;width:40px;height:40px;border-radius:50% 50% 50% 0;background:{O};transform:rotate(-45deg);box-shadow:0 6px 12px rgba(0,0,0,.3)}}
.pin b{{position:absolute;left:40px;top:-14px;transform:rotate(45deg);transform-origin:left;background:{K};color:#fff;font:800 13px Inter;padding:4px 8px;border-radius:4px;white-space:nowrap}}
.pin.sm{{width:26px;height:26px}}.pin.sm b{{left:26px;top:-12px;font-size:11px}}
.map{{position:absolute;left:540px;top:20px;width:380px;height:290px;border-radius:16px;background:linear-gradient(135deg,#E3EADF,#D5DFD0);box-shadow:inset 0 0 0 1px #c8cfc0,0 16px 30px rgba(0,0,0,.15)}}
.map::after{{content:"";position:absolute;left:200px;top:0;width:22px;height:290px;background:#8EC3DC;transform:skewX(-12deg);opacity:.8}}
.shot b{{display:block;font:800 16px Inter}}.shot span{{display:block;font:600 12px Inter;color:#7d766a;margin:4px 0 12px}}
.shot i{{display:block;height:10px;border-radius:5px;background:linear-gradient(90deg,#4285F4 60%,#ddd 60%);margin-top:8px}}.shot i:nth-child(4){{width:80%}}.shot i:nth-child(5){{width:55%}}
.chart{{position:absolute;top:0;height:300px}}
.col{{position:absolute;bottom:34px;width:58px;border-radius:6px 6px 2px 2px;background:linear-gradient(90deg,color-mix(in srgb,var(--c),#fff 15%),var(--c));box-shadow:6px 0 0 color-mix(in srgb,var(--c),#000 40%),0 16px 22px rgba(0,0,0,.2)}}
.col span{{position:absolute;bottom:-30px;left:0;right:0;text-align:center;font:800 13px Inter;color:{K};letter-spacing:.08em}}
.base{{position:absolute;left:30px;right:-20px;bottom:26px;height:8px;border-radius:4px;background:{K}}}
.res b{{display:block;font:900 24px Inter;margin-bottom:8px}}.res span{{display:block;font:600 15px Inter;color:#5d564b;margin-top:4px}}
.res .no{{color:{M};font-weight:800}}.res .yes{{color:{T};font-weight:800}}
.arrow{{position:absolute;font:900 70px Inter;color:{O}}}
.hy{{position:absolute;width:280px;height:300px;border-radius:36px;background:#0b0b0b;padding:8px;box-shadow:inset 0 0 0 2px #2b2b2b,0 30px 50px rgba(50,30,10,.35),0 6px 0 #1a1a1a}}
.hs{{width:100%;height:100%;border-radius:29px;overflow:hidden;background:linear-gradient(180deg,#2c3e50,#1b2631);color:#fff;padding:0 12px}}
.hsb{{height:28px;display:flex;align-items:center;font:700 11px Inter;position:relative}}.hsb .isl{{position:absolute;left:50%;top:6px;width:70px;height:18px;margin-left:-35px;border-radius:10px;background:#000}}
.clk{{font:800 22px Inter;text-align:center;margin:6px 0 10px;letter-spacing:-.02em}}
.nt{{display:flex;gap:10px;align-items:flex-start;background:rgba(255,255,255,.14);border-radius:14px;padding:10px;margin-bottom:8px;backdrop-filter:blur(6px)}}
.nt i{{width:26px;height:26px;border-radius:7px;flex:none}}.nt b{{display:block;font:800 13px Inter}}.nt span{{display:block;font:500 12px/1.3 Inter;color:#dfe6ec}}
.nt.hln{{box-shadow:0 0 0 2.5px {A},0 0 22px rgba(242,163,58,.55)}}
.stars{{position:absolute;left:470px;top:70px;font:900 74px Inter;color:{A};letter-spacing:4px;text-shadow:0 6px 0 #a86a16,0 18px 26px rgba(0,0,0,.2)}}
.cw{{position:absolute;background:#FBFAF6;border-radius:18px;overflow:hidden;box-shadow:0 2px 0 #d8d1c3,0 24px 40px rgba(70,50,20,.25)}}
.cwh{{background:{K};color:#fff;padding:10px 14px;display:flex;align-items:center;gap:10px}}.cwh i{{width:26px;height:26px;border-radius:50%;background:{T}}}
.cwh b{{font:800 13px Inter}}.cwh small{{margin-left:auto;font:600 10px Inter;color:#9fe0d9}}
.cm{{display:flex;padding:5px 12px}}.cm.in{{justify-content:flex-end}}
.cm p{{max-width:80%;padding:8px 12px;border-radius:14px;font:600 13px/1.3 Inter}}.cm.in p{{background:#E5DFD3}}.cm.bot p{{background:{T};color:#fff}}
.cwi{{margin:8px 12px 12px;padding:9px 14px;border-radius:18px;border:1px solid #d6cfc1;font:500 12px Inter;color:#9A9286;display:flex}}.cwi b{{margin-left:auto;color:{K}}}
.cal .calh{{background:{O};color:#fff;font:800 13px Inter;letter-spacing:.12em;padding:10px 16px;border-radius:10px 10px 0 0;margin:-18px -18px 0}}
.cal .calb{{padding:18px 4px 6px}}.cal b{{display:block;font:800 56px Inter;letter-spacing:-.05em}}.cal span{{font:600 14px Inter;color:#7d766a}}
.q{{font:700 30px/1.2 Inter;letter-spacing:-.02em;text-align:center;padding:16px}}.q b{{color:{O};font-weight:900}}.q.sm{{font-size:36px}}
.slot{{position:absolute;top:40px;width:140px;height:190px;border-radius:14px;background:#FBFAF6;box-shadow:0 6px 0 #d0c8b8,0 20px 30px rgba(0,0,0,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.me{{position:absolute;filter:drop-shadow(0 18px 24px rgba(50,30,10,.35));-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 99%),linear-gradient(90deg,transparent 0,#000 9%);-webkit-mask-composite:source-in;mask-composite:intersect}}
.big3{{font:800 18px Inter;letter-spacing:-.01em;white-space:nowrap}}
.lap{{position:absolute;left:90px;top:0;width:520px}}.lscr{{height:300px;border-radius:14px 14px 0 0;background:#111;padding:10px;box-shadow:0 20px 40px rgba(0,0,0,.25)}}
.lbase{{height:16px;margin:0 -30px;border-radius:0 0 14px 14px;background:linear-gradient(#cfc8bb,#9a9286)}}
.mph{{position:absolute;left:640px;top:30px;width:150px;height:290px;border-radius:24px;background:#0b0b0b;padding:6px;box-shadow:0 20px 40px rgba(0,0,0,.3);transform:rotate(4deg)}}
.mscr{{width:100%;height:100%;border-radius:19px;overflow:hidden}}.mscr .site{{font-size:7px}}.mscr .snav span,.mscr .snav em,.mscr .shero p{{display:none}}.mscr .shero h3{{font-size:17px}}.mscr .sbtn{{flex-direction:column}}
.site{{width:100%;height:100%;border-radius:6px;overflow:hidden;background:#FBFAF6;display:flex;flex-direction:column}}
.snav{{display:flex;gap:12px;align-items:center;padding:8px 12px;background:{K};color:#fff;font:700 10px Inter}}.snav b{{font-weight:900;letter-spacing:.06em}}.snav em{{margin-left:auto;font-style:normal;color:{A}}}
.shero{{flex:1;padding:16px;background:linear-gradient(120deg,rgba(27,27,27,.85),rgba(27,27,27,.35)),linear-gradient(135deg,#6b7c8a,#b5a58a);color:#fff}}
.shero h3{{font:900 34px/1 Inter;letter-spacing:-.03em}}.shero p{{font:500 12px Inter;margin:8px 0 12px;color:#e8e2d6}}
.sbtn{{display:flex;gap:8px}}.sbtn u{{text-decoration:none;font:800 11px Inter;padding:7px 10px;border-radius:6px;background:#fff;color:{K}}}.sbtn u.o{{background:{O};color:#fff}}
.srev{{padding:8px 12px;font:900 13px Inter;color:{A}}}.srev span{{color:#7d766a;font-weight:600}}
.botb{{position:absolute;left:470px;top:210px;background:{T};color:#fff;font:700 13px Inter;padding:9px 13px;border-radius:14px 14px 4px 14px;box-shadow:0 10px 20px rgba(0,0,0,.2)}}
.gp small{{font:800 12px Inter;letter-spacing:.12em;color:#7d766a}}.gp small.o{{color:{O}}}.gp b{{display:block;font:900 26px Inter;margin:6px 0}}.gp span{{font:600 14px Inter;color:#5d564b}}
.gb{{display:flex;gap:8px;margin-top:14px}}.gb u{{text-decoration:none;font:800 12px Inter;padding:8px 10px;border-radius:18px;border:2px solid #cfc8bb;color:#5d564b}}
.gb u.off{{border-style:dashed;color:#b9b1a3;text-decoration:line-through}}.gb u.on{{border-color:{T};background:{T};color:#fff}}
.gu b{{display:block;font:900 38px Inter;letter-spacing:-.03em;margin-bottom:8px}}.gu span{{font:700 17px/1.3 Inter}}
.slot .sv{{font:700 13px Inter;color:#7d766a}}
.slot small{{font:800 12px Inter;letter-spacing:.12em;color:#8a8275}}.slot b{{font:800 60px Inter;letter-spacing:-.03em}}
.slot em{{font:800 12px Inter;font-style:normal;background:{T};color:#fff;padding:3px 8px;border-radius:4px;text-transform:uppercase;letter-spacing:.1em}}
"""

html = f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>CH VSL Storyboard</title><style>{CSS}</style></head><body>{"".join(frame(i, f) for i, f in enumerate(frames))}</body></html>'
open(os.path.join(here, "storyboard.html"), "w").write(html)
print("ok", N)
