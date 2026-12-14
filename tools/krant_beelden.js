// Rendert /tmp/krantbeeld/*.html naar src/img/krant/*.jpg (1200x675). Gebruik: python3 tools/krant_beelden.py && node tools/krant_beelden.js
const {chromium} = require('playwright'); const fs = require('fs'), path = require('path');
const IN = '/tmp/krantbeeld', UIT = path.join(__dirname, '..', 'src', 'img', 'krant');
(async () => { fs.mkdirSync(UIT, {recursive: true}); const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 675}});
  for (const f of fs.readdirSync(IN).filter(f => f.endsWith('.html'))) {
    await p.goto('file://' + path.join(IN, f)); await p.waitForTimeout(150);
    await p.screenshot({path: path.join(UIT, f.replace('.html', '.jpg')), type: 'jpeg', quality: 86});
  } await b.close(); })();
