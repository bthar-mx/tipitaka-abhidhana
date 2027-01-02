#!/usr/bin/env python3
"""Index rows that share one printed article with the row beside them (brief §105).

    python3 tools/abhidhana_twins.py            # writes docs/twins.tsv, prints the counts

The dictionary prints two spellings of a word in one headword, the second in brackets: သုခပ(ပ္ပ)စ္စယ is sukhapaccaya and
sukhappaccaya. The app's index gives each spelling its own row. The article step finds the article for one of them, and the
other stays 'unlocated': on the site, a page that says the article was not found. This pairs them, so that the site can send
the reader to the article. No article, Meaning or address changes.

A pair: an unlocated row and a located one next to it in the index, on the same page or the next, whose headwords differ
only in a doubled consonant or a long vowel. Evidence, strongest first:

  image       read on the page image (same_as of docs/homonyms-checked.tsv)
  definition  PCED has both rows and its definitions, as drafted in docs/translation/meanings, are the same
  bracket     the bracketed spelling was read in the headword (books without PCED)
  spelling    nothing but the spelling, and the two differ inside the word, not at its end: probable. In the books with PCED
              429 of 457 such pairs had the same definition; on the page image 16 of 16 seen were one article

Left out: pairs to which PCED gives different definitions (-ti / -tī, -anta / -antā: other words), and pairs without PCED or
bracket that differ at the end. A pair seen to be wrong goes in NOT_TWINS."""
import collections, difflib, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
LABEL = re.compile(r'^(တိ|န|ပု|ပုန|ထီ|ထိ|ထိန|ကြိ|ကြ|ဗျ|ကာ|ဝိ|သံ|ဘာဝ|ကမ္မ|နာမ|ပ|[က-င]|[၀-၉ဝရ]+)+$')
NOT_TWINS = set()


def key(s):
    for a, b in zip('āīū', 'aiu'): s = s.replace(a, b)
    s = re.sub(r'([kgcjṭḍtdpb])\1h', r'\1h', s)
    return re.sub(r'(.)\1', r'\1', s)


def bracketed(h):
    """the spelling in brackets inside the headword of article h, '' if none is read"""
    s = re.sub(r'\s+', '', h.get('raw') or (h.get('headword_ocr') or '') + (h.get('body') or ''))
    i = s.find('(')
    if i < 0 or i > len(h['headword']) + 2 or ')' not in s[i + 1:i + 12]: return ''
    v = s[i + 1:s.index(')', i)]
    if not v or len(v) > 8 or '[' in v or '(' in v or LABEL.match(re.sub('[၊။]', '', v)): return ''
    return v


def meanings(book):
    f = ROOT / f'docs/translation/meanings/{book}.jsonl'
    return {m['id']: m for m in map(json.loads, f.open(encoding='utf-8'))} if f.exists() else {}


def pairs(book):
    """(row, article id, evidence, bracketed spelling)"""
    A = [json.loads(l) for l in (ROOT / f'ocr/{book}/articles.jsonl').open(encoding='utf-8')]; M = meanings(book)
    pced = lambda i: M.get(i, {}).get('source') == 'pced'
    for k, a in enumerate(A):
        if a['located'] != 'unlocated' or a['id'] in NOT_TWINS: continue
        if a.get('same_as'): yield a, a['same_as'], 'image', ''; continue
        c = [A[j] for j in (k + 1, k - 1) if 0 <= j < len(A) and A[j]['located'] != 'unlocated' and A[j]['headword'] != a['headword']
             and abs(A[j]['pdf_page'] - a['pdf_page']) <= 1 and key(A[j]['iast']) == key(a['iast'])]
        if not c: continue
        h = next((h for h in c if bracketed(h)), c[0]); v = bracketed(h)
        if pced(a['id']) and pced(h['id']):
            if difflib.SequenceMatcher(None, M[a['id']]['es'], M[h['id']]['es'], autojunk=False).ratio() > .8: yield a, h['id'], 'definition', v
        elif v: yield a, h['id'], 'bracket', v
        elif a['iast'][-2:] == h['iast'][-2:]: yield a, h['id'], 'spelling', ''


def main():
    n = collections.Counter(); out = ['id\tbook\tiast\tarticle\tevidence\tin_brackets']
    for d in sorted((ROOT / 'ocr').glob('*/articles.jsonl')):
        for a, h, ev, v in pairs(d.parent.name):
            out.append(f"{a['id']}\t{d.parent.name}\t{a['iast']}\t{h}\t{ev}\t{v}"); n[ev] += 1
    (ROOT / 'docs/twins.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8'); print(dict(n), sum(n.values()))


if __name__ == '__main__': main()
