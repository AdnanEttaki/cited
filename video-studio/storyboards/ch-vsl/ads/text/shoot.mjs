import { createRequire } from 'node:module'; import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const ads = {
 v1_website_text: ['<em>Gratis</em><br>Website für<br>Ihren Betrieb.', 'In 7 Tagen fertig. <b>Sie gehört Ihnen</b> – unverbindlich.', 'Gratis Website sichern', 'Nur 5 pro Monat · 1 Betrieb pro Branche und Gemeinde'],
 v2_jobs_text: ['Weniger<br>Aufträge als<br>Sie <em>wollen?</em>', '<b>Neue Anfragen in 90 Tagen</b> – oder wir arbeiten gratis weiter.', 'Prüfen Sie, ob Ihre<br>Gemeinde noch frei ist', 'Nur 1 Betrieb pro Branche und Gemeinde'],
};
const tpl = fs.readFileSync('ad.html','utf8'); const b = await chromium.launch();
const p = await b.newPage({ viewport:{width:1080,height:1350}, deviceScaleFactor:1 });
for (const [k,[h,s,bt,m]] of Object.entries(ads)) {
  fs.writeFileSync(`${k}.html`, tpl.replace('__H__',h).replace('__S__',s).replace('__B__',bt).replace('__M__',m));
  await p.goto('file://'+process.cwd()+`/${k}.html`); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({path:`../${k}.png`});
}
await b.close();
