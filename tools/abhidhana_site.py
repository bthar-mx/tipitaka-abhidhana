#!/usr/bin/env python3
"""Build the public website (site/dist/) from the committed data. Standard library only.

    python3 tools/abhidhana_site.py            # what Cloudflare Pages runs on every push
    ABHIDHANA_SITE_OUT=/tmp/dist python3 tools/abhidhana_site.py   # build elsewhere, to test

Inputs, all in git: site/src/ (the pages, scripts, styles, _headers, _redirects),
docs/labels.md §0 (the label table, via tools/abhidhana_labels.py), site/volumes.json (one row per book: numbering, Burmese and romanised range, PDF pages, index
headwords, the page to open on), and ocr/<book>/articles.jsonl + pali.jsonl.

A book is published when its articles.jsonl and pali.jsonl exist; the others are listed as
"coming". Nothing from the typed witnesses (PCED, Pn Daza's dict.db) is read or published:
only our OCR and what the project adds (structure, labels, romanisation, attestation, status).

Output, site/dist/ (gitignored):
    everything in site/src/, with <!--VOLUMES--> in volumes/index.html filled in; index.html is Browse
    (assets/browse.js, data from tools/abhidhana_browse.py)
    introduction/index.html   <!--INTRO--> filled from docs/introduction/ (tools/abhidhana_intro.py)
    about/index.html      <!--HISTORY-EN--> / <!--HISTORY-ES--> filled from docs/history.md, but only
                          when its first lines hold `<!-- site: publish -->` (the romanised names
                          need review first); `<!-- site: draft -->` leaves them empty, unless the
                          build runs with ABHIDHANA_SITE_DRAFTS=1 (a local preview, marked draft)
    data/volumes.json     the books, their status and their figures
    data/v<book>.json     one per published book: compact records, in index order
    data/search.json      [book, id, p, h, r] per headword, for search across all books; a supplement row adds
                          a sixth element, kb
    data/labels.json      the label table (no OCR readings), with the number of articles per label
    abbreviations/index.html  <!--LABELS--> (the label table) and <!--ABBR--> (the citation abbreviations)
    data/v<book>.json records carry t = {es|en: {x: text, s: status}} from docs/translation/meanings/<book>.jsonl

Record keys (as in the Reader, docs of tools/abhidhana_reader_data.py, plus i, s, m):
    i id  p PDF page  q printed page  h headword  r IAST  o OSBCT  x v/f/u  l label  lo OCR label
    a analysis  ai analysis IAST  b body  sp Pāḷi spans  c citations  ci citations IAST
    s status (ocr / drafted / reviewed / corrected)  m 1 if the index files it on another page
    as "pced" when the analysis comes from the typed PCED witness (tools/abhidhana_witness_analysis.py)
    hi the index's spelling of a headword corrected by hand
    cf the fields corrected by hand against the print (docs/corrections.tsv), e.g. ["analysis"]
    kb the volume a row of the supplements bound in vol. 4/3 belongs to (docs/supplements.tsv, brief §79):
       15, 4b or 16; the row stays in book 4c (its page, image, printed page and edits are 4c's)
    ax 1 when no analysis was read but one is likely printed (the site's "analysis not read"): in the
       books PCED covers, where PCED has one for the row; elsewhere, where the raw head line shows [ or +
"""
import html, json, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'site/src'
OUT = Path(os.environ.get('ABHIDHANA_SITE_OUT', ROOT / 'site/dist'))
sys.path.insert(0, str(ROOT / 'tools'))
from abhidhana_labels import LABELS   # docs/labels.md §0: the one label table
from abhidhana_browse import supplements   # docs/supplements.tsv: the supplements bound in vol. 4/3
X = {'verbatim': 'v', 'verbatim-inline': 'v', 'folded': 'v', 'fuzzy': 'f', 'split': 'f', 'unlocated': 'u'}
MAX_FILE = 25 * 1024 * 1024      # Cloudflare Pages: 25 MiB per file
MAX_FILES = 20000                # and 20,000 files per site on the free plan


