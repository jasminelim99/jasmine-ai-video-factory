// Usage: node capture.js <out.mp4> [audio.wav] [--still t1,t2,...]
// Serves / on 127.0.0.1 so index.html can read its relative assets and the scroll frames.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const { spawn } = require('child_process');
const args = process.argv.slice(2);
const types = {'.html':'text/html','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.ttf':'font/ttf'};
const srv = http.createServer((q, r) => {
  const p = decodeURIComponent(q.url.split('?')[0]);
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; }
    r.writeHead(200, {'Content-Type': types[path.extname(p)] || 'application/octet-stream'}); r.end(d); });
}).listen(0, '127.0.0.1');
srv.on('listening', async () => {
  const port = srv.address().port;
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  pg.on('pageerror', e => console.error('PAGE', e.message));
  await pg.goto(`http://127.0.0.1:${port}${path.resolve(__dirname, 'index.html')}`);
  await pg.evaluate(() => window.ready);
  const si = args.indexOf('--still');
  if (si >= 0) {
    for (const t of args[si + 1].split(',').map(Number)) {
      await pg.evaluate(t => window.render(t), t);
      await pg.screenshot({ path: `${args[0]}_${t.toFixed(2)}.png` });
    }
  } else {
    const [DUR, FPS] = await pg.evaluate(() => [window.DUR, window.FPS]);
    const n = Math.round(DUR * FPS);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
      ...(args[1] ? ['-i', args[1]] : []), '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p',
      '-r', String(FPS), ...(args[1] ? ['-c:a', 'aac', '-b:a', '192k', '-shortest'] : []), '-movflags', '+faststart', args[0]],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) {
      await pg.evaluate(t => window.render(t), i / FPS);
      const buf = await pg.screenshot({ type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 90 === 0) console.log('frame', i, '/', n);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close();
});
