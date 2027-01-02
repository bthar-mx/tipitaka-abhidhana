// Readers' error reports (brief §104), in the editor's D1 database (DB): a table of its own, made on first use, so that
// nothing has to be run by hand. A report is shown only to the signed-in editor (/edit/), never on the site.
const TABLE = `CREATE TABLE IF NOT EXISTS reports (
  id INTEGER NOT NULL, book TEXT NOT NULL, page INTEGER NOT NULL DEFAULT 0, slug TEXT NOT NULL DEFAULT '', lang TEXT NOT NULL DEFAULT '',
  text TEXT NOT NULL, contact TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'open', date TEXT NOT NULL)`;
export const ensure = db => db.prepare(TABLE).run();
