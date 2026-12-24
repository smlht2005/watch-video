#!/usr/bin/env node
// docs/watch-archive-flow.svg -> docs/watch-archive-flow.png (1600px wide, 2x). Run from the repo root.
const fs = require('fs');
const { chromium } = require('playwright');

(async () => {
  const svg = fs.readFileSync('docs/watch-archive-flow.svg');
  const [, , vw, vh] = String(svg).match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
  const width = 1600;
  const height = Math.round((width * vh) / vw);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
  await page.setContent(`<body style="margin:0"><img width="${width}" height="${height}" src="data:image/svg+xml;base64,${svg.toString('base64')}">`);
  await page.screenshot({ path: 'docs/watch-archive-flow.png' });
  await browser.close();
  console.log(`wrote docs/watch-archive-flow.png ${width}x${height}`);
})();
