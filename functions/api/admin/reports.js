// /api/admin/reports — readers' reports, for the editor (behind Access; functions/api/admin/_middleware.js).
//   GET                      the reports, newest first
//   POST {n, status}         status: open | done
import { json } from '../../_lib/edits.js';
import { ensure } from '../../_lib/reports.js';

export async function onRequestGet({ env }) {
  if (!env.DB) return json({ error: 'no database bound' }, 503);
  await ensure(env.DB);
  const rows = (await env.DB.prepare('SELECT rowid AS n, id, book, page, slug, lang, text, contact, status, date FROM reports ORDER BY rowid DESC LIMIT 500').all()).results;
  return json({ reports: rows });
}

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ error: 'no database bound' }, 503);
  let b; try { b = await request.json(); } catch (e) { return json({ error: 'bad JSON' }, 400); }
  if (!b || !Number.isInteger(b.n) || !['open', 'done'].includes(b.status)) return json({ error: 'n and status (open, done)' }, 400);
  await ensure(env.DB);
  await env.DB.prepare('UPDATE reports SET status = ?1 WHERE rowid = ?2').bind(b.status, b.n).run();
  return json({ ok: true });
}
