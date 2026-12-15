// Usage: node render.js <file.html> <out-prefix>  ->  <out-prefix>-1280.png, <out-prefix>-390.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [file, prefix] = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const width of [1280, 390]) {
    const context = await browser.newContext({ viewport: { width, height: 900 }, offline: true });
    const page = await context.newPage();
    await page.goto('file://' + path.resolve(file));
    await page.screenshot({ path: `${prefix}-${width}.png`, fullPage: true });
    await context.close();
  }
  await browser.close();
})();
