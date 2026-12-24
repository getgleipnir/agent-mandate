// Renders the link preview pictures (og:image), 1200x630, into public/assets/share/.
// Run from website/:  node _src/share/share.cjs   (needs playwright and a local Chromium)
// Messengers cache a picture by its address: change VERSION whenever a picture changes.
const { chromium } = require('playwright');
const fs = require('fs'), http = require('http'), path = require('path');
const VERSION = '2026-12';
const ROOT = path.resolve(__dirname, '../..');
const WIRE = '/_src/share/wire.jpg', FOOTAGE = '/public/assets/media/cover.jpg';
const CARDS = {
  en: ['The robot cell\nthat wires\ncontrol cabinets', 'Simulation', WIRE, '45% 50%'],
  de: ['Die Roboterzelle,\ndie Schaltschränke\nverdrahtet', 'Simulation', WIRE, '45% 50%'],
  cs: ['Robotická buňka, která zapojuje rozváděče', 'Simulace', WIRE, '45% 50%'],
  sk: ['Robotická bunka, ktorá zapája rozvádzače', 'Simulácia', WIRE, '45% 50%'],
  data: ['Robots learn real work from real workers', '', FOOTAGE, '50% 50%'],
};
const TYPE = { '.html': 'text/html', '.css': 'text/css', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };

(async () => {
  const srv = http.createServer((q, r) => {
    const f = path.join(ROOT, path.normalize(q.url));
    fs.readFile(f, (err, b) => { r.writeHead(err ? 404 : 200, { 'Content-Type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(b); });
  }).listen(0, '127.0.0.1');
  await new Promise(ok => srv.once('listening', ok));
  const base = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [name, [title, note, pic, pos]] of Object.entries(CARDS)) {
    await page.goto(base + '/_src/share/share.html');
    await page.evaluate(async ([title, note, pic, pos]) => {
      document.querySelector('h1').textContent = title;
      const sim = document.querySelector('.sim');
      sim.textContent = note; sim.hidden = !note;
      if (!note) sim.style.display = 'none';
      const img = document.querySelector('.pic');
      img.style.objectPosition = pos; img.src = pic;
      await img.decode(); await document.fonts.ready;
    }, [title, note, pic, pos]);
    await page.screenshot({ path: path.join(ROOT, `public/assets/share/${name}-${VERSION}.jpg`), type: 'jpeg', quality: 88 });
  }
  await browser.close(); srv.close();
})();
