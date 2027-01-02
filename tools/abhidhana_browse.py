#!/usr/bin/env python3
"""Data for the Browse page (the site's home, /w/<headword>, /browse/<letter>/<syllable>).
Standard library only; called by tools/abhidhana_site.py with every book's records.

What it writes under site/dist/data/:
    nav.json            the 40 letters in the dictionary's order: roman, Burmese, entry count,
                        the books they occur in
    nav/<L>.json        one per letter (L = its number, 0-39): the thumb index, two levels --
                        group (the first two letters: ak-, ag-, ka- ...) and syllable (up to the
                        second vowel: aka-, akā-, akko- ...) -- each with its entry count and the
                        chunk files that hold its entries
    c/<n>.json          the articles, one file per group (split into parts of at most CHUNK
                        entries), in the dictionary's order; the records of tools/abhidhana_site.py
                        plus g (global order), k (book), sl (address), hn (homonym number),
                        see ([[iast, address]] for "see X"), cx (abbreviation index per citation),
                        cg (the citations whose work tools/abhidhana_citefold.py inferred)
    s/<L>.json          the search shard of a letter: [address, iast, Burmese, book, page, chunk], and for a
                        supplement row a seventh element, the volume it belongs to (kb)
    h/<n>.json          the head of each word's page, for functions/w/[[path]].js: {address: [iast, Burmese,
                        volume, homonym number or 0]}, in BUCKETS files by a hash of the address (brief §101)
    osbct/<vol>.json    {printed page: [paragraph, its first words there]} of the Sixth Council corpus, for the citations'
                        page links (`ol`; docs/osbct/, brief §104)
    fm/, mn/            inflected forms (abhidhana_forms.py) and the words of the Meanings (abhidhana_meansearch.py)
    abbr.json           the citation abbreviations of docs/introduction/citation-abbreviations.tsv

The order is the book's: the books in site/volumes.json order, each in index order -- except the
supplements bound in vol. 4/3 (docs/supplements.tsv, brief §78-79): each of those rows (book 4c, kb = the
volume it belongs to) is shown after its anchor row in that volume. Addresses (sl) are assigned in the
order without that move, so that no address changes; homonym numbers (hn) follow the order shown. Groups and
syllables are listed in the order they first occur, so the thumb index follows the printed
dictionary (niggahīta first, simple consonants before conjuncts) without a sorting rule.
The groups and syllables are computed on the romanised headword; a Burmese reader sees the
headwords in Burmese when that script is chosen, and the index keys in roman.
"""
import csv, json, re, unicodedata, zlib
from pathlib import Path
from abhidhana_osbct import cite_nums
import abhidhana_citefold as citefold   # damaged citation abbreviations (tooltip only)

ROOT = Path(__file__).resolve().parent.parent
CHUNK = 400
BUCKETS = 1024   # data/h/: as in functions/_lib/words.js
LETTERS = [('a', 'အ'), ('ā', 'အာ'), ('i', 'ဣ'), ('ī', 'ဤ'), ('u', 'ဥ'), ('ū', 'ဦ'), ('e', 'ဧ'), ('o', 'ဩ'),
           ('k', 'က'), ('kh', 'ခ'), ('g', 'ဂ'), ('gh', 'ဃ'), ('ṅ', 'င'), ('c', 'စ'), ('ch', 'ဆ'), ('j', 'ဇ'),
           ('jh', 'ဈ'), ('ñ', 'ဉ'), ('ṭ', 'ဋ'), ('ṭh', 'ဌ'), ('ḍ', 'ဍ'), ('ḍh', 'ဎ'), ('ṇ', 'ဏ'), ('t', 'တ'),
           ('th', 'ထ'), ('d', 'ဒ'), ('dh', 'ဓ'), ('n', 'န'), ('p', 'ပ'), ('ph', 'ဖ'), ('b', 'ဗ'), ('bh', 'ဘ'),
           ('m', 'မ'), ('y', 'ယ'), ('r', 'ရ'), ('l', 'လ'), ('v', 'ဝ'), ('s', 'သ'), ('h', 'ဟ'), ('ḷ', 'ဠ')]
