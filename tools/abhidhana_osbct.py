#!/usr/bin/env python3
"""Link the dictionary's citations to the passage in the IEBH's Sixth Council corpus (OSBCT, buddha-dhamma.net). Brief §104.

    git clone --depth 1 https://github.com/bthar-mx/OSBCT ../OSBCT
    ABHIDHANA_SITE_OUT=/tmp/dist python3 tools/abhidhana_site.py      # the built records are the input
    python3 tools/abhidhana_osbct.py --osbct ../OSBCT --dist /tmp/dist

Needs numpy (the site build does not: it only reads what this writes). Run again when the article step has changed
citations; a line whose citation has changed since is ignored by the build (the `h` check below), never mislinked.

The dictionary cites the Sixth Council edition by work, volume and page, and OSBCT carries that edition's printed page
numbers. Two kinds of link come out of it:

  passage   the Pāḷi quoted just before the citation is found, letter by letter (12-letter windows, diacritics and
            spaces ignored), on the cited page of the cited work (or the page beside it): the link opens the paragraph,
            and the corpus's own proofed wording is kept to show beside the OCR.
  page      the quotation is missing, too short or not found there: the link opens the cited page. Only for a work and
            volume whose numbering the passages prove (WORKS below), and a page inside the range they span.

Writes (committed):
  docs/osbct/links-<book>.jsonl   {"id":…, "c":[[j, h, volume, printed page, paragraph, wording, off], …]}: the passages.
                                  j the citation's place in the record, h crc32 of its text, off 1 when the passage
                                  stands on another page of the cited volume than the page as read (an OCR slip in the
                                  number, or another occurrence)
  docs/osbct/works.tsv            abbreviation, volume cited, OSBCT volume, first and last page linked, and the counts
                                  that prove it
  docs/osbct/pages.json           {OSBCT volume: {printed page: [paragraph, its first words on that page]}}
"""
import argparse, collections, csv, glob, json, os, re, unicodedata, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N = 12
MYD = str.maketrans('၀၁၂၃၄၅၆၇၈၉', '0123456789')
TAB = {}


