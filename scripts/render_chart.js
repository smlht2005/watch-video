#!/usr/bin/env node
// Usage: node scripts/render_chart.js watch-output/<領域>/<資料夾>   (chart.html -> <標題>_總結圖.png, the report's 總結圖表)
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
  // same rule as build_report.chart_name
  const folder = path.basename(path.resolve(dir));
  const m = folder.match(/^(.*?)_\d{4}-\d{2}-\d{2}_[^_]+__/);
  const title = Array.from(m ? m[1] : folder).slice(0, 20).join('').replace(/-+$/, '');
  const out = title + '_總結圖.png';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 600 }, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(path.resolve(dir, 'chart.html')).href);
  await page.screenshot({ path: path.join(dir, out), fullPage: true });
  await browser.close();
  for (const f of fs.readdirSync(dir)) {
    if (f !== out && (f === 'chart.png' || f.endsWith('_總結圖.png'))) fs.unlinkSync(path.join(dir, f));
  }
  console.log('wrote ' + path.join(dir, out));
})();
