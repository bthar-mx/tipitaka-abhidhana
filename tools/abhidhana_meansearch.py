#!/usr/bin/env python3
"""Search by meaning: the Spanish and English words of the Meaning boxes (brief §104). Called by tools/abhidhana_browse.py.

Writes, for each language L (es, en), under site/dist/data/mn/L/:
    meta.json     {"keys": [...], "block": B, "forms": n, "articles": n}
    s/<key>.json  {word: "gs,gs,…"}: the articles whose Meaning has the word, as ordinals in the dictionary's order (delta,
                  base 36) each followed by one base-36 digit s: how well the article answers for the word, 0 the best. It
                  grows with the words that come before it in the Meaning, the Meaning's length and the headword's: for
                  "compasión", karuṇā comes before mahākaruṇāsamāpatti
    d/<n>.json    [the Meaning's first characters, for the result line] of the articles B*n … B*n+B-1

Left out: Pāḷi kept in the text (*…*, [[…]]), Burmese (‹…›), cross-reference words and the commonest small words."""
import re, unicodedata
from collections import defaultdict
from abhidhana_fulltext import BLOCK, b36, fold, shards

SHOW = 110
WORD = re.compile(r"[a-záéíóúüñàèç]+", re.I)
DROP = re.compile(r'\[\[[^\]]*\]\]|\*[^*]*\*|‹[^›]*›|⟦[^⟧]*⟧')
STOP = {'es': set('''a al algo ante aquel aquella aquello asi como con cual cuyo cuya de del desde donde dos e el ella en entre era es esa ese eso
    esta este esto etc fue ha haber habiendo han hay la las le les lo los mas me mismo misma muy ni no o para pero por que quien se sea segun ser si sido sin
    sobre son su sus tambien te tiene tienen un una uno unos unas vease veanse y ya dicho dicha suele haciendo hecho hecha siendo ido mismo adjetivo sustantivo'''.split()),
        'en': set('''a also an and another any are as at be been being but by did do does done etc for from had has have having he her him his if in into is it
    its itself no not of off on one or out own same see she so some such than that the their them there these they this those to too up upon was were what when
    where which who whom whose will with would adjective noun'''.split())}
STOP = {k: {fold(w) for w in v} for k, v in STOP.items()}


def plain(x):
    x = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', r'\1', x); x = re.sub(r'\*([^*]+)\*', r'\1', x)
    return re.sub(r'\s+', ' ', x).strip()


def build(OUT, E, dump):
    for lang in ('es', 'en'):
        post = defaultdict(list); n = 0; lines = []
        for d in E:
            t = ((d.get('t') or {}).get(lang) or {}).get('x') or ''
            p = plain(t); lines.append(p if len(p) <= SHOW else p[:SHOW].rsplit(' ', 1)[0] + ' …')
            if not t: continue
            W = [w for w in (unicodedata.normalize('NFC', w).lower() for w in WORD.findall(DROP.sub(' ', t))) if len(w) > 1 and fold(w) not in STOP[lang]]
            if not W: continue
            n += 1; seen = set(); L = len(d.get('r') or '') / 3
            for i, w in enumerate(W):
                if w in seen: continue
                seen.add(w); post[w].append((d['g'], min(35, round(i * 1.5 + min(len(W), 24) * .5 + L))))
        enc = {}
        for w, ps in post.items():
            prev, o = 0, []
            for g, s in ps: o.append(b36(g - prev) + b36(s)); prev = g
            enc[w] = ','.join(o)
        S = shards(enc); D = OUT / f'data/mn/{lang}'
        (D / 's').mkdir(parents=True, exist_ok=True); (D / 'd').mkdir(exist_ok=True)
        for k, g in S.items(): dump(D / f's/{k}.json', g)
        for i in range(0, len(lines), BLOCK): dump(D / f'd/{i // BLOCK}.json', lines[i:i + BLOCK])
        dump(D / 'meta.json', {'keys': sorted(S), 'block': BLOCK, 'forms': len(post), 'articles': n})
        mb = sum(f.stat().st_size for f in D.rglob('*.json')) / 1e6
        print(f'meanings ({lang}): {len(post):,} words in {n:,} articles; {len(S)} files, {mb:.1f} MB with the result lines')