def records(book):
    P = {}; TR = meanings(book); SUP = supplements() if book == '4c' else {}
    with (ROOT / f'ocr/{book}/pali.jsonl').open(encoding='utf-8') as f:
        for line in f:
            r = json.loads(line); P[r['id']] = r
    V = []
    rows = [json.loads(line) for line in (ROOT / f'ocr/{book}/articles.jsonl').open(encoding='utf-8')]
    pced = any(r.get('analysis_source') == 'pced' for r in rows)   # a book PCED covers (01-19, 4/1, 4/2, 14/1)
    for r in rows:
        p = P.get(r['id'], {})
        d = {'i': r['id'], 'p': r['pdf_page'], 'q': r['index_page'], 'h': r['headword'],
             'r': r.get('iast') or p.get('headword_iast') or ''}
        if r.get('osbct'): d['o'] = r['osbct']
        d['x'] = X[r['located']]
        if r['located'] == 'split' and r.get('split_checked') in ('right', 'pced:right'): d['x'] = 'v'   # placed by a check, not approximately
        if r.get('label'): d['l'] = r['label']
        if r.get('label_ocr') and r['label_ocr'] != r.get('label'): d['lo'] = r['label_ocr']
        if r.get('analysis'): d['a'] = r['analysis']
        b = p.get('body_joined') or re.sub(r'-\s*\n\s*', '', r.get('body') or '').replace('\n', ' ')
        if b: d['b'] = b
        if r.get('citations'): d['c'] = r['citations']
        if p.get('analysis_iast'): d['ai'] = p['analysis_iast']
        if p.get('analysis_derivation'): d['ad'] = p['analysis_derivation']   # the analysis runs on into a derivation: roman mode shows the Burmese line too
        if p.get('citations_iast'): d['ci'] = p['citations_iast']
        if p.get('pali'): d['sp'] = [[s['start'], s['end'], s['iast'], s.get('tokens', 1)] for s in p['pali']]
        d['s'] = r.get('status') or 'ocr'
        if r.get('index_misfiled'): d['m'] = 1
        if r.get('headword_index'): d['hi'] = r['headword_index']   # the index's misspelling, kept (docs/corrections.tsv)
        if r.get('analysis_source') == 'pced': d['as'] = 'pced'   # analysis from the typed PCED witness
        if r.get('corrected'): d['cf'] = sorted(r['corrected'])   # fields corrected by hand (docs/corrections.tsv)
        if r['id'] in TR: d['t'] = TR[r['id']]
        if r['id'] in SUP: d['kb'] = SUP[r['id']][0]   # a supplement bound in 4/3: the volume it belongs to
        lla(d)
        # "analysis not read" only where an analysis is likely printed (the editor, 28 Sep 2026)
        if d['x'] != 'u' and 'a' not in d and 'ai' not in d and (
                r.get('analysis_source') == 'pced' if pced else re.search(r'[\[+]', (r.get('raw') or '').split('\n', 1)[0])):
            d['ax'] = 1
        V.append(d)
    return V


def lla(d):
    """ဠ as ḷ (IAST) in everything shown and searched, in place (brief §104). The data keep the converter's l + U+0324;
    so do the addresses (/w/kīl̤ati), which abhidhana_browse.py makes from the same letters turned back."""
    f = lambda t: t.replace('l\u0324', 'ḷ') if t else t
    for k in ('r', 'ai', 'ad'):
        if isinstance(d.get(k), str): d[k] = f(d[k])
    if d.get('ci'): d['ci'] = [f(x) for x in d['ci']]
    for z in d.get('sp') or []: z[2] = f(z[2])
    for v in (d.get('t') or {}).values(): v['x'] = f(v['x'])


