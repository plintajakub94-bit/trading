const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1500, height: 860 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/trojkat.html');
  await p.screenshot({ path: __dirname + '/trojkat_btc.png', fullPage: true });
  await b.close();
})();