LIDX = {ro: i for i, (ro, _) in enumerate(LETTERS)}
VOWELS = {'a', 'ā', 'i', 'ī', 'u', 'ū', 'e', 'o'}
# every Pāḷi letter in IAST, longest first, plus ṁ (niggahīta), which starts no word
TOKENS = sorted([ro for ro, _ in LETTERS] + ['ṁ'], key=len, reverse=True)
TOKRE = re.compile('|'.join(re.escape(t) for t in TOKENS))


def letters(iast):
    """IAST -> list of Pāḷi letters (unknown characters are dropped)"""
    s = unicodedata.normalize('NFC', (iast or '').lower()).replace('ṃ', 'ṁ').replace('l̤', 'ḷ')
    return TOKRE.findall(s)


def keys(iast):
    """(letter index, group key, syllable key) of a headword, or None"""
    L = letters(iast)
    if not L or L[0] not in LIDX: return None
    group = ''.join(L[:2])
    nv, k = 0, 0
    for k, x in enumerate(L):
        if x in VOWELS:
            nv += 1
            if nv == 2: break
    syll = ''.join(L[:k + 1]) if nv >= 2 else ''.join(L)
    return LIDX[L[0]], group, syll


def supplements():
    """docs/supplements.tsv -> {id: (belongs_to, after_id)} for the supplements bound in vol. 4/3"""
    f = ROOT / 'docs/supplements.tsv'
    if not f.exists(): return {}
    return {int(r['id']): (r['belongs_to'], int(r['after_id']))
            for r in csv.DictReader(f.open(encoding='utf-8'), delimiter='\t')}


def mynorm(t):
    return (t or '').replace('့်', '့်')


# --- citations: which abbreviation of the table a citation begins with ----------------------------
def abbreviations():
    f = ROOT / 'docs/introduction/citation-abbreviations.tsv'
    if not f.exists(): return [], {}
    rows = list(csv.DictReader(f.open(encoding='utf-8'), delimiter='\t'))
    out, key = [], {}
    for r in rows:
        g = lambda k: (r.get(k) or '').strip()
        out.append({'my': g('abbr_my'), 'ro': g('abbr_iast'), 'work': g('work'), 'list': g('list'),
                    'list_es': g('list_es'), 'list_no': g('list_no'), 'note_en': g('note_en'),
                    'note_es': g('note_es'), 'p': g('pdf_page'), 'st': g('status') or 'drafted'})
        for a in g('abbr_my').split('/'):   # "A / B": a spelling variant of the same work (vol. 15's key)
            key.setdefault(re.sub(r'[\s။]', '', mynorm(a)), len(out) - 1)
    return out, key


FOLD = [(r'၊(?:ဌ|္ဌ)$', '၊ဋ္ဌ'), (r'(?<=[^၊])ဋ္ဌ$', '၊ဋ္ဌ'), (r'၊(?:ဋံ|ဋိ)$', '၊ဋီ'), (r'(?<=[^၊])ဋီ$', '၊ဋီ')]


