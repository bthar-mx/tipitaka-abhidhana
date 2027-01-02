#!/usr/bin/env python3
"""Inflected forms: dhammesu → dhamma, rañño → rāja (brief §104). Called by tools/abhidhana_browse.py.

The table is docs/forms/dpd-forms.json.gz, {form: [headwords of this dictionary]}, taken from the Digital Pāḷi Dictionary's
lookup table (its licence, CC BY-NC-SA 4.0, covers that file and data/fm/: docs/forms/README.md). Writes data/fm/meta.json
{"keys": [...]} and data/fm/<key>.json {form: [address or [headword, address], ...]}, sharded as the full-text index."""
import gzip, json
from pathlib import Path
from abhidhana_fulltext import shards

SRC = Path(__file__).resolve().parent.parent / 'docs/forms/dpd-forms.json.gz'


def build(OUT, first, dump):
    """first: {headword: address}, the first homonym's"""
    if not SRC.exists(): return
    F = json.loads(gzip.open(SRC, 'rt', encoding='utf-8').read()); out = {}
    for form, L in F.items():
        x = [w if first[w] == w else [w, first[w]] for w in L if w in first]
        if x: out[form] = x
    S = shards(out); (OUT / 'data/fm').mkdir(parents=True, exist_ok=True)
    for k, g in S.items(): dump(OUT / f'data/fm/{k}.json', g)
    dump(OUT / 'data/fm/meta.json', {'keys': sorted(S), 'n': len(out)})
    print(f'inflected forms: {len(out):,} in {len(S)} files')
