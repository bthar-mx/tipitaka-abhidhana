// POST /api/report — public: a reader's report of an error in an article (assets/browse.js, sendReport).
//   {id, book, page, slug, lang, text, contact, website, ms}
// No account and no address kept: against automatic posting there are a field people do not see (website), a minimum
// time on the form (ms), the same-site check, size limits and a ceiling on reports an hour.
import { BOOK, json } from '../_lib/edits.js';
import { ensure } from '../_lib/reports.js';

const HOURLY = 60;
const str = (v, n) => (typeof v === 'string' ? v.normalize('NFC').trim().slice(0, n) : '');

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ error: 'no database bound' }, 503);
  if (request.headers.get('Origin') !== new URL(request.url).origin) return json({ error: 'cross-site write refused' }, 403);
  if (!(request.headers.get('Content-Type') || '').startsWith('application/json')) return json({ error: 'JSON only' }, 415);
  const raw = await request.text();
  if (raw.length > 20000) return json({ error: 'too large' }, 413);
  let b; try { b = JSON.parse(raw); } catch (e) { return json({ error: 'bad JSON' }, 400); }
  if (!b || typeof b !== 'object') return json({ error: 'bad JSON' }, 400);
  const text = str(b.text, 3000);
  if (!BOOK.test(String(b.book || '')) || !Number.isInteger(b.id) || b.id < 1) return json({ error: 'which article?' }, 400);
  if (text.length < 5) return json({ error: 'empty report' }, 400);
  if (b.website || !(b.ms >= 2000)) return json({ ok: true });   // a robot: answered as if saved
  await ensure(env.DB);
  const now = new Date(), hour = new Date(now - 3600e3).toISOString();
  const { n } = await env.DB.prepare('SELECT COUNT(*) AS n FROM reports WHERE date > ?1').bind(hour).first();
  if (n >= HOURLY) return json({ error: 'too many reports just now' }, 429);
  await env.DB.prepare('INSERT INTO reports (id, book, page, slug, lang, text, contact, date) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)')
    .bind(b.id, b.book, Number.isInteger(b.page) ? b.page : 0, str(b.slug, 200), b.lang === 'es' ? 'es' : 'en', text, str(b.contact, 200), now.toISOString()).run();
  return json({ ok: true });
}
