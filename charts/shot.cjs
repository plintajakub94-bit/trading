const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 800 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/raport.html');
  await p.screenshot({ path: __dirname + '/raport_24-11.png', fullPage: true });
  await b.close();
})();
