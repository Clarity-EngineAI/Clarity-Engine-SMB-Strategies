const { chromium } = require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const folder = __dirname;
  const browser = await chromium.launch({ headless: true, executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  const page = await browser.newPage({ viewport: { width: 800, height: 1000 }, colorScheme: 'light' });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('file://' + path.join(folder, 'DIRECT_PREVIEW.html'));
  const frame = page.mainFrame();
  await frame.waitForSelector('#ce-type500');
  await frame.evaluate(async () => {
    await Promise.all(['CE Outfit', 'CE Syne', 'CE Bricolage Grotesque'].map(f => document.fonts.load('500 44px "'+f+'"')));
    await document.fonts.load('400 16px "CE Instrument"');
    await document.fonts.ready;
  });
  const checks = [];
  for (const width of [800, 736, 390, 320]) {
    await page.setViewportSize({ width, height: 1000 });
    await page.waitForTimeout(250);
    checks.push(await frame.evaluate(() => ({
      width: innerWidth,
      overflow: document.documentElement.scrollWidth > innerWidth,
      headings: [...document.querySelectorAll('#ce-type500 h2')].map(el => {
        const c = getComputedStyle(el);
        return { family: c.fontFamily, weight: c.fontWeight, size: c.fontSize, lineHeight: c.lineHeight,
          stretch: c.fontStretch, settings: c.fontVariationSettings,
          loaded: document.fonts.check('500 '+c.fontSize+' '+c.fontFamily.split(',')[0]) };
      }),
      loadedFaces: [...document.fonts].filter(f => f.status === 'loaded').map(f => ({ family: f.family, weight: f.weight, status: f.status }))
    })));
    await frame.locator('#ce-type500').screenshot({ path: path.join(folder, 'comparison-'+width+'.png') });
  }
  await page.emulateMedia({ colorScheme: 'dark' });
  await page.setViewportSize({width: 736, height: 1000});
  await page.waitForTimeout(250);
  await frame.locator('#ce-type500').screenshot({path: path.join(folder, 'comparison-dark-736.png')});
  const mainPage = await browser.newPage({viewport: {width:1440,height:1000},colorScheme:'light'});
  await mainPage.goto('file://' + path.join(folder,'OUTFIT_MAIN_500.html'));
  await mainPage.evaluate(() => document.fonts.ready);
  const mainChecks=[];
  for (const width of [1440,768,390]) {
    await mainPage.setViewportSize({width,height:1000});
    mainChecks.push(await mainPage.locator('h1').evaluate(el => {
      const c=getComputedStyle(el);
      return {width:innerWidth,weight:c.fontWeight,size:c.fontSize,family:c.fontFamily,loaded:document.fonts.check('500 '+c.fontSize+' Outfit'),overflow:document.documentElement.scrollWidth>innerWidth};
    }));
    await mainPage.locator('h1').screenshot({path:path.join(folder,'outfit-main-500-'+width+'.png')});
  }
  fs.writeFileSync(path.join(folder, 'BROWSER_CHECKS.json'), JSON.stringify({ checks, mainChecks, errors }, null, 2)+'\n');
  console.log(JSON.stringify({widths:checks.map(c => c.width), overflow:checks.map(c => c.overflow), weights:checks[0].headings.map(h => h.weight), loaded:checks[0].headings.map(h => h.loaded), errors}));
  await browser.close();
})();
