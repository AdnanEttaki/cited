LOGO='<svg viewBox="0 0 100 100" fill="none" stroke="#ECE6DA" stroke-width="9" stroke-linecap="round"><path d="M8.0 22 C29.0 15.0,29.0 29.0,50.0 22 S71.0 15.0,92.0 22"/><path d="M21.0 38 C37.0 32,37.0 44,53.0 38 S69.0 32,85.0 38"/><path d="M32.0 54 C43.5 49.0,43.5 59.0,55.0 54 S66.5 49.0,78.0 54"/><path d="M37.0 70 C44.5 66,44.5 74,52.0 70 S59.5 66,67.0 70"/><path d="M39.0 84 C43.0 81.6,43.0 86.4,47.0 84 S51.0 81.6,55.0 84"/></svg>'
CSS='''*{margin:0;box-sizing:border-box}
body{width:1080px;height:var(--h);font-family:Inter,sans-serif;color:#1B1B1B;background:#ECE6DA;
background-image:linear-gradient(#d9d1c2 2px,transparent 2px),linear-gradient(90deg,#d9d1c2 2px,transparent 2px);background-size:54px 54px;
display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;padding:var(--pad) 70px}
.top{font-weight:800;font-size:30px;letter-spacing:3px;background:#1B1B1B;color:#ECE6DA;padding:12px 26px;border-radius:12px}
.mid{display:flex;flex-direction:column;align-items:center;gap:30px}
h1{font-weight:900;font-size:118px;letter-spacing:-5px;line-height:.95}
.box{display:inline-block;background:#D8541E;color:#ECE6DA;padding:6px 28px 14px;border-radius:20px;box-shadow:0 12px 0 #1B1B1B;margin:14px 0 24px}
.o{color:#D8541E}
.sub{font-weight:600;font-size:44px;line-height:1.25;letter-spacing:-.5px;max-width:900px}
.sub b{font-weight:900}
.list{display:flex;flex-direction:column;gap:16px;align-items:flex-start;font-weight:700;font-size:42px}
.list div{display:flex;align-items:center;gap:20px}
.ck{width:52px;height:52px;border-radius:12px;background:#1B1B1B;color:#ECE6DA;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:900}
.cta{background:#1B1B1B;color:#ECE6DA;font-weight:900;font-size:44px;padding:26px 56px;border-radius:20px;box-shadow:0 10px 0 #D8541E}
.note{font-weight:700;font-size:30px;margin-top:22px}
.brand{display:flex;align-items:center;gap:20px}
.mark{width:78px;height:78px;border-radius:18px;background:#D8541E;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 0 #1B1B1B}
.mark svg{width:52px;height:52px}
.bn{font-weight:900;font-size:46px;letter-spacing:-1.5px}
.card{background:#fff;border:4px solid #1B1B1B;border-radius:24px;box-shadow:0 10px 0 #1B1B1B;padding:22px 30px;display:flex;align-items:center;gap:24px;text-align:left;width:860px}
.card .ic{width:70px;height:70px;border-radius:16px;background:#D8541E;flex-shrink:0;display:flex;align-items:center;justify-content:center}
.card .ic svg{width:46px;height:46px}
.card .t1{font-weight:800;font-size:26px;color:#6b6358;letter-spacing:1px}
.card .t2{font-weight:800;font-size:38px;letter-spacing:-.5px}
.bsp{font-weight:700;font-size:24px;color:#6b6358;letter-spacing:2px}
.vs{display:flex;gap:26px}
.col{width:450px;border:4px solid #1B1B1B;border-radius:24px;padding:34px 26px;font-weight:800;font-size:40px;line-height:1.2;box-shadow:0 10px 0 #1B1B1B}
.col .h{font-size:28px;letter-spacing:2px;margin-bottom:16px}
.bad{background:#fff}.good{background:#D8541E;color:#ECE6DA}
'''
BRAND=f'<div class="brand"><div class="mark">{LOGO}</div><div class="bn">AUFTRAGS<span class="o">STROM</span></div></div>'
FOOT='<div><div class="cta">Gratis Website sichern</div><div class="note">Nur 5 Betriebe pro Monat &middot; unverbindlich</div></div>'
TOP='<div class="top">FÜR BETRIEBE IM RHEINTAL</div>'
def ck(t): return f'<div><span class="ck">&#10003;</span>{t}</div>'
def card(where,what): return f'<div class="card"><div class="ic">{LOGO}</div><div><div class="t1">NEUE ANFRAGE &middot; {where}</div><div class="t2">{what}</div></div></div>'
ADS={
'w0_bremsen':f'''{TOP}<div class="mid"><h1 style="font-size:104px">BREMSEN FEHLENDE<br><span class="box">AUFTRÄGE</span><br>IHREN BETRIEB?</h1><div class="sub">Wir bauen Ihre neue Website <b>gratis</b>.<br>In 7 Tagen live.</div></div>{FOOT}{BRAND}''',
'w0g_bremsen_garantie':f'''{TOP}<div class="mid"><h1 style="font-size:104px">BREMSEN FEHLENDE<br><span class="box">AUFTRÄGE</span><br>IHREN BETRIEB?</h1><div class="sub">Gratis Website. Keine neuen Anfragen in 90 Tagen? <b>Wir arbeiten gratis.</b></div></div>{FOOT}{BRAND}''',
'w1_zu_wenig':f'''{TOP}<div class="mid"><h1 style="font-size:104px">ZU WENIG<br><span class="box">AUFTRÄGE</span><br>FÜR IHREN BETRIEB?</h1><div class="sub">Wir bauen Ihre neue Website <b>gratis</b>.<br>In 7 Tagen live.</div></div>{FOOT}{BRAND}''',
'w2_winter':f'''{TOP}<div class="mid"><h1 style="font-size:104px">ZU WENIG<br><span class="box">AUFTRÄGE</span><br>DIESEN WINTER?</h1><div class="sub">Wir bauen Ihre neue Website <b>gratis</b>.<br>In 7 Tagen live.</div></div>{FOOT}{BRAND}''',
'w3_2027':f'''{TOP}<div class="mid"><h1 style="font-size:104px">MEHR<br><span class="box">AUFTRÄGE</span><br>IM 2027?</h1><div class="sub">Wir bauen Ihre neue Website <b>gratis</b>.<br>In 7 Tagen live.</div></div>{FOOT}{BRAND}''',
'a_gratis_website':f'''{TOP}<div class="mid"><h1>GRATIS<br>WEBSITE.<br><span class="box" style="font-size:96px;white-space:nowrap">MEHR AUFTRÄGE.</span></h1>
<div class="sub">Neue Website für Ihren Betrieb.<br><b>In 7 Tagen live. Gehört Ihnen.</b></div></div>{FOOT}{BRAND}''',
'b_mehr_auftraege':f'''{TOP}<div class="mid"><h1>MEHR<br><span class="box">AUFTRÄGE</span><br>FÜR IHREN<br>BETRIEB.</h1>
<div class="sub">Wir starten mit einer <b>gratis Website</b>, die Kunden zu Anfragen macht.</div></div>{FOOT}{BRAND}''',
'c_checkliste':f'''{TOP}<div class="mid"><h1 style="font-size:96px">IHRE NEUE<br>WEBSITE.<br><span class="o">GRATIS.</span></h1>
<div class="list">{ck("In 7 Tagen live")}{ck("Gehört Ihnen")}{ck("Unverbindlich")}{ck("Gebaut für mehr Aufträge")}</div></div>{FOOT}{BRAND}''',
'd_anfragen':f'''{TOP}<div class="mid"><h1 style="font-size:100px">MEHR ANFRAGEN.<br><span class="box">MEHR AUFTRÄGE.</span></h1>
{card("ALTSTÄTTEN","Badezimmer renovieren")}{card("WIDNAU","Gartenpflege ab März")}{card("OBERRIET","Offerte für neue Küche")}
<div class="bsp">BEISPIEL</div>
<div class="sub">Start: Ihre <b>gratis Website</b>, in 7 Tagen live.</div></div>{FOOT}{BRAND}''',
'e_konkurrenz':f'''{TOP}<div class="mid"><h1 style="font-size:80px">WER SIE NICHT FINDET,<br><span class="o">RUFT DIE<br>KONKURRENZ AN.</span></h1>
<div class="vs"><div class="col bad"><div class="h">OHNE WEBSITE</div>Kunden googeln. Finden den anderen.</div>
<div class="col good"><div class="h">MIT AUFTRAGSSTROM</div>Kunden finden Sie. Und fragen an.</div></div>
<div class="sub">Ihre Website, <b>gratis</b>. In 7 Tagen live.</div></div>{FOOT}{BRAND}''',
}
for name,body in ADS.items():
  for fmt,h,pad in (('4x5',1350,60),('9x16',1920,230)):
    open(f'{name}_{fmt}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800;900&display=swap" rel="stylesheet"><style>:root{{--h:{h}px;--pad:{pad}px}}{CSS}</style></head><body>{body}</body></html>')
