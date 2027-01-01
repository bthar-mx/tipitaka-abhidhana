// run by run.sh: node test.mjs <dist> <server>
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const [dist, base] = process.argv.slice(2);
const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
// words.js is a module without "type": "module" beside it: read as a data URL
const src = fs.readFileSync(path.join(repo, 'functions/_lib/words.js'), 'utf8');
const { bucket, headText, BUCKETS } = await import('data:text/javascript;base64,' + Buffer.from(src).toString('base64'));
let ok = 0, bad = 0;
const check = (name, c, more = '') => { c ? ok++ : bad++; console.log(`${c ? 'ok  ' : 'FAIL'} ${name}${c ? '' : ' ' + more}`); };
const unesc = s => s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const head = h => ({ title: unesc(h.match(/<title>(.*?)<\/title>/s)[1]), desc: unesc(h.match(/<meta name="description" content="(.*?)"/s)[1]) });
const get = async p => { const r = await fetch(base + p, { redirect: 'manual' }); return { s: r.status, h: r.headers, t: await r.text() }; };

// the same buckets in Python and JavaScript, every headword in one file
let n = 0, wrong = 0; const homonyms = [];
for (let i = 0; i < BUCKETS; i++) {
  for (const [sl, w] of Object.entries(JSON.parse(fs.readFileSync(path.join(dist, `data/h/${i}.json`), 'utf8')))) {
    n++; if (bucket(sl) !== i) wrong++;
    if (w[3] && homonyms.length < 3) homonyms.push([sl, w]);
  }
}
const total = JSON.parse(fs.readFileSync(path.join(dist, 'data/nav.json'), 'utf8')).total;
check(`every headword in its file (${n})`, n === total && !wrong, `${n} of ${total}, ${wrong} in the wrong file`);
// the page's script writes the same texts as the server
const b = fs.readFileSync(path.join(repo, 'site/src/assets/browse.js'), 'utf8').match(/^function headText[\s\S]*?^}/m)[0];
const client = new Function(b + '; return headText;')();
for (const a of [['a', 'b', '4/3', 0], ['', 'b', '1', 2], ['a', 'b', '1', 2]])
  check(`script and server agree ${JSON.stringify(a)}`, JSON.stringify(client(...a)) === JSON.stringify(headText(...a)));

const home = await get('/'), H = head(home.t);
const v = head((await get('/w/visamissaka')).t);
check('visamissaka: title', v.title === 'visamissaka: Pāḷi–Burmese dictionary', v.title);
check('visamissaka: description', v.desc.startsWith('visamissaka, ဝိသမိဿက: article in vol. 20 '), v.desc);
for (const [sl, w] of homonyms) {
  const g = await get('/w/' + encodeURIComponent(sl)), x = head(g.t);
  check(`homonym ${sl}: ${x.title}`, g.s === 200 && x.title === headText(...w).title && x.desc === headText(...w).desc);
}
const nfd = head((await get('/w/' + encodeURIComponent('pabbatā'.normalize('NFD')))).t), nfc = head((await get('/w/' + encodeURIComponent('pabbatā'))).t);
check('a decomposed address is the same word', nfd.title === nfc.title);
for (const p of ['/w/', '/w/zzzz-not-a-word', '/w/%E0%A4%A', '/w/__proto__', '/browse/0/0']) {
  const g = await get(p);
  check(`${p}: the page unchanged`, g.s === 200 && g.t === home.t, String(g.s));
}
const W = await get('/w/visamissaka');
const strip = t => t.replace(/<title>.*?<\/title>/s, '').replace(/<meta name="description".*?>/s, '');
check('nothing else on the page changes', strip(W.t) === strip(home.t));
check('headers kept', W.h.get('x-content-type-options') === 'nosniff' && /^text\/html/.test(W.h.get('content-type')) && !W.h.get('etag'), JSON.stringify([...W.h]));
const hd = await fetch(base + '/w/visamissaka', { method: 'HEAD' });
check('HEAD answers 200', hd.status === 200);
console.log(`\npass ${ok} fail ${bad}`);
process.exit(bad ? 1 : 0);
