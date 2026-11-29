const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const n of ['btc','eth']) {
    const p = await b.newPage({ viewport: { width: 1500, height: 920 }, deviceScaleFactor: 2 });
    await p.goto('file://' + __dirname + '/strefy_' + n + '.html');
    await p.screenshot({ path: __dirname + '/strefy_' + n + '.png' });
  }
  await b.close();
})();