def meanings(book):
    """the Meaning box: docs/translation/meanings/<book>.jsonl, one row per article --
    {id, es, en, status_es, status_en, source} -> {article id: {'es': {x, s}, 'en': {x, s}}}.
    Only the Burmese explanation is translated; every row carries its status
    (drafted / reviewed / corrected), which the site shows beside the text."""
    f = ROOT / f'docs/translation/meanings/{book}.jsonl'
    out = {}
    if not f.exists(): return out
    for line in f.open(encoding='utf-8'):
        if not line.strip(): continue
        r = json.loads(line); t = {}
        for lang in ('es', 'en'):
            if r.get(lang): t[lang] = {'x': r[lang], 's': r.get(f'status_{lang}') or 'drafted'}
        # a correction of some senses only (docs/translation/corrections-es.tsv `senses`): shown as
        # "corregido en parte", with the corrected senses named, the rest still a draft (brief §51)
        cs = (r.get('corrected_es') or {}).get('senses')
        if cs and 'es' in t and t['es']['s'] == 'corrected': t['es']['s'] = 'partial'; t['es']['cs'] = cs
        rs = (r.get('reviewed_es') or {}).get('senses')   # reviewed by sense in editor mode (brief §52)
        if rs and 'es' in t and t['es']['s'] == 'reviewed': t['es']['s'] = 'rpartial'; t['es']['cs'] = rs
        if t: out[r['id']] = t
    return out


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


def md_inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)
    # Burmese script in the site's Burmese face
    return re.sub(r'[\u1000-\u109f](?:[\u1000-\u109f\s\-]*[\u1000-\u109f])?',
                  lambda m: f'<span class="my" lang="my">{m.group(0)}</span>', t)


def history_html(lang):
    """The History section of the About page, from docs/history.md (## English / ## Español,
    each running to the next ---), or '' while the file is a draft. A small Markdown subset:
    ### headings, paragraphs, '- ' lists, **bold**, *italics*, links."""
    f = ROOT / 'docs/history.md'
    if not f.exists(): return ''
    text = f.read_text(encoding='utf-8')
    publish = re.search(r'<!--\s*site:\s*publish\s*-->', text[:600]) is not None
    draft = not publish and os.environ.get('ABHIDHANA_SITE_DRAFTS') == '1'
    if not (publish or draft): return ''
    head = {'en': '## English', 'es': '## Español'}[lang]
    body = text.split(head, 1)[1].split('\n---', 1)[0]
    out = ['<h2 id="history">' + ('History' if lang == 'en' else 'Historia') + '</h2>']
    if draft:
        out.append('<p class="note"><strong>' + ('Draft, not published: the romanised names await review.'
                   if lang == 'en' else 'Borrador, no publicado: los nombres romanizados esperan revisión.') + '</strong></p>')
    out.append('<p class="note">' + ("Written from the dictionary's own front matter; page numbers are those of the PDFs."
               if lang == 'en' else 'Redactado a partir de las páginas preliminares del propio diccionario; los números de página son los de los PDF.') + '</p>')
    blocks, cur = [], []
    for line in body.strip('\n').split('\n'):
        if not line.strip():
            if cur: blocks.append(cur); cur = []
        elif line.startswith('### ') or (line.startswith('- ') and cur and not cur[-1].startswith('- ') and not cur[0].startswith('- ')):
            if cur: blocks.append(cur)
            cur = [line]
        else:
            cur.append(line)
    if cur: blocks.append(cur)
    for b in blocks:
        if b[0].startswith('### '):
            out.append('<h3>' + md_inline(b[0][4:].strip()) + '</h3>')
            b = b[1:]
            if not b: continue
        if b[0].startswith('- '):
            items = []
            for ln in b:
                if ln.startswith('- '): items.append(ln[2:].strip())
                else: items[-1] += ' ' + ln.strip()
            out.append('<ul>' + ''.join('<li>' + md_inline(i) + '</li>' for i in items) + '</ul>')
        else:
            out.append('<p>' + md_inline(' '.join(ln.strip() for ln in b)) + '</p>')
    return '\n  '.join(out)