def fold(s):
    return re.sub(r'[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower())


def foldmap(s):
    """the folded letters of s and, for each, its place in s"""
    out, pos = [], []
    for i, ch in enumerate(s):
        f = TAB.get(ch)
        if f is None: f = TAB[ch] = fold(ch)
        for c in f: out.append(c); pos.append(i)
    return ''.join(out), pos


def hashes(np, a):
    h = np.zeros(max(0, len(a) - N + 1), dtype=np.uint64)
    for k in range(N): h = h * np.uint64(27) + (a[k:len(a) - N + 1 + k] - np.uint64(97))
    return h


def corpus(site):
    vols = sorted(os.path.basename(f)[:-5] for f in glob.glob(f'{site}/[0-9]*.json'))
    seg, texts, L = [], [], 0       # seg: (start, volume, printed page, paragraph, a, b)
    P = {}
    for v in vols:
        ps = json.load(open(f'{site}/{v}.json'))['paragraphs']; P[v] = ps
        f = f'{site}/reader/pbreak/{v}.json'
        B = json.load(open(f)) if os.path.exists(f) else {}
        for i, p in enumerate(ps):
            cuts = [(0, p['printed'] or 0)] + [(b[0], b[1]) for b in B.get(str(i), [])]
            for (a, q), (b, _) in zip(cuts, cuts[1:] + [(len(p['text']), 0)]):
                t = fold(p['text'][a:b])
                if t: seg.append((L, v, q, i, a, b)); texts.append(t); L += len(t)
    return vols, P, seg, ''.join(texts).encode()


def cite_nums(c):
    """(volume or 0, page) as a citation gives them, or None: \"vi ṭṭha 1. 23\" -> (1, 23), \"dhamma. 36\" -> (0, 36)"""
    n = [int(z) for z in re.findall(r'\d+', (c or '').translate(MYD))]
    return None if not n else (n[0], n[1]) if len(n) >= 2 else (0, n[0])


def stretch(v, slack=12):
    """(windows, first letter, last letter) of the longest stretch of one segment that runs beside the quotation: windows whose
    distance between corpus and quotation stays within `slack` letters, so that a phrase repeated elsewhere on the page
    does not count and the wording kept is the quotation's own"""
    v = sorted(v); best = (0, 0, 0); a = 0
    for b in range(len(v)):
        while v[b][0] - v[a][0] > slack: a += 1
        if b - a + 1 > best[0]: best = (b - a + 1, min(x[1] for x in v[a:b + 1]), max(x[1] for x in v[a:b + 1]) + N)
    return best


def words_at(text, a, n=5):
    return ' '.join(re.findall(r"[^\s“”‘’\"'.,;:?!()\[\]–—-]+", text[a:a + 120])[:n])


def main():
    import numpy as np
    ap = argparse.ArgumentParser(); ap.add_argument('--osbct', required=True); ap.add_argument('--dist', required=True)
    A = ap.parse_args()
    vols, P, seg, txt = corpus(f'{A.osbct}/site')
    starts = np.array([s[0] for s in seg])
    arr = np.frombuffer(txt, dtype=np.uint8).astype(np.uint64)
    h = hashes(np, arr); order = np.argsort(h, kind='stable'); hs = h[order]
    print(f'corpus: {len(vols)} volumes, {len(txt):,} letters')
    AB = json.load(open(f'{A.dist}/data/abbr.json'))

    # 1. every citation with Pāḷi just before it: where its letters stand in the corpus
    rows = []; ncit = 0
    for f in sorted(glob.glob(f'{A.dist}/data/c/*.json')):
        for d in json.load(open(f)):
            b = d.get('b') or ''; cur = prev = 0
            for j, c in enumerate(d.get('c') or []):
                ncit += 1
                m = re.compile(r'\s*'.join(map(re.escape, c))).search(b, cur) if c else None
                x = d.get('cw', {}).get(str(j), d['cx'][j]) if d.get('cx') else -1   # the abbreviation printed, not the site's correction of it
                nums = [int(z) for z in re.findall(r'\d+', c.translate(MYD))]
                hits = {}
                if m:
                    s, e = m.span(); cur = e
                    sp = [z for z in d.get('sp') or [] if z[0] >= prev and z[1] <= s and s - z[1] < 8]
                    prev = e
                    if x >= 0 and nums and sp:
                        q = fold(' '.join(z[2] for z in d['sp'] if z[0] >= max(0, s - 160) and z[1] <= s and z[1] > sp[-1][0] - 90))[-110:]
                        if len(q) >= 22:
                            V = collections.defaultdict(list)
                            for qi, g in enumerate(hashes(np, np.frombuffer(q.encode(), dtype=np.uint8).astype(np.uint64)).tolist()):
                                lo, hi = np.searchsorted(hs, np.uint64(g)), np.searchsorted(hs, np.uint64(g), side='right')
                                if 0 < hi - lo <= 60:
                                    for o in order[lo:hi].tolist():
                                        V[int(np.searchsorted(starts, o, side='right')) - 1].append((o - qi, o))
                            hits = {k: r for k, v in V.items() for r in [stretch(v)] if r[0] >= 4}
                            hits['n'] = len(q) - N + 1
                rows.append((d['k'], d['i'], j, c, x, nums, hits))
    print(f'{ncit:,} citations; {sum(bool(r[6]) for r in rows):,} with a quotation to look for')

    # 2. which OSBCT volume each (abbreviation, volume) is, and whether its pages agree
    def key(x, nums): return (x, nums[0], nums[1]) if len(nums) >= 2 else (x, 0, nums[0])
    G = collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); R = collections.defaultdict(list)
    for k, i, j, c, x, nums, H in rows:
        if x < 0 or not nums or len(H) < 2: continue
        x, v, p = key(x, nums)
        for V in {seg[s][1] for s in H if s != 'n'}:
            dd = min((seg[s][2] - p for s in H if s != 'n' and seg[s][1] == V), key=abs)
            G[(x, v)][V]['n'] += 1
            if abs(dd) <= 3: G[(x, v)][V][dd] += 1
            if dd == 0: R[(x, v, V)].append(p)
    W = {}
    for (x, v), g in G.items():
        V = max(g, key=lambda q: g[q][0]); e = g[V][0]; near = sum(g[V][d] for d in (-3, -2, -1, 1, 2, 3))
        if e < 15 or e < .5 * g[V]['n']: continue
        if v == 0 and sum(1 for q in g if g[q]['n'] > .35 * g[V]['n']) > 1 and e < .7 * g[V]['n']: continue
        ps = sorted(R[(x, v, V)]); W[(x, v)] = dict(V=V, exact=e, near=near, n=g[V]['n'], lo=ps[len(ps) // 200], hi=ps[-1 - len(ps) // 200],
                                                     pages=e / (e + near) >= .8 and e >= .7 * g[V]['n'])
    # a work cited without its volume number: the volumes the numbered citations prove
    multi = collections.defaultdict(list)
    for (x, v), w in W.items():
        if v: multi[x].append(w['V'])

    # 3. the links
    OUT = ROOT / 'docs/osbct'; OUT.mkdir(parents=True, exist_ok=True)
    by = collections.defaultdict(lambda: collections.defaultdict(list)); st = collections.Counter(); tested = collections.Counter()
    for k, i, j, c, x, nums, H in rows:
        if x < 0 or not nums: st['no work or number'] += 1; continue
        x, v, p = key(x, nums); w = W.get((x, v))
        Vs = [w['V']] if w else (multi.get(x, []) if v == 0 else [])
        cand = [(s, *H[s]) for s in H if s != 'n' and seg[s][1] in Vs]
        best = None; off = 0
        if cand:
            on = [q for q in cand if abs(seg[q[0]][2] - p) <= 1]
            if on: best = max(on, key=lambda q: (q[1], -abs(seg[q[0]][2] - p)))
            elif w:
                top = max(q[1] for q in cand); ok = [q for q in cand if q[1] >= .8 * top]
                if len({seg[q[0]][2] for q in ok}) == 1 and top >= max(15, .6 * H['n']): best = ok[0]; off = 1
            if w: tested['on page' if best and not off else 'elsewhere, one place' if best else 'elsewhere'] += 1
        if best:
            s, n, a, b = best; _, V, q, par, sa, sb = seg[s]; text = P[V][par]['text'][sa:sb]
            _, pos = foldmap(text); a, b = pos[max(0, a - starts[s])], pos[min(len(pos) - 1, b - 1 - starts[s])] + 1
            while a > 0 and not text[a - 1].isspace(): a -= 1
            while b < len(text) and not text[b].isspace(): b += 1
            by[k][i].append([j, zlib.crc32(c.encode()), V, q, par, re.sub(r'\s+', ' ', text[a:b]).strip(), off])
            st['passage' if not off else 'passage, other page'] += 1
        elif w and w['pages'] and w['lo'] - 2 <= p <= w['hi'] + 2: st['page'] += 1
        else: st['none'] += 1
    for f in OUT.glob('links-*.jsonl'): f.unlink()
    for k, D in by.items():
        with open(OUT / f'links-{k}.jsonl', 'w', encoding='utf-8') as f:
            for i in sorted(D): f.write(json.dumps({'id': i, 'c': D[i]}, ensure_ascii=False, separators=(',', ':')) + '\n')
    with open(OUT / 'works.tsv', 'w', encoding='utf-8') as f:
        f.write('abbr_iast\tabbr\tvolume\tosbct\tfirst\tlast\tpage_links\ton_page\twithin_3\tfound_in_volume\n')
        for (x, v), w in sorted(W.items()):
            f.write('\t'.join(map(str, [AB[x]['ro'], AB[x]['my'], v, w['V'], max(1, w['lo'] - 2), w['hi'] + 2, int(w['pages']), w['exact'], w['near'], w['n']])) + '\n')
    used = {w['V'] for w in W.values()}; pages = {}
    for v in sorted(used):
        D = pages[v] = {}
        for s in seg:
            if s[1] == v and s[2] and str(s[2]) not in D: D[str(s[2])] = [s[3], words_at(P[v][s[3]]['text'], s[4])]
    json.dump(pages, open(OUT / 'pages.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(dict(st)); print('of the citations whose quotation stands in the cited volume:', dict(tested))
    print(f'{len(W)} works and volumes; {sum(w["pages"] for w in W.values())} with page links')


if __name__ == '__main__': main()
