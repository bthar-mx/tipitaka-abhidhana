#!/usr/bin/env python3
"""The compound analysis of an article whose [ ] the OCR lost, ended by its headword (brief §104; item 7b).

The elements of a compound analysis spell the headword, sandhi aside: သသလေခါ = သသ + လေခါ. So where "A + B" stands after the
label with its brackets lost or misread ("ပူတိသီသ (တိ) ပူတိ+သီသါ မကောင်းသော"), the headword says where the analysis stops and
what its last letters are. Called by tools/abhidhana_articles.py for the books without PCED, on a located row with no analysis:

- the elements before each + are taken as read (one or two tokens, no asat, tone mark or Burmese particle in them);
- when they spell the headword's beginning exactly, the last element is the rest of the headword, in the index's spelling,
  provided what stands there looks like it (similarity ≥ 0.6);
- otherwise the last element is what stands after the last +, less a final ါ ာ ု ူ ျ ြ ိ ီ ် or ၇ that is the misread ], and the
  whole must be ≥ 0.84 like the headword and end as it ends.

Anything else is left unread. Such a row has `analysis_how: "headword"` and `analysis_bracket_damaged`; its body is unchanged.
Tested on vols. 1-19 against PCED's typed analyses: brief §104."""
import difflib, re

PALI_TRAIL = re.compile(r'[ါာုူျြိီ်၇]+')
NOT_PALI = re.compile(r'[်း့၏၍၌]')   # marks of Burmese words; an element of a Pāḷi analysis has none


def norm(s):
    for a, b in (('ါ', 'ာ'), ('ဩ', 'ော'), ('အ', ''), ('ဣ', 'ိ'), ('ဤ', 'ီ'), ('ဥ', 'ု'), ('ဦ', 'ူ'), ('ဧ', 'ေ')): s = s.replace(a, b)
    return re.sub(r'[^က-ဿ]', '', s).replace('်', '')


def sim(a, b): return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def after_label(raw):
    """what follows the headword and its label in the article's text as read, or None"""
    m = re.match(r'^[^\n]*?[()）(]\s*[^()\[\n]{0,14}[)\]]', raw) or re.match(r'^[က-ဿ\-]+\s*[(\[{][^\s+\[]{0,7}[\s\[]+', raw)
    return raw[m.end():] if m else None


def head_analysis(H, rest):
    L = rest.split('\n')[:5]; T = L[0]
    for x in L[1:]: T = re.sub(r'-\s*$', '', T) + x if re.search(r'-\s*$', T) else T + ' ' + x
    T = re.sub(r'^[\s\[\]()၊။.၂၇]+', '', T)
    if '+' not in T[:len(H) + 12]: return None
    P = []
    while len(P) <= 5:
        m = re.match(r'^\s*([က-ဿ]+(?:\s?[က-ဿ]+)?)\s*\+', T)
        if not m or NOT_PALI.search(m.group(1)): break
        P.append(m.group(1).replace(' ', '')); T = T[m.end():]
    m = re.match(r'^\s*([က-ဿ]+)', T)
    if not P or not m or NOT_PALI.search(m.group(1)): return None
    last, h, hh, pre = m.group(1), norm(H), re.sub(r'[^က-ဿ]', '', H), norm(''.join(P))
    if norm(hh).startswith(pre):
        k = next((i for i in range(1, len(hh)) if norm(hh[:i]) == pre and re.match(r'[က-အ]', hh[i]) and hh[i - 1] != '္'), None)
        rem = hh[k:] if k else ''
        if len(rem) >= 2 and sim(norm(last)[:len(norm(rem)) + 1], norm(rem)) >= .6: return ' + '.join(P + [rem])
    best = None
    for t in {last, *(last[:-k] for k in (1, 2, 3) if len(last) > k + 1 and PALI_TRAIL.fullmatch(last[-k:]))}:
        if t.endswith('္'): continue
        n = norm(t); key = (h.endswith(n) and len(n) >= 2, sim(pre + n, h), t == last)
        if best is None or key > best[0]: best = (key, t)
    if not best or not best[0][0] or best[0][1] < .84: return None
    return ' + '.join(P + [best[1]])


def apply(rows):
    """fills `analysis` in place on located rows that have none; how many"""
    n = 0
    for r in rows:
        if r.get('analysis') or r['located'] == 'unlocated' or not r.get('raw'): continue
        rest = after_label(r['raw']); a = rest and head_analysis(r['headword'], rest)
        if a: r['analysis'] = a; r['analysis_how'] = 'headword'; r['analysis_bracket_damaged'] = True; n += 1
    return n