def version_assets():
    """Give every /assets/ link in the built pages a ?v=<content hash>. Cloudflare serves /assets/*
    with a 4-hour browser cache whatever site/src/_headers says (seen 26 Sep 2026: max-age=14400,
    while /data/* kept no-cache), so a returning visitor could run an old script against new data.
    A changed file now has a new URL; an unchanged one keeps its URL and stays cached."""
    import hashlib
    ver = {}
    for f in (OUT / 'assets').iterdir():
        if f.is_file(): ver[f.name] = hashlib.sha256(f.read_bytes()).hexdigest()[:10]
    link = re.compile(r'(/assets/)([\w.-]+)(?=["\'])')
    n = 0
    for page in OUT.rglob('*.html'):
        t = page.read_text(encoding='utf-8')
        u = link.sub(lambda m: m.group(0) + (f'?v={ver[m.group(2)]}' if m.group(2) in ver else ''), t)
        if u != t: page.write_text(u, encoding='utf-8'); n += 1
    print(f'assets versioned in {n} pages: ' + ', '.join(f'{k}?v={v}' for k, v in sorted(ver.items())))


def stamp_version():
    """The project's version (the file VERSION, brief §42, CHANGELOG.md) on every built page: a
    <meta name="version"> and its date in the head, which common.js shows, linked to the changelog, in the IEBH footer
    of every page (Browse: at the end of each article), and data/version.json for scripts."""
    vf = ROOT / 'VERSION'
    if not vf.exists(): return
    v = vf.read_text(encoding='utf-8').strip()
    # its date: the heading of its section in CHANGELOG.md, "## v0.33.0 — 2027-01-02"
    m = re.search(rf'^## v{re.escape(v)} — (\d{{4}}-\d\d-\d\d)', (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8'), re.M)
    if not m: raise SystemExit(f'CHANGELOG.md has no dated section for v{v}')
    day = m.group(1); n = 0
    for page in OUT.rglob('*.html'):
        t = page.read_text(encoding='utf-8')
        u = t.replace('<head>', f'<head>\n<meta name="version" content="{html.escape(v)}">\n<meta name="version-date" content="{day}">', 1)
        if u != t: page.write_text(u, encoding='utf-8'); n += 1
    (OUT / 'data').mkdir(exist_ok=True)
    (OUT / 'data/version.json').write_text(json.dumps({'version': v, 'date': day}), encoding='utf-8')
    print(f'version v{v} ({day}) stamped in {n} pages')


def write_sitemaps(book_records):
    """sitemap.xml (an index) over sitemap-pages.xml (the fixed pages) and sitemap-w-<n>.xml (every
    headword's address, /w/<sl>, as browse.js links it; at most 45,000 per file, under Google's
    50,000). The addresses (sl) are set by abhidhana_browse.build, which must run first.
    Listed in robots.txt. Added 19 Oct 2026 (Search Console: the site had no sitemap)."""
    from urllib.parse import quote
    from xml.sax.saxutils import escape
    base = 'https://abhidhana.buddha-dhamma.net'
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    ent = {"'": '&apos;', '"': '&quot;'}
    def urlset(paths):
        return (head + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + ''.join('<url><loc>' + escape(base + p, ent) + '</loc></url>\n' for p in paths) + '</urlset>\n')
    files = ['sitemap-pages.xml']
    (OUT / 'sitemap-pages.xml').write_text(
        urlset(['/', '/volumes/', '/introduction/', '/abbreviations/', '/about/']), encoding='utf-8')
    seen, words = set(), []
    for recs in book_records.values():
        for d in recs:
            sl = d.get('sl')
            if sl and sl not in seen:
                seen.add(sl); words.append('/w/' + quote(sl, safe="-_.!~*'()"))   # = encodeURIComponent
    N = 45000
    for k in range(0, len(words), N):
        name = f'sitemap-w-{k // N + 1}.xml'; files.append(name)
        (OUT / name).write_text(urlset(words[k:k + N]), encoding='utf-8')
    (OUT / 'sitemap.xml').write_text(
        head + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<sitemap><loc>{base}/{f}</loc></sitemap>\n' for f in files) + '</sitemapindex>\n',
        encoding='utf-8')
    print(f'sitemaps: {len(files)} files, {len(words):,} headword addresses')


def main():
    vols = json.loads((ROOT / 'site/volumes.json').read_text(encoding='utf-8'))
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    about = OUT / 'about/index.html'
    a = about.read_text(encoding='utf-8')
    for lang in ('en', 'es'):
        a = a.replace(f'<!--HISTORY-{lang.upper()}-->', history_html(lang))
    about.write_text(a, encoding='utf-8')
    from abhidhana_intro import fill as intro_fill   # docs/introduction/ -> /introduction/
    ip = OUT / 'introduction/index.html'
    ip.write_text(intro_fill(ip.read_text(encoding='utf-8')), encoding='utf-8')
    (OUT / 'data').mkdir()
    search = []; lab_n = {}; book_records = {}
    for v in vols:
        b = v['id']
        if not ((ROOT / f'ocr/{b}/articles.jsonl').exists() and (ROOT / f'ocr/{b}/pali.jsonl').exists()):
            v['status'] = 'coming'; continue
        V = records(b); book_records[b] = V
        dump(OUT / f'data/v{b}.json', V)
        n = len(V)
        v.update(status='done', records=n, pages=len({d['p'] for d in V}),
                 located=round(100 * sum(d['x'] != 'u' for d in V) / n, 1),
                 usable=round(100 * sum(bool(d.get('l') and d.get('b')) for d in V) / n, 1))
        search += [[b, d['i'], d['p'], d['h'], d['r']] + ([d['kb']] if d.get('kb') else []) for d in V]
        for d in V:
            if d.get('l'): lab_n[d['l']] = lab_n.get(d['l'], 0) + 1
        print(f'{b:>3}: {n:,} records, {(OUT / f"data/v{b}.json").stat().st_size / 1e6:.1f} MB')
    # the supplements bound in 4/3 (brief §79): on the volumes they belong to, their count (index rows) and
    # where they are; the index figures (`headwords`) stay as they are
    sup = {}
    for i, (kb, _) in supplements().items(): sup.setdefault(kb, []).append(i)
    first_p = {d['i']: d['p'] for d in book_records.get('4c', [])}
    VN = {v['id']: v['n'] for v in vols}
    for v in vols:
        if v['id'] in sup:
            v['supp'] = {'n': len(sup[v['id']]), 'in': '4c', 'p': min(first_p.get(i, 10 ** 6) for i in sup[v['id']])}
        if v['id'] == '4c' and sup:
            v['supp_out'] = {'n': sum(len(x) for x in sup.values()), 'to': [k for k in (w['id'] for w in vols) if k in sup]}
    dump(OUT / 'data/volumes.json', vols)
    from abhidhana_browse import build as browse_build   # the Browse page's data (nav, chunks, shards)
    browse_build(OUT, vols, book_records, dump)
    write_sitemaps(book_records)   # after browse_build: it sets each record's address (sl)
    dump(OUT / 'data/search.json', search)
    labels = [{k: d.get(k, '') for k in ('label', 'roman', 'printed', 'pali', 'en', 'es', 'abbr_en', 'abbr_es',
                                         'status', 'es_status', 'source')}
              | {'n': lab_n.get(d['label'], 0)} for d in LABELS]
    dump(OUT / 'data/labels.json', labels)
    E = html.escape
    lrows = []
    for k, d in enumerate(labels):
        prov = lambda lang: '' if (d['status'] != 'provisional' and (lang == 'en' or d['es_status'] == 'confirmed')) else \
            '<span class="prov" data-i18n="provisional">provisional</span>'
        st = {'confirmed': ('confirmed', 'confirmada'), 'printed': ('printed in the dictionary', 'impresa en el diccionario'),
              'provisional': ('provisional', 'provisional')}[d['status']]
        lro = f'<div class="lro" lang="pi">{E(d["roman"])}</div>' if d.get('roman') else ''
        lrows.append(
            f'<tr id="l{k}"><td class="my" lang="my">({E(d["label"])}){lro}</td><td class="my" lang="my">{E(d["printed"])}</td>'
            f'<td lang="pi"><i>{E(d["pali"])}</i></td>'
            f'<td><span class="tr" lang="en">{E(d["en"])} {prov("en")}</span><span class="tr" lang="es">{E(d["es"])} {prov("es")}</span></td>'
            f'<td><span class="tr" lang="en">{E(d["abbr_en"])}</span><span class="tr" lang="es">{E(d["abbr_es"])}</span></td>'
            f'<td class="st"><span class="tr" lang="en">{st[0]}</span><span class="tr" lang="es">{st[1]}</span>'
            f'<div class="src">{E(d["source"])}</div></td>'
            f'<td class="num">{d["n"]:,}</td></tr>')
    from abhidhana_intro import abbreviations_html   # docs/introduction/citation-abbreviations.tsv
    lp = OUT / 'abbreviations/index.html'
    lp.write_text(lp.read_text(encoding='utf-8').replace('<!--LABELS-->', '\n'.join(lrows))
                  .replace('<!--ABBR-->', abbreviations_html()[0]), encoding='utf-8')
    if (OUT / 'labels').exists(): shutil.rmtree(OUT / 'labels')   # now part of /abbreviations/ (see _redirects)

    # the volume list, in the page itself (readable without JavaScript and by search engines)
    rows = []
    for v in vols:
        es = lambda n: f'{n:,}'.replace(',', '.') if n > 9999 else str(n)   # Spanish as the browser writes it: 8150, 11.726
        done = v['status'] == 'done'
        inner = (f'<span class="vn">{html.escape(v["n"])}</span><span class="rg">'
                 f'<span class="my" lang="my">{html.escape(v["range_my"])}</span>'
                 f'<span class="ro" lang="pi">{html.escape(v["range_ro"])}</span></span>')
        if v.get('supp'):   # "+ 53 in the supplement bound in 4/3"
            s = v['supp']; bn = html.escape(VN[s['in']])
            inner = inner[:-len('</span>')] + (
                f'<span class="ro sp"><span class="tr" lang="en">+ {s["n"]:,} in the supplement bound in {bn}</span>'
                f'<span class="tr" lang="es">+ {es(s["n"])} en el suplemento encuadernado en el {bn}</span></span></span>')
        if v.get('supp_out'):   # 4/3: its own rows and the supplements'
            s = v['supp_out']; own = v['headwords'] - s['n']; to = ', '.join(html.escape(VN[k]) for k in s['to'])
            inner = inner[:-len('</span>')] + (
                f'<span class="ro sp"><span class="tr" lang="en">{own:,} + {s["n"]:,} in the supplements to vols. {to}</span>'
                f'<span class="tr" lang="es">{es(own)} + {es(s["n"])} en los suplementos a los vols. {to}</span></span></span>')
        link = (f'<a class="vl" href="/v/{v["id"]}/{v["start"]}">{inner}</a>' if done
                else f'<span class="vl">{inner}</span>')
        # the state only where a volume is still to come: on every volume it said the same (brief §106)
        stat = (f'<span class="num"><span class="tr" lang="en">{v["headwords"]:,} headwords</span>'
                f'<span class="tr" lang="es">{es(v["headwords"])} entradas</span></span>'
                + ('' if done else '<span class="state coming" data-i18n="st_coming">coming</span>'))
        rows.append(f'<li class="vol{"" if done else " soon"}" data-id="{v["id"]}">{link}{stat}</li>')
    ix = OUT / 'volumes/index.html'
    ix.write_text(ix.read_text(encoding='utf-8').replace('<!--VOLUMES-->', '\n'.join(rows)), encoding='utf-8')

    stamp_version()
    version_assets()

    files = [f for f in OUT.rglob('*') if f.is_file()]
    big = [f for f in files if f.stat().st_size > MAX_FILE]
    print(f'site/dist: {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.0f} MB; '
          f'search {len(search):,} headwords; '
          f'{sum(v["status"] == "done" for v in vols)} books published, '
          f'{sum(v["status"] == "coming" for v in vols)} coming')
    if big or len(files) > MAX_FILES:
        sys.exit(f'over the Pages limits: {len(files)} files; too large: {[str(f) for f in big]}')


if __name__ == '__main__':
    main()
