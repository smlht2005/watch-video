#!/usr/bin/env node
// Usage: node scripts/render_chart.js watch-output/<領域>/<資料夾>   (chart.html -> chart.png, the report's 總結圖表)
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const dir = process.argv[2];
  if (!dir || !fs.existsSync(path.join(dir, 'chart.html'))) {
    console.error('usage: node scripts/render_chart.js <folder containing chart.html>');
    process.exit(1);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 600 }, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(path.resolve(dir, 'chart.html')).href);
  await page.screenshot({ path: path.join(dir, 'chart.png'), fullPage: true });
  await browser.close();
  console.log('wrote ' + path.join(dir, 'chart.png'));
})();
