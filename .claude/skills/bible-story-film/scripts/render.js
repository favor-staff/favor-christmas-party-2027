#!/usr/bin/env node
// Render a film page (one that exposes window.renderAt(t), window.DURATION and
// optionally window.exportWav()) to PNG frames + a WAV, then encode an MP4.
//
// usage: node render.js --page film.html --out work/ [--fps 24] [--scale 1.3333]
//                       [--from 0] [--to <DURATION>] [--mp4 film.mp4] [--stills 1.5,8,20]
//   --scale 1.3333 renders the 1080x1920 stage at 1440x2560 (HD). 2 gives 2160x3840 (4K).
//   --stills t1,t2,... renders only those timestamps to <out>/still-NN.png (quick review, no MP4).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');

const a = {}; process.argv.slice(2).forEach((v, i, arr) => { if (v.startsWith('--')) a[v.slice(2)] = arr[i + 1]; });
if (!a.page || !a.out) { console.error('need --page and --out'); process.exit(1); }
const fps = +(a.fps || 24), scale = +(a.scale || 1.3333), out = path.resolve(a.out);
fs.mkdirSync(path.join(out, 'frames'), { recursive: true });

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: scale });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + path.resolve(a.page));
  await pg.evaluate(() => { for (const id of ['ui', 'count']) { const e = document.getElementById(id); if (e) e.style.display = 'none'; } });
  if (await pg.evaluate(() => typeof window.whenReady === 'function')) await pg.evaluate(() => window.whenReady());
  const D = await pg.evaluate(() => window.DURATION);
  const stage = pg.locator('#stage');

  if (a.stills) {
    const ts = a.stills.split(',').map(Number);
    for (const [i, t] of ts.entries()) { await pg.evaluate(t => renderAt(t), t); await stage.screenshot({ path: path.join(out, `still-${String(i).padStart(2, '0')}.png`) }); }
    console.log(`stills: ${ts.length} -> ${out}`); if (errs.length) console.log('page errors:', errs); await b.close(); return;
  }

  const hasAudio = await pg.evaluate(() => typeof window.exportWav === 'function');
  if (hasAudio) fs.writeFileSync(path.join(out, 'music.wav'), Buffer.from(await pg.evaluate(() => exportWav()), 'base64'));
  const t0 = +(a.from || 0), t1 = Math.min(D, +(a.to || D)), n = Math.round((t1 - t0) * fps);
  for (let i = 0; i < n; i++) {
    await pg.evaluate(t => renderAt(t), t0 + (i + 0.5) / fps);
    await stage.screenshot({ path: path.join(out, 'frames', `f${String(i).padStart(5, '0')}.png`) });
    if (i % (fps * 10) === 0) console.log(`frame ${i}/${n}`);
  }
  await b.close();
  if (errs.length) console.log('page errors:', errs);
  if (a.mp4) {
    const args = ['-loglevel', 'error', '-y', '-framerate', String(fps), '-i', path.join(out, 'frames', 'f%05d.png')];
    if (hasAudio) args.push('-ss', String(t0), '-t', String(t1 - t0), '-i', path.join(out, 'music.wav'));
    args.push('-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium');
    if (hasAudio) args.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
    args.push('-movflags', '+faststart', path.resolve(a.mp4));
    execFileSync('ffmpeg', args, { stdio: 'inherit' });
    console.log('wrote', a.mp4);
  }
})();
