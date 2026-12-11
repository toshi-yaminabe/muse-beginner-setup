// SVG を PNG にする。使い方: node shot.js <入力.svg> <出力.png> [倍率(既定2)]
// ブラウザの実行ファイルを指定したいときは、環境変数 PUPPETEER_EXECUTABLE_PATH にパスを入れる。
// puppeteer は、同じフォルダで npm install したもの（mermaid-cli が一緒に入れる）を使う。
const path = require('path');
const { pathToFileURL } = require('url');
const puppeteer = require('puppeteer');
const cfg = require('./puppeteer-config.json');

const [input, output, scaleArg] = process.argv.slice(2);
if (!input || !output) {
  console.error('usage: node shot.js <input.svg> <output.png> [scale]');
  process.exit(1);
}
const scale = Number(scaleArg) || 2;

(async () => {
  const launchOptions = { ...cfg };
  if (process.env.PUPPETEER_EXECUTABLE_PATH) {
    launchOptions.executablePath = process.env.PUPPETEER_EXECUTABLE_PATH;
  }
  const browser = await puppeteer.launch(launchOptions);
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 2200, height: 1400, deviceScaleFactor: scale });
    await page.goto(pathToFileURL(path.resolve(input)).href);
    const el = await page.$('svg');
    if (!el) throw new Error('SVG が見つからない: ' + input);
    await el.screenshot({ path: path.resolve(output) });
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
