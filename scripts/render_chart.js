#!/usr/bin/env node
// Usage: node scripts/render_chart.js watch-output/<領域>/<資料夾>   (<標題>_總結圖.html -> <標題>_總結圖.png, the report's 總結圖表)
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const dir = process.argv[2];
  // same naming rule as build_report.chart_name
  const folder = dir ? path.basename(path.resolve(dir)) : '';
  const m = folder.match(/^(.*?)_\d{4}-\d{2}-\d{2}_[^_]+__/);
  const stem = Array.from(m ? m[1] : folder).slice(0, 20).join('').replace(/-+$/, '') + '_總結圖';
  const files = dir && fs.existsSync(dir) ? fs.readdirSync(dir) : [];
  const src = [stem + '.html', ...files.filter((f) => f.endsWith('_總結圖.html')), 'chart.html'].find((f) => files.includes(f));
  if (!src) {
    console.error('usage: node scripts/render_chart.js <folder containing <title>_總結圖.html>');
    process.exit(1);
  }
  const html = stem + '.html';
  if (src !== html) fs.renameSync(path.join(dir, src), path.join(dir, html));
  const out = stem + '.png';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 600 }, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(path.resolve(dir, html)).href);
  // source line under every chart (user rule, 2026-12)
  const meta = path.join(dir, 'meta.json');
  const info = fs.existsSync(meta) ? JSON.parse(fs.readFileSync(meta, 'utf8')) : {};
  await page.evaluate(([platform, who]) => {
    const f = document.createElement('div');
    f.textContent = (platform ? `資料來源：${platform}\n` : '') + `本圖由 AI 輔助製作，內容為${who}說法，尚未查證，僅供參考。`;
    f.style.cssText = 'white-space:pre-line;line-height:1.6;font-family:"Noto Sans CJK TC","Microsoft JhengHei",sans-serif;width:900px;box-sizing:border-box;padding:10px 20px 22px;text-align:center;font-size:21px;font-weight:700;color:#8c1d3f;background:' + getComputedStyle(document.body).backgroundColor.replace('rgba(0, 0, 0, 0)', '#fff');
    document.documentElement.appendChild(f);
  }, [info.platform || '', info.media_type ? '作者' : '講者']);
  await page.screenshot({ path: path.join(dir, out), fullPage: true });
  // optional second page when one chart would be too long: <標題>_補充圖.html -> <標題>_補充圖.png (link it from supplement.md)
  const extra = stem.replace(/_總結圖$/, '_補充圖');
  if (fs.existsSync(path.join(dir, extra + '.html'))) {
    const footer = await page.evaluate(() => document.documentElement.lastElementChild.outerHTML);
    await page.goto(pathToFileURL(path.resolve(dir, extra + '.html')).href);
    await page.evaluate((h) => document.documentElement.insertAdjacentHTML('beforeend', h), footer);
    await page.screenshot({ path: path.join(dir, extra + '.png'), fullPage: true });
    console.log('wrote ' + path.join(dir, extra + '.png'));
  }
  await browser.close();
  for (const f of fs.readdirSync(dir)) {
    if (f !== out && (f === 'chart.png' || f.endsWith('_總結圖.png'))) fs.unlinkSync(path.join(dir, f));
  }
  console.log('wrote ' + path.join(dir, out));
})();
