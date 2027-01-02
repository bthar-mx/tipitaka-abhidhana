// The browser's Back and Forward between words (brief §102), with real clicks, at computer and phone size.
// Run by run.sh when PLAYWRIGHT is set: node back-test.js <server>     Env: PLAYWRIGHT, CHROME, as in site/test/editor/run.sh
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const base = process.argv[2];
let pass = 0, fail = 0;
const ok = (name, c, more = '') => { c ? pass++ : fail++; console.log(`${c ? 'ok  ' : 'FAIL'} ${name}${c ? '' : ' -- ' + more}`); };
(async () => {
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const [name, opt] of [['computer', { viewport: { width: 1401, height: 900 } }],
    ['phone', { viewport: { width: 375, height: 812 }, isMobile: true, hasTouch: true }]]) {
    const c = await b.newContext(opt), p = await c.newPage(), errs = [];
    p.setDefaultTimeout(15000);
    await c.route(u => !u.href.startsWith(base), r => r.abort());   // the site only: no fonts, no page images
    p.on('pageerror', e => errs.push(String(e)));
    const at = () => p.evaluate(() => ({ u: decodeURIComponent(location.pathname), t: document.title, d: (document.querySelector('meta[name="description"]') || { content: '' }).content,
      h: (document.querySelector('#art h1') || { textContent: '' }).textContent.replace(/\d+$/, '') }));
    const on = async w => {   // the address, the article, the title and the description all show w
      const want = w.replace(/-\d+$/, '');
      try {
        await p.waitForFunction(([w, h]) => decodeURIComponent(location.pathname) === '/w/' + w &&
          (document.querySelector('#art h1') || { textContent: '' }).textContent.replace(/\d+$/, '') === h && document.title.startsWith(h), [w, want], { timeout: 8000 });
      } catch (e) { return false; }
      const s = await at(); return s.t.startsWith(want) && s.d.startsWith(want);
    };
    const step = async (what, w) => ok(`${name}: ${what} → ${w}`, await on(w), JSON.stringify(await at()));
    const search = async (q, sl) => {
      await p.click('#hq'); await p.fill('#hq', ''); await p.type('#hq', q);
      const a = `#hresults a.res[href="/w/${encodeURIComponent(sl)}"]`; await p.waitForSelector(a, { timeout: 15000 }); await p.click(a);
    };
    await p.goto(base + '/w/visamissaka'); await step('open', 'visamissaka');
    await p.click('#art a[href="/w/visamissa"]'); await step('a cross-reference', 'visamissa');
    await p.goBack(); await step('Back', 'visamissaka');
    await p.goForward(); await step('Forward', 'visamissa');
    await search('paticcasamuppada', 'paṭiccasamuppāda'); await step('search', 'paṭiccasamuppāda');
    await p.goBack(); await step('Back after a search', 'visamissa');
    ok(`${name}: the results are closed`, await p.evaluate(() => document.querySelector('#hresults').hidden));
    // several words in a row, in different ways
    await search('nibbana', 'nibbāna'); await step('1', 'nibbāna');
    await p.click('#art .homs a'); await step('2, the homonym', 'nibbāna-2');
    await search('kaccayana', 'kaccāyana'); await step('3', 'kaccāyana');
    await p.click('#art [data-step="1"]'); await p.waitForFunction(() => decodeURIComponent(location.pathname) !== '/w/kaccāyana');
    const next = (await at()).u.slice(3); await step('4, the next word', next);
    await search('dhamma', 'dhamma'); await step('5', 'dhamma');
    for (const w of [next, 'kaccāyana', 'nibbāna-2', 'nibbāna', 'visamissa', 'visamissaka']) { await p.goBack(); await step('Back in a row', w); }
    for (const w of ['visamissa', 'nibbāna', 'nibbāna-2']) { await p.goForward(); await step('Forward in a row', w); }
    await p.evaluate(() => { history.back(); setTimeout(() => history.back(), 15); setTimeout(() => history.back(), 30); });
    await step('Back three times quickly', 'visamissaka');
    await p.waitForTimeout(700); await step('and it stays', 'visamissaka');
    await p.goForward(); await step('the entries are intact', 'visamissa');
    if (name === 'phone') await p.click('#alphabtn');
    await p.click('[data-li="8"]'); await p.waitForFunction(() => /^\/w\/k/.test(location.pathname));
    await p.goBack(); await step('Back from a letter', 'visamissa');
    // the home page shows the first word without an extra entry; a word not in the dictionary
    const q = await c.newPage(); await q.goto(base + '/about/'); await q.goto(base + '/');
    await q.waitForFunction(() => location.pathname.startsWith('/w/')); await q.goBack(); ok(`${name}: Back from the home page leaves it in one step`, new URL(q.url()).pathname === '/about/', q.url());
    ok(`${name}: no script errors`, !errs.length, errs.join(' | '));
    await c.close();
  }
  await b.close();
  console.log(`\nBack and Forward: pass ${pass} fail ${fail}`);
  process.exitCode = fail ? 1 : 0;
})().catch(e => { console.log('FAIL', String(e).split('\n')[0]); process.exit(1); });