def cite_how(c, K, before=None, _again=False):
    """(index in the table of a citation's abbreviation or -1, inferred): exact, then with the OCR forms
    of the commentary marks folded (ဌ ္ဌ -> ဋ္ဌ, ဋံ ဋိ -> ဋီ) and a trailing သစ် ("new") dropped, then a stray
    word before it; inferred is True when tools/abhidhana_citefold.py had to guess the work (a damaged
    abbreviation, or a lost head taken from `before`, the body text just before the citation); last, when all
    of that fails, the same again on head_fold(c) (brief §93)"""
    m = re.match(r'^(.*?)[၀-၉0-9]', mynorm(c))
    k = re.sub(r'[\s။]', '', m.group(1) if m else c).rstrip('၊,.')
    if k in K: return K[k], False
    k2 = re.sub(r'၊?သစ်$', '', k)
    for a, b in FOLD: k2 = re.sub(a, b, k2)
    if k2 in K: return K[k2], False
    # a stray word before the abbreviation: the longest table key it ends with
    for n in range(k2.count('၊'), 0, -1):
        tail = '၊'.join(k2.split('၊')[-n:])
        if tail in K: return K[tail], False
    # a damaged abbreviation (tools/abhidhana_citefold.py): the tooltip only, the text shown is unchanged
    r = citefold.resolve(k, K)
    if r is not None: return K[r], True
    h = citefold.head(k, before)
    if h:
        x, _ = cite_how(h + '၊' + mynorm(c), K)
        if x >= 0: return x, True
    # the head as the ။ parser (brief §92) now keeps it, read again (brief §93): only when all the above failed
    if not _again:
        f, typo = head_fold(c)
        x, inf = cite_how(f, K, before, _again=True)
        if x >= 0: return x, inf or typo
    return -1, False


MARK = '(?:ဋ္ဌ|ဋီ|ဋိ|ဋံ|ဋ|ဌ)'   # the commentary marks as the OCR reads them


def head_fold(c):
    """(the citation with its head folded, whether HEADTYPO was used) -- brief §92-93: the parser of v0.29.1 keeps
    a head it used to cut off, in forms the folds above do not know: a line-end hyphen (အနု-ဋီ), ။ for ၊ (ဝိ။ဋ),
    a mark glued to its work (ထေရဋ, အဋီ), the print's သုတ္တနိ read with an asat (citefold.HEADTYPO). Here: "-" and
    spaces dropped, ။ in the head read as ၊, ၊ put before a mark that ends a part (သံဋံ၊သစ်), HEADTYPO applied to each part."""
    m = re.match(r'^(.*?)([၀-၉0-9].*)?$', mynorm(c), re.S)
    h, rest = m.group(1), m.group(2) or ''
    h = re.sub(r'၊+', '၊', re.sub(r'[\s\-–]', '', h).replace('။', '၊')).strip('၊')
    h = '၊'.join(re.sub(r'^(.*[^္])(' + MARK + r')$', r'\1၊\2', x) for x in h.split('၊'))   # a mark ending a part
    parts = h.split('၊'); p2 = [citefold.HEADTYPO.get(x, x) for x in parts]
    return '၊'.join(p2) + '၊' + rest, p2 != parts


def cite_key(c, K, before=None):
    return cite_how(c, K, before)[0]


def cite_befores(b, cs):
    """the body text before each citation (up to 60 characters), found in order, spaces ignored"""
    out, cur = [], 0
    for c in cs:
        m = re.compile(r'\s*'.join(map(re.escape, c))).search(b, cur) if c else None
        if m: out.append(b[max(0, m.start() - 60):m.start()]); cur = m.end()
        else: out.append(None)
    return out


def osbct():
    """docs/osbct/ (tools/abhidhana_osbct.py, brief §104) -> ({id: {j: [crc32, volume, page, paragraph, wording, off]}},
    {(abbreviation, volume cited): (OSBCT volume, first page, last page, page links allowed)}, pages.json)"""
    D = ROOT / 'docs/osbct'; L, W = {}, {}
    if not (D / 'works.tsv').exists(): return L, W, {}
    for f in sorted(D.glob('links-*.jsonl')):
        for line in f.open(encoding='utf-8'):
            r = json.loads(line); L[r['id']] = {x[0]: x[1:] for x in r['c']}
    for r in csv.DictReader((D / 'works.tsv').open(encoding='utf-8'), delimiter='\t'):
        W[(r['abbr'], int(r['volume']))] = (r['osbct'], int(r['first']), int(r['last']), r['page_links'] == '1')
    return L, W, json.loads((D / 'pages.json').read_text(encoding='utf-8'))


def bucket(sl):
    """the data/h/ file of an address: FNV-1a (32 bits) over its UTF-8 bytes, as in functions/_lib/words.js"""
    h = 0x811c9dc5
    for b in sl.encode('utf-8'): h = ((h ^ b) * 0x01000193) & 0xffffffff
    return h % BUCKETS


