// GET /w/<headword>: the Browse page (site/src/index.html), sent with the word's own <title> and description,
// so that search engines and shared links do not see the home page's on every word (brief §101). The page's
// script sets the same two texts (assets/browse.js, headText) when a reader goes from word to word.
// The words: data/h/<n>.json, written by tools/abhidhana_browse.py. An address that is not a headword, or any
// failure here, gets the page unchanged, as before. (Over the daily Functions limit, the project's "fail open"
// setting serves it unchanged too, through the /w/* line of site/src/_redirects.)
import { bucket, headText } from '../_lib/words.js';

export async function onRequest({ request, env }) {
  const url = new URL(request.url);
  const asset = p => env.ASSETS.fetch(new Request(new URL(p, url), { method: p === '/' ? request.method : 'GET' }));
  const page = await asset('/');
  let w = null;
  try {
    const sl = decodeURIComponent(url.pathname.slice(3)).normalize('NFC');
    if (sl) {
      const r = await asset(`/data/h/${bucket(sl)}.json`);
      const H = r.ok ? await r.json() : {};
      if (Object.hasOwn(H, sl)) w = H[sl];
    }
  } catch (e) {}   // a malformed address: the page unchanged
  if (!w || !page.ok) return page;
  const x = headText(...w);
  const out = new HTMLRewriter()
    .on('title', { element(e) { e.setInnerContent(x.title); } })
    .on('meta[name="description"]', { element(e) { e.setAttribute('content', x.desc); } })
    .transform(page);
  const res = new Response(out.body, out);
  res.headers.delete('ETag');   // the ETag is the home page's
  return res;
}
