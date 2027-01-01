// The head of a word's page (functions/w/[[path]].js). bucket() must match tools/abhidhana_browse.py, and
// headText() the function of the same name in site/src/assets/browse.js (site/test/words/run.sh checks both).
export const BUCKETS = 1024;

// the file of a headword's address: FNV-1a (32 bits) over its UTF-8 bytes
export function bucket(sl) {
  let h = 0x811c9dc5;
  for (const b of new TextEncoder().encode(sl)) h = Math.imul(h ^ b, 0x01000193) >>> 0;
  return h % BUCKETS;
}

// r: the headword in roman; h: in Burmese; vol: the volume as printed (4/3); hn: the homonym number, or 0
export function headText(r, h, vol, hn) {
  const w = (r || h) + (hn ? ` (${hn})` : '');
  return {
    title: `${w}: Pāḷi–Burmese dictionary`,
    desc: `${w}${r ? `, ${h}` : ''}: article in vol. ${vol} of the Tipiṭaka Pāḷi-Myanmā Abhidhāna, the Pāḷi–Burmese dictionary of the Tipiṭaka, ` +
      'with the printed page beside it. Unproofed OCR; translations are drafts until reviewed.',
  };
}