def twins():
    """{row id: (the id of the row that holds its article, evidence)} from docs/twins.tsv (tools/abhidhana_twins.py, brief §105)"""
    f = ROOT / 'docs/twins.tsv'
    return {int(c[0]): (int(c[3]), c[4]) for c in (l.split('\t') for l in f.read_text(encoding='utf-8').splitlines()[1:])} if f.exists() else {}


# --- the build -------------------------------------------------------------------------------------
def build(OUT, vols, book_records, dump):
    """vols: site/volumes.json rows; book_records: {book: [records]} in index order"""
    ABBR, AK = abbreviations()
    E = []   # every record, in the dictionary's order
    for v in vols:
        for d in book_records.get(v['id'], []):
            d['k'] = v['id']; E.append(d)
    # addresses: the IAST headword; homonyms (same IAST) get -2, -3 in the index's order -- the order
    # before the supplements are moved (brief §79), so that every address stays what it was
    seen = {}
    for d in E:
        base = unicodedata.normalize('NFC', d.get('r') or '').strip().replace('ḷ', 'l\u0324') or f"id-{d['i']}"   # the address keeps l̤ (brief §104)
        base = re.sub(r'[\s/?#%]+', '-', base)
        n = seen.get(base, 0) + 1; seen[base] = n
        d['sl'] = base if n == 1 else f'{base}-{n}'
    first = {}
    for d in E:
        first.setdefault(unicodedata.normalize('NFC', d.get('r') or ''), d['sl'])
    # the supplements bound in 4/3: each after its anchor row in the volume it belongs to (in id order
    # when several share an anchor); then the global order g is the order shown
    SUP = supplements()
    after = {}
    for d in E:
        if d['i'] in SUP and d['k'] == '4c': after.setdefault(SUP[d['i']][1], []).append(d)
    moved = {id(d) for ds in after.values() for d in ds}
    E2 = []
    for d in E:
        if id(d) in moved: continue
        E2.append(d); E2 += after.pop(d['i'], [])
    if after: raise SystemExit(f'docs/supplements.tsv: anchors not found: {sorted(after)[:5]}')
    assert len(E2) == len(E), (len(E2), len(E))
    E = E2
    for g, d in enumerate(E): d['g'] = g
    # the Meaning box: [[iast]] (a "see X" in a translation) linked when X is a headword; [[iast|]] when
    # it is not (shown in italics), so that the editor's form can give back the source text (brief §52)
    def link(m):
        x = m.group(1); sl = first.get(unicodedata.normalize('NFC', x))
        return f'[[{x}|{sl or ""}]]'
    for d in E:
        for v in (d.get('t') or {}).values():
            if '[[' in v['x']: v['x'] = re.sub(r'\[\[([^\]|]+)\]\]', link, v['x'])
    # two spellings, one printed article: tw on the row without it, [address, roman, Burmese, 1 when only probable]; on the row
    # that holds it, tv: [[address, roman, Burmese]]
    byid = {d['i']: d for d in E}; ntw = 0
    for i, (h, ev) in twins().items():
        d, x = byid.get(i), byid.get(h)
        if not d or not x or d.get('x') != 'u' or x.get('x') == 'u': continue   # found since: docs/twins.tsv is older than the articles
        d['tw'] = [x['sl'], x.get('r') or '', x['h']] + ([1] if ev == 'spelling' else []); ntw += 1
        if d.get('r') != x.get('r'): x.setdefault('tv', []).append([d['sl'], d.get('r') or '', d['h']])
    print(f'index rows sent to the article of their other spelling: {ntw:,}')
    OL, OW, OP = osbct(); ost = {'passage': 0, 'page': 0, 'stale': 0}
    COMM = {}   # a work cited with a volume only its commentary has (ဇာ၊ ၅၊ ဓမ္မ၊ ၂): the abbreviation of the commentary
    for (a, n), w in OW.items():
        for x, r in enumerate(ABBR):
            if r['my'] != a and r['my'].split(' / ')[0] == a + '၊ ဋ္ဌ' and OW.get((r['my'], n), ('',))[0] == w[0]: COMM[(a, n)] = x
    homs = {}   # homonym numbers in the order shown (the -N of an address keeps the index's order)
    for d in E: homs.setdefault(d['sl'].rsplit('-', 1)[0] if re.search(r'-\d+$', d['sl']) else d['sl'], []).append(d)
    for base, ds in homs.items():
        if len(ds) > 1:
            for n, d in enumerate(ds, 1): d['hn'] = n
    # "see X": a Pāḷi span followed by ကြည့် (or လည်း ကြည့်), linked when X is a headword
    for d in E:
        b = d.get('b') or ''; see = []
        for sp in d.get('sp') or []:
            after = b[sp[1]:sp[1] + 16]
            if re.match(r'^\s*-?\s*(?:\([^)]{0,6}\)\s*-?\s*)?(?:တို့\s*)?(?:လည်း\s*)?ကြည့်', mynorm(after)):
                x = first.get(unicodedata.normalize('NFC', sp[2]))
                if x and x != d['sl']: see.append([sp[2], x])
        if see: d['see'] = see
        if d.get('c') and AK:
            hw = [cite_how(c, AK, bf) for c, bf in zip(d['c'], cite_befores(d.get('b') or '', d['c']))]
            cx = [x for x, _ in hw]
            if any(x >= 0 for x in cx):
                d['cx'] = cx
                cf = [j for j, (x, inf) in enumerate(hw) if inf]
                if cf: d['cg'] = cf   # the work inferred by abhidhana_citefold: the tooltip says "read as …"
                # ol: where each citation opens in the Sixth Council corpus (buddha-dhamma.net): 0, or [volume, page], or
                # [volume, page, paragraph, its wording there, 1 when it stands on another page than the one read]
                ol, mine = [], OL.get(d['i'], {})
                for j, (c, x) in enumerate(zip(d['c'], cx)):
                    k = cite_nums(c) if x >= 0 else None; w = OW.get((ABBR[x]['my'], k[0])) if k else None; m = mine.get(j)
                    if m and m[0] != zlib.crc32(c.encode()): m = None; ost['stale'] += 1
                    if m: ol.append([m[1], m[2], m[3], m[4]] + ([1] if m[5] else [])); ost['passage'] += 1
                    elif w and w[3] and w[1] <= k[1] <= w[2] and str(k[1]) in OP.get(w[0], {}): ol.append([w[0], k[1]]); ost['page'] += 1
                    else: ol.append(0)
                    if k and (ABBR[x]['my'], k[0]) in COMM:
                        d.setdefault('cw', {})[j] = x; cx[j] = COMM[(ABBR[x]['my'], k[0])]   # cw: as printed, for abhidhana_osbct.py
                        if j not in d.get('cg', []): d['cg'] = sorted(d.get('cg', []) + [j])
                if any(ol): d['ol'] = ol
    # the thumb index and the chunks
    nav = [{'ro': ro, 'my': my, 'n': 0, 'books': [], 'groups': []} for ro, my in LETTERS]
    G = {}   # (letter, group) -> {'k', 'subs': {syll: [records]}, 'order': [syll]}
    other = []
    for d in E:
        kk = keys(d.get('r'))
        if not kk: other.append(d); continue
        li, gk, sk = kk
        L = nav[li]; L['n'] += 1
        vb = d.get('kb') or d['k']   # a supplement row counts for the volume it belongs to
        if vb not in L['books']: L['books'].append(vb)
        if (li, gk) not in G:
            G[(li, gk)] = {'k': gk, 'subs': {}, 'order': []}; L['groups'].append(G[(li, gk)])
        grp = G[(li, gk)]
        if sk not in grp['subs']: grp['subs'][sk] = []; grp['order'].append(sk)
        grp['subs'][sk].append(d)
    (OUT / 'data/c').mkdir(parents=True, exist_ok=True); (OUT / 'data/nav').mkdir(exist_ok=True)
    (OUT / 'data/s').mkdir(exist_ok=True)
    cn = 0; chunk_of = {}; ngroups = 0
    for li, L in enumerate(nav):
        out = []; shard = []
        for grp in L['groups']:
            recs = [d for sk in grp['order'] for d in grp['subs'][sk]]
            recs.sort(key=lambda d: d['g'])
            parts = [recs[i:i + CHUNK] for i in range(0, len(recs), CHUNK)]
            names = []
            for part in parts:
                name = str(cn); cn += 1; names.append(name)
                for d in part: chunk_of[d['g']] = name
                dump(OUT / f'data/c/{name}.json', part)
            subs = []
            for sk in grp['order']:
                cs = sorted({chunk_of[d['g']] for d in grp['subs'][sk]}, key=int)
                subs.append({'k': sk, 'n': len(grp['subs'][sk]), 'c': cs})
            out.append({'k': grp['k'], 'n': len(recs), 'subs': subs})
            shard += [[d['sl'], d.get('r', ''), d['h'], d['k'], d['p'], chunk_of[d['g']], d.get('kb') or 0, d['g'], d.get('hn', 0)]
                      for d in recs]
        dump(OUT / f'data/nav/{li}.json', out)
        L['groups'] = len(out); ngroups += len(out)
        dump(OUT / f'data/s/{li}.json', shard)
    if other:   # headwords with no romanisation: kept findable by address, in a last chunk
        name = str(cn); cn += 1
        for d in other: chunk_of[d['g']] = name
        dump(OUT / f'data/c/{name}.json', other)
        dump(OUT / 'data/s/x.json', [[d['sl'], d.get('r', ''), d['h'], d['k'], d['p'], name, d.get('kb') or 0, d['g'], d.get('hn', 0)]
                                     for d in other])
    dump(OUT / 'data/nav.json', {'letters': nav, 'total': len(E), 'unsorted': len(other)})
    dump(OUT / 'data/abbr.json', ABBR)
    VN = {v['id']: v['n'] for v in vols}
    heads = [{} for _ in range(BUCKETS)]   # the title and description of /w/<sl> (brief §101)
    for d in E: heads[bucket(d['sl'])][d['sl']] = [d.get('r') or '', d['h'], VN[d.get('kb') or d['k']], d.get('hn', 0)]
    (OUT / 'data/h').mkdir(exist_ok=True)
    for n, x in enumerate(heads): dump(OUT / f'data/h/{n}.json', x)
    (OUT / 'data/osbct').mkdir(exist_ok=True)
    for v, D in OP.items(): dump(OUT / f'data/osbct/{v}.json', D)
    print(f'citations opening in the Tipiṭaka: {ost["passage"]:,} at the passage, {ost["page"]:,} at the page'
          + (f'; {ost["stale"]:,} links out of date: run tools/abhidhana_osbct.py again' if ost['stale'] else ''))
    from abhidhana_forms import build as forms_build; forms_build(OUT, first, dump)        # inflected forms (brief §104)
    from abhidhana_meansearch import build as mean_build; mean_build(OUT, E, dump)         # search by meaning (brief §104)
    from abhidhana_fulltext import build as fulltext_build   # the words inside the articles (brief §98)
    fulltext_build(OUT, E, dump)
    matched =sum(1 for d in E for x in d.get('cx', []) if x >= 0)
    inferred = sum(len(d.get('cg', [])) for d in E)
    cites = sum(len(d.get('c') or []) for d in E)
    print(f'browse: {len(E):,} entries, {ngroups:,} groups, {cn:,} chunks; '
          f'see-links {sum(len(d.get("see", [])) for d in E):,}; citations matched {matched:,} of {cites:,} '
          f'({100 * matched / max(1, cites):.1f}%; inferred {inferred:,}); without romanisation {len(other)}; '
          f'supplement rows placed {len(moved)}')
