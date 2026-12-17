// node render.mjs [--preview t1,t2,...] [--workers N] [--from s --to s]
import { createRequire } from 'node:module';
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(here, 'out'); fs.mkdirSync(out, { recursive: true });
const args = process.argv.slice(2); const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const T = JSON.parse(fs.readFileSync(path.join(here, 'timeline.json'), 'utf8'));
const fps = T.fps, W = +opt('--workers', 6);
const url = pathToFileURL(path.join(here, 'vsl.html')).href;
const browser = await chromium.launch();
async function page() { const p = await browser.newPage({ viewport: { width: T.w, height: T.h }, deviceScaleFactor: 1 });
  await p.goto(url); await p.evaluate(() => window.ready); return p; }
const pv = opt('--preview', null);
if (pv) {
  const p = await page();
  for (const t of pv.split(',').map(Number)) { await p.evaluate(t => window.render(t), t);
    await p.screenshot({ path: path.join(out, `pv_${t}.jpg`), type: 'jpeg', quality: 80 }); }
} else {
  const f0 = Math.round(+opt('--from', 0) * fps), f1 = Math.round(+opt('--to', T.duration) * fps), per = Math.ceil((f1 - f0) / W);
  const segs = await Promise.all([...Array(W)].map(async (_, w) => {
    const a = f0 + w * per, b = Math.min(f1, a + per), seg = path.join(out, `seg_${w}.mp4`); const p = await page();
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', seg], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = a; i < b; i++) { await p.evaluate(t => window.render(t), i / fps);
      const buf = await p.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (w === 0 && (i - a) % 150 === 0) console.log('w0', i - a, '/', b - a); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); return seg; }));
  const list = path.join(out, 'segs.txt'); fs.writeFileSync(list, segs.map(s => `file '${s}'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', path.join(out, 'vsl_video_16x9.mp4')]);
  console.log('->', path.join(out, 'vsl_video_16x9.mp4'));
}
await browser.close();
