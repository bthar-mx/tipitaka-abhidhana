# Abhidhāna — handover, 28 September 2026 (editor mode built, not yet switched on, v0.17.0; roman input in its form, v0.18.0; 14/2's 497 rows redrafted, v0.18.3; the OCR pilot, v0.18.5; vol. 23 drafted from our OCR, v0.19.0; vol. 22 drafted from our OCR, v0.20.0; vol. 24, v0.21.0; vol. 21, v0.22.0; vol. 20, v0.23.0; vol. 25, v0.24.0; 14/3 and 4/3 prepared, §62; `prep`'s no-join fix, v0.24.1; vol. 14/3 drafted from our OCR, v0.25.0, and 4/3's shards drafted, not merged, §63; vol. 4/3 merged, v0.26.0: every book drafted, §64; the next phase planned and decided, the brief shrunk, v0.26.1; `merge` keeps the corrections, 4/3's "see X" targets restored, v0.26.2, §65; site display fixes, v0.26.3, §66, checked live; run-on headwords measured (plan step 1.1), §67; Phase 1 reduced (the editor), and the folds and "analysis not read" refined, v0.26.4, §68; run-on articles split out in the nine books without PCED, every split checked on the image, v0.27.0, §69; the split rows and their hosts redrafted (plan step 1.6), v0.28.0, §70; the decision sheet, plan step 2.1, 29 Sep, docs only; plan step 2.4 page checks done, §73–76, docs only; citation abbreviations from vol. 15's key, v0.28.2, §77; item 9 planned, §78, docs only; `git gc` done, item 4; item 9 built, v0.28.3, §79; its editor tests passed on the Mac, and the supplement misspellings in the index errata, §80, docs only; Copy / Cite / Share on the article and the citation normaliser for the tooltips, v0.28.4, §81–82; its UI test failed at 375 px on the Mac, and the buttons moved out of the head line on phones, v0.28.5, §83; a Meaning's numbered senses shown as a list, v0.28.6, §84; plan step 1.8's homonyms measured and planned, §85, docs only; 1.8 stage 1 of 3: rule R and the PCED pass built and tested, samples 28 / 30 and 19 / 20 right on the image, §86, no version bump; stage 2, the image table, §88; the farther-body splits, §89; the citation tooltips' second pass, §90; stage 3, the redraft, the re-reads and the checks, v0.29.0 prepared, §91, since pushed; the ။ citation parser fix, v0.29.1, §92; the Meaning's status line and the `cite_how` fold, v0.29.2, §93; the drafted note shortened, v0.29.3, §94; the 39 wrong farther-body items of §89 made from the readers' notes, and the *သုတ္တန်* re-run, v0.29.4, §95)

*All 29 books are digitised end to end, spot-checked and in the Reader: 221,154 index rows, 94.1%
located, 88.1% with label + body (brief §30). Read
`abhidhana-project-brief.md` first (since 28 Sep it holds §1 and §50 onward; **§2–49 are in `docs/abhidhana-brief-archive.md`**,
numbers unchanged, so every "brief §N" below N = 50 is read there): §12 covers vol. 1, §13 vols. 2–3, §14–17 the witness and vols.
4/1–5, §18 the spelling folds and the homonym and misfiled-headword fixes, §19 the witness join, §20
vol. 6, §21 vol. 7, §22 vol. 8 and the gutter failures, §23 vol. 9, §24 the re-cut tool, §25 vol.
14/2's text layer, §26 the batch (vols. 10–22), §27 vols. 23, 24, 14/2, the index's page errors,
book 21 and the Reader in binary, §28 the website, the page images and the label table, §29 vol.
21, vol. 25's resolution and the labels as the dictionary prints them, §30 vol. 25 and the total, §31–37 the page images, the Introduction and the stem lexicon, §38 the site redesign, §39 the vol. 1 drafts, §40 the site fixes, the PCED analyses, hand corrections and sano / insano, §41 versioned assets and vol. 2's drafts, §42 the live check after `5db316f`, vol. 3's drafts and version numbers, §43 vols. 4/1–4/2, the IEBH footer, citation tooltips, cross-reference links and the labels the editor reviewed, §44 the live check after v0.8.0, vol. 4/3 deferred, vol. 5's drafts, the analysis split from its derivation and printed page numbers, §45 the live check after v0.9.0 and vol. 6's drafts, §46 stems L105–L106 and vols. 7–9, §47 vols. 10–14/1, §48 the live check after v0.12.0 and vols. 15–19, §49 vol. 14/2 from its text layer, §50 the body's first words restored, §51 the editor's decisions of 27 Sep and the revision queue, §52 editor mode, §53 roman input in the editor's form, §54 the redraft of 14/2's 497 rows with restored first words, §55 the OCR pilot (vols. 23 and 22 prepared, `prep`'s gloss fix for OCR books, vol. 23 shard 00 drafted), §56 vol. 23 drafted and merged, §57 vol. 22 drafted and merged (in Cowork), §58 vol. 24 likewise, §59 vol. 21 likewise, §60 vol. 20 likewise, §61 vol. 25 likewise, §62 14/3 and 4/3 prepared and the clean-row signal measured, §63 vol. 14/3 drafted and merged, §64 vol. 4/3 merged, §65 `merge` re-applies the corrections and 4/3's "see X" targets restored, §66 the site's display fixes (phone header, folded passages and citations), §67 run-on headwords measured (plan step 1.1) and the VM's disk (step 0.4), §68 the folds and *analysis not read* refined, and Phase 1 reduced, §69 the run-on split (steps 1.3 and 1.4), §70 the redraft of the split rows and their hosts (step 1.6). Every figure is there.
`docs/labels.md` §0 holds the label table (the one source for the pipeline and the site),
`docs/abbreviations.md` the dictionary's own abbreviations and its prose on the labels,
`docs/index-errata.md` the index's errors, `docs/witness.md` and `docs/witness-join.md` the typed
witness.*

## Every session

- Connect `~/Documents/abhidhana` (the git working copy of the public repo
  `bthar-mx/tipitaka-abhidhana`) and `~/Tipitaka/nissaya` (for `tessdata/`).
- **Don't run `git` from the Cowork VM**: it leaves an `index.lock` it cannot delete. The editor runs
  git and `gh` in Terminal; the session has no GitHub credentials.
- **Run OCR natively on the Mac** (about 45 pages a minute with `--workers 10`). Check the dpi per
  book with `pdfimages -list`, and **measure a sample before trusting "native"**: vol. 25 read far
  worse at its native 300 than at 200 (brief §29). After the OCR: `abhidhana_articles.py NN`, then
  `abhidhana_romanise.py NN`, always in that order; then `abhidhana_ocr_stats.py NN` for the OCR
  report, and the witness joins for books 01–19. (`abhidhana_reader_data.py` no longer: the Reader is retired.)
- **In the Cowork VM, a background job dies when the call returns**, and `pkill -f` with a pattern
  that appears in the command line kills the calling shell (the cloud container too). Run the
  article step for up to five books in parallel inside one call (about 45–65 s for five). In a
  fresh VM, `pip install --user aksharamukha python-myanmar pymupdf` first.
- **The Reader is retired** (the editor, 28 Sep): the website replaces it. The artifact
  (https://claude.ai/artifact/RjuFxtkh4FASRkhBeYhVS3) stays where it is, with its last data, and is no longer republished;
  `tools/abhidhana_reader_data.py` and `reader/` stay in the repo, unused.
- **The editor tests run on the Mac**, not in the VM (no Playwright / Chromium there). Playwright 1.56 is installed outside
  the repo in `~/abhidhana-pw`; from the repo root, in Terminal:
  `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`
  Last run 29 Sep against v0.28.4: API pass 28 fail 0, UI pass 57 fail 1 (375 px /w/luñcana: the buttons wrapped the head line;
  brief §83). v0.28.5 fixes it and widens step 7's 375-px check to three articles (UI 61); v0.28.6 adds step 8, the senses list (27):
  expect UI pass 88 fail 0; not yet run on the Mac. v0.29.0 (brief §91) changes no article the tests visit and no test file: expect the same. v0.29.2 (brief §93) adds step 9 (5 checks): **expect API 28 / 0, UI pass 93 fail 0**.
- **Docs in the folder and in the Project must match.** On 25 Sep night the folder's brief and
  NEXT-SESSION twice went back to an older version. The cause was this session: `device_commit_files`
  sent a stale copy when the same staged path under `/mnt/user-data/outputs/` was reused. Give each
  commit a fresh staged file name, and check the folder copy (md5, or its headings) afterwards.

## State

All 29 books: OCR (14/2 from its text layer), articles, romanisation, reports, spot check, Reader.
Page records for `sources-v1`: upload `release/ocr-NN-pages.tar.gz` for 10–25 with 14c. The volume
issues on GitHub are all closed (the editor, 28 Sep).

`tmp/_to_delete/` was deleted (the editor, 28 Sep). `tmp/split11/` holds step 1.1's scripts and
candidate files (brief §67). `tmp/ocr-25-pilot-pages/` and `tmp/ocr-25-300dpi/` are the discarded
vol. 25 runs.

## Now: the editor moves the heavy work to Claude Code in the cloud (27 Sep)

The editor has a **$250 credit for Claude Code cloud sessions** (expires 5 Nov 2026) and will use it, from the
**Claude desktop app with Cloud selected** (or claude.ai/code), for the token-heavy work; Cowork chats in this
Project are for advice and for what needs the Mac. What the new chat should know:

- **Push first.** v0.13.0 (brief §48) is ready but not yet pushed; `CLAUDE.md` at the repo root is new (the
  project's rules for Claude Code: read the brief and this file first, no personal names, VERSION + CHANGELOG
  on every push, leave `.gitignore`, flag uncertainty) and goes into the same commit. A cloud session sees only
  what is pushed to `bthar-mx/tipitaka-abhidhana`.
- **How the loop works.** The cloud session clones the repo, works on a branch, the editor reviews its diff,
  chooses **Create PR**, merges on github.com, then pulls into `~/Documents/abhidhana` (VS Code's Source
  Control panel or Terminal) and tags the version. Git never runs in the Cowork VM. The cloud has no
  `pdfs/`, `db/`, `witness/`, `tmp/` or OCR models: OCR, the witness joins and the Reader stay on the Mac.
  Anything that runs locally (the VS Code Claude Code extension, a Local session, `claude` in a terminal)
  uses the plan's normal limits, not the credit.
- **First cloud job: vol. 14/2's Meaning boxes (option A), recommended, the editor to confirm.** 14/2 is the
  PDF's typeset text layer, not OCR (brief §25, §27: label + body 97.6%); 6,319 of its 6,942 articles have a
  body. Its body carries the Pāḷi quotations and citations that PCED lacks, so only the Burmese explanation
  is drafted. Steps: change `abhidhana_meanings.py prep` so a book with no `witness/join-NN.jsonl` takes
  `pali.jsonl` `body_joined` (source `text layer` for 14b, `ocr` otherwise); draft ONE shard with
  `docs/translation/drafting-prompt.md` (add: leave out quoted Pāḷi passages and citations); check the cost
  on the Usage page and the quality; then the rest (~16 shards). Option B was to wait and review first.
  The scanned books without PCED (4/3, 14/3, 20–25) stay on hold until 14/2 has been seen (brief §44: the
  OCR body recovers PCED's line almost whole in only 40–51% of rows on 4/1–4/2).
- **Suggested first message to the cloud session:** "Read CLAUDE.md, then the brief's §44 and §48 and
  NEXT-SESSION item 1b. First, change `tools/abhidhana_meanings.py prep` so that a book with no
  `witness/join-NN.jsonl` takes its Burmese from our text (`pali.jsonl` `body_joined`), marked `source:
  text layer` for 14b; show me the change and the counts for 14b before drafting. Then draft ONE shard of
  14b with `docs/translation/drafting-prompt.md`, translating only the Burmese explanation (not the quoted
  Pāḷi or the citations), and stop, so I can check the cost and quality."
- **Cost.** The 97 shards of vols. 15–19 used about 19 million tokens (43,319 rows); how that maps onto the
  $250 is not known: check after one shard. Cloud sessions also share the account's usage limits (Claude
  Code docs); a free weekly reset ("Resets", Usage page) is available until 22 Oct — keep it for a limit hit.
- **Cheaper models** (Sonnet, or Fable, which has its own weekly limit) were discussed but not tried: test
  one shard against an Opus shard of vols. 15–19 before switching.
- **When a cloud job is merged and pulled**, a Cowork chat reads the brief and this file from the folder,
  checks the live site, and copies both into the Project (the cloud cannot reach the Project).

## After v0.26.3 (site display fixes, brief §66): merged, tagged and checked live (the editor, 28 Sep)

- ~~**The editor**: review the branch~~: done. Was: review the branch (screenshots before / after at 375 and 1,024 px were sent in the session), merge, pull, tag v0.26.3.
- ~~**Live check after the push**~~: done 28 Sep (the editor). Was: (`/data/version.json` 0.26.3): on a phone, `/w/sīla` shows the headword and the Meaning box without
  scrolling; ☰ opens the tabs and ES / EN; *Ajustes* opens the modes; sīla's passages fold to 5 with *mostrar todo (35)* and
  *mostrarlo todo (24 más)*; at 1,024 px the header is one line in ES and EN. Real Safari and Firefox were not tested (Chromium only).
- ~~**Open questions** (§66)~~: decided by the editor, 28 Sep, and done in v0.26.4 (§68): "vi 1" / "ma 1" stay visible; a passage is
  hidden only when it is one word or over 30% non-letters; *analysis not read* only where an analysis is likely printed.

## After v0.26.4 (the folds and *analysis not read* refined, brief §68): for the editor's review

- **The editor**: review the branch `claude/kind-lovelace-ngk69s` (Playwright figures in §68; the editor tests), merge, pull, tag v0.26.4.
- **Live check after the push** (`/data/version.json` 0.26.4): `/w/sīla` shows *mostrar todo (58)* and *mostrarlo todo (1 más)* (was 35 and
  24); no *análisis no leído* on any article of books 01–19 (4/1, 4/2, 14/1 included); in 14/3 `/w/pavakkhati` still shows it (its head
  line prints `[ပ+ဝစ+အ+`).

## After v0.27.0 (run-on articles split, brief §69): pushed and checked live (the editor, 29 Sep)

- ~~Push, tag and live check of v0.27.0~~: done (the editor, 29 Sep).
- **The seven unsure splits** (brief §69, with links): still for the editor to say right or wrong; a `wrong` in `docs/splits-checked.tsv`
  column 5 removes a split at the next article run (`abhidhana_articles.py NN && abhidhana_romanise.py NN`), and then `merge NN --ids`
  with that id removes its Meaning row (v0.28.0's fix). Five are homonym numbering. They were drafted with the rest in v0.28.0.
- ~~Plan step 1.6~~: done, v0.28.0 (brief §70).

## After v0.28.0 (the split rows and hosts redrafted, brief §70): for the editor

- **The editor**: run the git commands given in the session (commit, tag v0.28.0, push). `merge` / `report` ran in the cloud container
  and their outputs were committed back to the folder; nothing to re-run on the Mac.
- **Live check after the push** (`/data/version.json` 0.28.0): `/w/pamāṇayoga` (14/2, 210257), `/w/sāda` (23, 189598), `/w/sabhikkhuka`
  (22, 180079) and `/w/sammukhībhūtakathā` (23, 186262) show a Meaning box, *borrador*; `/w/sammukhībhūta` (186261) no longer shows
  sammukhībhūtakathā's translation (no Meaning box); `/w/visama` (vol. 20, 157107, a host) no longer flags the run-on ဝိသမ.
- ~~**Small, pending**~~ (done, v0.28.1, brief §71): the 14 "see X" targets with a stray mark in 14/3 and 20–24 (brief §65) want `merge NN --ids` on those rows from
  their old drafts (`tmp/meanings/vNN/out/`); not part of this redraft.
- ~~**Next: Phase 2** (2.1, the decision sheet)~~: 2.1 done 29 Sep (next section).

## After the decision sheet (plan step 2.1, 29 Sep): for the editor

- **Decisions come last (the editor, 29 Sep, repeated):** the editor answers the decision sheet only after all other work is
  done. Do not ask for the answers, or schedule work that waits on them, before then; do next whatever needs no decision (see
  "Work that needs no decision" below). Answers given so far are saved on the decision page (Project `claude/decision-page.md`;
  30 of 131 on 29 Sep, some with notes and references) and stay there until the end.
- **The editor**: commit `docs/translation/decisions.md` and this file (git commands given in the session; docs only, no version bump).
- **Answer the sheet** (`docs/translation/decisions.md`; Project `claude/decision-sheet.md`): an option after each **Decision:**, grouped
  A verb person, B stems and renderings (with how to apply R2–R12), C glossary, D labels / History / Budistas, E grammar notes, F source
  defects, G run-ons and homonyms (the seven unsure splits in G1), H the flag files by kind. Every count was measured (`tmp/dec21/`,
  gitignored: `flags.py`, `gather.py`, `extra.py`, `build.py`, `gather.json`); counts of Burmese words exclude vol. 1 (no work file) and
  the 238 split rows. The recommendations are Claude's, marked with their confidence.
- **Then**: the answers go to `stems.tsv`, `glossary.tsv`, `drafting-prompt.md`, `labels.md` and `splits-checked.tsv` (G1); step 2.3 applies
  them. Noticed while counting: item 3 below is out of date (most label combinations are confirmed in `docs/labels.md` §0; nine remain,
  sheet D1).


## After v0.33.0 and v0.34.0 (two spellings, one article, §105; the search list with meanings, §106): for the editor

1. Merge the pull request of v0.33.0 first, then v0.34.0's; pull; tag both.
2. Close GitHub issue 41 (*muni*) once the live page shows the correction.
3. Padakosa is pinned at v0.31.0: move its pin once, after these two (its own `docs/abhidhana-source.md` has the steps). `docs/twins.tsv` is new and
   lets it send a spelling without an article to the one that has it.
4. Open: 170319 *satthuppabhava* and 166666 *saṅkhārappavatti* for `docs/index-errata.md`; 179609 (22) is the twin of 179608; the diaeresis in some 860
   headwords (§105). After the re-cut of 1–19: articles, romanisation, witness joins, `abhidhana_twins.py`, `abhidhana_osbct.py`.

## After v0.32.0 (the text re-cut, links to the canon, new searches, the report form, brief §104): for the editor

1. Review the preview of the branch `claude/v0.32.0`, merge, pull, tag `v0.31.6` (on its merge commit) and `v0.32.0`.
2. After the deployment, send one report from an article and see that it appears in the editor's page (the D1 table is made on that first report).
3. **The re-cut for the other books of 1–19**, natively on the Mac when no OCR is running, after pulling:
   `for b in 02 03 4a 4b 05 06 07 08 09 10 11 13 14 15 16 17 18 19; do python3 tools/abhidhana_recut.py $b --scan --workers 10; python3 tools/abhidhana_recut.py $b --run --workers 10; python3 tools/abhidhana_recut.py $b --settle; done`
   then articles, romanisation and the witness join for each. Expect a small gain (vol. 1: 20 rows). The seven books done have their new page records on the Mac already.
4. Open, for a later session: 34 doubtful headword matches to compare with the image (ids in §104); issue #41 (*muni*); *suta* 206030–206033; 207867 *suppita*.
5. When the rights are settled: the offline (GoldenDict) edition.
6. To delete when convenient: `tmp/w3160/` and, once the re-cut is accepted, `tmp/recut-v0320/`.

## After v0.31.6 (*sampucchana*, brief §103): for the editor

1. Pull, tag v0.31.6. Live check (`/data/version.json` 0.31.6): `/w/sampucchana` has a Meaning box (*borrador*), two senses; `/w/sampuccha` reads
   *habiendo consultado / deliberado conjuntamente*.

## After v0.31.5 (Back and Forward between words, brief §102): for the editor

1. Review and merge the PR of branch `claude/v0.31.5`, pull, tags v0.31.4 and v0.31.5.
2. Live check (`/data/version.json` 0.31.5): open `/w/visamissaka`, its cross-reference *visamissa*, then Back: *visamissaka* again.

## After v0.31.4 (each word's title and description, brief §101): for the editor

1. Review and merge the PR of branch `claude/v0.31.4`, pull, tag v0.31.4. The editor tests ran in the cloud with no failure; on the Mac, still 100 UI checks.
2. Live check (`/data/version.json` 0.31.4): view the source of `/w/visamissaka`: `<title>visamissaka: Pāḷi–Burmese dictionary</title>`.
3. In Cloudflare, Workers & Pages → the project → Metrics: Function requests a day (Free plan: 100,000, if the account is on it). Every `/w/`
   page opened or crawled now counts as one. Over the limit the page should be served as before, with the home page's title ("fail open" is
   in the project's settings; its value was not checked).

## After v0.31.3 (the tooltip reworded, brief §100): for the editor

1. Commit on a branch, push, PR, merge, pull, tag v0.31.3. Live: hover the jump line after *sesa*: *Artículos en cuya definición aparece la palabra …*.

## After v0.31.2 (a tooltip on the jump line, brief §100): for the editor

1. Commit on a branch, push, PR, merge, pull, tag v0.31.2 (no git in the VM). The editor tests on the Mac: still 100 UI checks.
2. Live check: `/data/version.json` 0.31.2; search *sesa*, hover *También en los artículos: 597 ↓*: the tooltip.
3. Open (unchanged, not started): single missing headwords in vols. 20–25 (§98); 300243 and 300330 in 14/1; the Project copies of the
   brief and this file (§96–100 missing there).

## After v0.31.1 (the jump line to the full-text list, brief §99): for the editor

1. Merge the PR of branch `claude/v0.31.1`, pull, tag v0.31.1. The editor tests on the Mac: expect UI step 10 with 8 checks (100 in all).
2. Live check (`/data/version.json` 0.31.1): search *sesa*: the first line of the box reads *También en los artículos: 597 ↓*; a click
   scrolls to the list.

## After v0.31.0 (full-text search, the drafts, the image check, brief §98): for the editor, on the Mac

1. **The editor tests**: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect API 28 / 0 and UI 93 + 5 = **98
   pass, 0 fail** (step 10 is new: full-text; it passed 5 / 5 in the cloud container against the real build).
2. **Commit, push, merge, tag v0.31.0** (the commands given in the session).
3. **Live check** (`/data/version.json` 0.31.0): search *sesa* → *In the articles: 597*; a hit opens with the word marked; *pabbata* → the
   headwords and *In the articles*; `/w/pabbata` has a Meaning box (*borrador*); `/w/sahakammasambhara` … the new rows (vol. 23 p. 294).
4. **Padakosa** (a Padakosa chat): the message given in the session, pinned to the v0.31.0 commit.
5. **Open**: the books without PCED probably hold more single missing headwords (4 in a sample of 30, §98): a systematic pass (every
   printed head line against the index, on the image where the text cannot decide) is a larger job, to plan; 300243 and 300330 (vol.
   14/1) to place; the agents' review notes in §98 for the final revision.

## After v0.30.0 (gaps in the index filled, brief §97): for the editor

Done on the Mac in the session of 25 Nov (pages, articles 14 / 20 / 22, witness join 14, romanisation, a full site build: 221,752
headwords, no address changed). Left:

1. **Commit, push, merge, tag v0.30.0** (branch `claude/index-gap-14`; the commands given in the session).
2. **Live check** (`/data/version.json` 0.30.0): search *pabbata* → `/w/pabbata` (vol. 14/1 · p. 733) and `/w/pabbata-2`; `/w/pabbajita`;
   `/w/papañcasaññāsaṅkhānirodhasāruppagāminī` a short body; *sambādhaṭṭhāna* (vol. 22 p. 830), *samūhananti* (p. 638), *voharanti* (vol. 20
   p. 692), `/w/visesa-2` (p. 130).
3. **The 598 Meaning rows** (a Cowork chat or the cloud): 14 — `python3 tools/abhidhana_meanings.py prep 14 --ids docs/index-additions.tsv
   --shards 2 --work tmp/meanings/v14add` (PCED source, as for the rest of 14/1); 20 and 22 — the same with `prep 20 --ids …` / `prep 22
   --ids …` (our OCR, as for those books); draft, `merge NN --ids …`.
4. **For the editor**: (a) ~~the home page's "221,154 headwords"~~: 221,752 (the editor, 25 Nov; v0.30.1);
   (b) **full-text search**: decided 25 Nov (the editor: plan it); planned in `docs/fulltext-search-plan.md` (v0.30.1); decided 25 Nov:
   Pāḷi only, dictionary order, citations left out (the editor took the recommendation); next, steps 1–2 in a cloud session; (c) the 41 + 0 unlocated added rows
   and the 250 unmatched head lines of the nine books (`tmp/gap97/nine-candidates.tsv`) for a later image check.

## After v0.29.4 (the 39 farther-body items of §89, the *သုတ္တန်* re-run, brief §95): for the editor, on the Mac, in this order

1. **The D1 edits**: `python3 tmp/fix95/d1check.py` (brief §95 §7; 209 changed article rows and 76 Meaning rows). No hits: go on. A hit: an
   edit made on the text or Meaning the row held before v0.29.4; look at it (`tmp/fix95/d1-hits.tsv`) before the push.
2. **The editor tests**: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect **API pass 28 fail 0, UI pass
   93 fail 0** (no site code and no visited article changed: bhijja, luñcana, karoti, labhissati, bhava, kāyaggahaṇa,
   kaṁsatālakaṭṭhatālasadda checked against the changed ids). Also the first run after v0.29.3's wording (§94).
3. **The witness joins need no re-run**: run in the container on the new articles, all 20 join files are byte for byte the Mac's
   (§95 §4).
4. **Commit, tag v0.29.4 and push** (the commands given in the session).
5. **Live check** (`/data/version.json` 0.29.4): `/w/piṭṭhipatta` (14/3, 197940) has a body (*…ကျောက်ကုန်း ဖြစ်ရောက်-သော အစိတ်အပိုင်း…*, p. 590)
   and a Meaning box; `/w/saṁviji` (20, 163812) is the +ဤ entry and `/w/saṁvijiṁ` (163811) the ငါ entry; `/w/saraṇagamanūpakkilesasamuccheda`
   (23, 186732) is the "see above" entry and `/w/saraṇagamanupakkilesasamuccheda` (186731) the full one; `/w/sotāpatti` (25, 217512) has its
   own text; `/w/pekkhate-2` (14/3, 202376) has the entry, `/w/pekkhate` (202368) none; `/w/akāca` (vol. 1, 313) has a chip *သုတ္တန်။၃၄၉။* with the tooltip
   Suttanipāta, and `/w/taṇhakkhaya` (vol. 9) *သုတ္တန်၊ဋ္ဌ၊၁။* Suttanipāta Aṭṭhakathā (§95 §5).
6. **For the editor** (§95 §1, §6): 198532 ပိယဝတ္ထုလောဘ (its entry held by 198527 ပိယဝတ္ထု; ပိယဝတ္ထုအလာဘ indexed twice, 198528 / 198533);
   205449 / 205446 သုဂတိဂါမိမဂ္ဂ (205446 is the print's သုဂတိဂါမိကမဂ္ဂ: a swap); the homonym run 182506–182509 သမိတ; 23 192271 sippa's sense (2)
   ("a suttanta" is the citation *သုတ္တန်*: a one-row redraft); whether 202368 and the two other ပေက္ခ repeats belong in `docs/index-errata.md` §5
   as they stand. Four rows left unlocated are not printed apart in the lines we have (161221 ဝေဒဗ္ဗ, 161399 ဝေန, 218328 ဟံသဝတီ, 182509).
7. **Can be deleted** (nothing deleted here): `tmp/fix95/cur.tar.zst` (a first copy of `cur-1001a.tar.zst`), and once pushed the staged
   tarballs `tmp/fix95/cur-1001a.tar.zst`, `myab.traineddata`, `NN-cut.pdf`.

## After v0.29.2 (the Meaning's status line, the `cite_how` fold, brief §93): for the editor, on the Mac

1. **The editor tests** before pushing: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect **API pass 28
   fail 0, UI pass 93 fail 0** (88 + step 9's 5; steps 1, 3, 7 and 8 checks reworded to the new Copy and status wording). Record in §93.
2. **Commit, tag v0.29.2 and push** (the commands given in the session). Changed: `site/src/assets/browse.js`, `style.css`,
   `site/src/about/index.html`, `site/test/editor/ui-test.js`, `tools/abhidhana_browse.py`, `tools/abhidhana_articles.py` (`ASAT_WORKS` only),
   `VERSION`, `CHANGELOG.md`, the brief (§93), this file. No data file changed.
3. **Live check** (`/data/version.json` 0.29.2): `/w/bhijja` shows the Meaning text first and below it *borrador · Traducción del birmano
   al español hecha con IA, sin revisar. No es una lectura.* (EN *draft · AI translation from the Burmese, unreviewed. Not a reading.*);
   Copy has the same line after *Significado:*.
4. **Open** (§93 Next): *သုတ္တန်* reaches the 131 rows' citations at the next article run; the 622 extra tooltips are not image-checked.

## After v0.29.1 (the ။ citation parser fix, brief §92): for the editor, on the Mac

1. **Commit, tag v0.29.1 and push** (the commands given in the session). Changed: `tools/abhidhana_articles.py`, `tools/abhidhana_witness_analysis.py`, the 116 `ocr/` files
   (`articles.jsonl`, `articles-report.md`, `pali.jsonl`, `pali-report.md` of the 29 books), `VERSION`, `CHANGELOG.md`, the brief (§92),
   this file. The witness joins need no re-run (the citations are not in them), nor the editor tests (no site code changed).
2. **Live check** (`/data/version.json` 0.29.1): `/w/thometi` (vol. 9, 80806) has a chip *နီတိ၊ဓာ။၃၁၁၊၃၃၂။* (was *၃၁၁၊၃၃၂။*); works in one
   volume now have chips (*ဥဒါန။၁၁၆။* in loka, vol. 18, 141771; *ပေတ။၁၇၃။* in dhaṅka¹, vol. 11, 88208); a chip whose work §90 inferred from the word before now
   mostly carries its head and no *leído como* (2,084 of 2,845).
3. **Then** (§92 Next): the `cite_how` fold in `tools/abhidhana_browse.py` (93 of the 96 lost tooltips back, simulated); the abbreviations
   the new citations show and the table lacks; whether the 3,569 rows whose `prep` Burmese changed need a look
   (`tmp/cite92/prep-changed.tsv`).

## After v0.29.0 (plan step 1.8 and the citation tooltips, brief §85–91): for the editor, on the Mac, in this order

1. **Commit** stage 3 locally (the commands given in the session). No push yet.
2. **The witness joins for 01–19**: `python3 tools/abhidhana_witness_join.py 01 02 03 4a 4b 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19`,
   then `python3 tmp/stage3/check_joins.py`: expect "21 of 21 files as expected" (brief §91 §9: 5,408 rows change against the Mac's old
   joins, `seq` in none, so the articles need no re-run). `witness/` is gitignored: nothing to commit.
3. **The editor tests**: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect API pass 28 fail 0,
   UI pass 88 fail 0 (v0.28.6's step 8 has not yet been run on the Mac; no test file and no visited article changed since). Record in §91.
4. **The D1 edits**: `python3 tmp/stage3/d1check.py` (brief §91 §8). No hits: go on. A hit: an edit made on the text the row held
   before 1.8; look at it before the push.
5. **Push and tag v0.29.0** (the commands given in the session).
6. **Live check** (`/data/version.json` 0.29.0): `/w/sattha-2` (vol. 21, 170160) shows *amonestado* (the "admonished" entry, printed
   သတ္ထ²), and `/w/sattha-3` the merchants; `/w/vodāna` (vol. 20, 162101) now has a Meaning box; `/w/ekatiṁsa` (4/3, 172827) *treinta y uno*;
   `/w/pallaṅka-2` (14/2, 217055, a `same_as` row) no longer shows a Meaning box; a citation chip such as *ဋ္ဌ၊၂။၁၀၃။* after ထေရ၊ names
   Theragāthā Aṭṭhakathā with *leído como …* (§90).

**Next** (brief §90 §Next): ~~the ။ parser fix~~ done in v0.29.1 (§92: `head()` now adds 373 tooltips, from 2,845). Later: ~~the 39 wrong farther-body splits (§89)~~ (done, v0.29.4, §95), the 36 unsure
homonym rows (§88), then Phase 2 as planned (the decision sheet last).

## After v0.28.6 (a Meaning's numbered senses as a list, brief §84): for the editor

- **The editor**: run the git commands given in the session (commit, tag v0.28.6, push). Changed: `VERSION`, `CHANGELOG.md`,
  `site/src/assets/browse.js` (the senses block), `site/src/assets/style.css` (one block), `site/test/editor/ui-test.js` (step 8),
  `docs/abhidhana-project-brief.md` (§84), `docs/NEXT-SESSION.md`. No data file.
- **The editor tests on the Mac**: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect API pass 28
  fail 0, **UI pass 88 fail 0** (step 7's 61 + step 8's 27; the `senses …` lines name the web fonts). Record the result in brief §84
  (and §83's, if v0.28.5's run has not been recorded).
- **Live check after the push** (`/data/version.json` 0.28.6): `/w/karoti` shows *hace;* above a list (1)–(8) and *mostrar todo (18)*;
  `/w/bhava` in English, (5) with (a) (b) nested; `/w/bhijja` and `/w/kāyaggahaṇa` a paragraph as before; on a phone the three buttons
  still above "vol. … · p. …". *Copiar* on karoti still pastes the Meaning on one line.
- **For the editor to say** (brief §84, decided without asking): a grammatical label written before the number ("(adjetivo) (2)") is
  drawn after it, with its sense; text after the last sense ("Véase el original.") stays in the last sense; the repeat rule leaves
  as paragraphs rows whose senses run in order before a cross-reference written as a sense ("(3). Véase …"; 1,174 ES rows repeat, not
  split further). `tmp/senses/dist` (617 MB) can be deleted.

## After v0.28.5 (the article's buttons out of the head line on phones, brief §83): for the editor

- **The editor**: run the git commands given in the session (commit, tag v0.28.5, push). Changed: `VERSION`, `CHANGELOG.md`,
  `site/src/assets/style.css` (one block below 768 px), `site/test/editor/ui-test.js` (step 7's 375-px check), `site/test/editor/run.sh`
  (a comment: `ABH_FONTS`), `docs/abhidhana-project-brief.md` (§83), `docs/NEXT-SESSION.md`.
- **The editor tests on the Mac**: `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`; expect API pass 28
  fail 0, UI pass 61 fail 0, the three `375 px /w/…` lines naming the four web fonts. Record the result in brief §83.
- **Live check after the push** (`/data/version.json` 0.28.5), on a phone or at 375 px: on `/w/luñcana` and `/w/bhijja` the three buttons
  at the top right, above "vol. … · p. …", the headword line as before §81; a tap on *Citar* flashes *cita copiada* below them.
  At ≥ 768 px they stay beside the headword.
- **For the editor to say** (brief §83): the buttons are 26 px tall on phones (28 on desktop); on a phone they are drawn above the
  headword but come after it in the keyboard order. Left open: the chip *entrada corregida; el índice la escribe …* does not wrap and
  can widen a 320-px page after a headword edit (as in v0.28.4).

## After v0.28.4 (Copy / Cite / Share, brief §81; the citation normaliser, §82): done: tagged; the Mac test ran, brief §83

- **The editor**: run the git commands given in the session (commit, tag v0.28.4, push). The commit includes
  `tools/abhidhana_citefold.py` (new, from the advice chat) and its call in `tools/abhidhana_browse.py`.
- **The editor tests on the Mac** (step 7 is new): `PLAYWRIGHT=~/abhidhana-pw/node_modules/playwright sh site/test/editor/run.sh`;
  expect API pass 28 fail 0, UI pass 58 fail 0. Record the result in brief §81.
- **Live check after the push** (`/data/version.json` 0.28.4): on `/w/bhijja` the three buttons beside the headword; *Cite* pastes
  "Tipiṭaka Pāḷi-Myanmā Abhidhāna, vol. 15 (suplemento, encuadernado en el vol. 4/3), p. 686 (p. del PDF 713), s.v. bhijja. Edición
  digital, IEBH, v0.28.4. https://abhidhana.buddha-dhamma.net/w/bhijja (consultado el <today>)."; *Copy* pastes six lines, the
  Meaning marked *borrador, sin revisar*; *Share* on a phone opens the share sheet (Safari / iOS, Android Chrome: not tested so
  far), on a desktop copies the link. A citation chip such as *အပါဋ္ဌ* on `/w/khandhamatta` (vol. 6, PDF p. 488) now has a
  tooltip naming the work.
- **For the editor to say** (brief §81, decided without asking): the attribution line wholly in the page's language; "p. del PDF"
  in the Spanish citation (as the article line), not "PDF p."; the address written as read in Copy / Cite (`/w/luñcana`), encoded
  in Share.

## Next phase: the plan (28 Sep; decided by the editor the same day)

*Written in a Cowork planning chat; no data changed. Token figures are estimates, not measurements: drafting has run at
~555–717 agent tokens a line (brief §56–64); an image check is guessed at ~3 k tokens a page crop (not measured). Usage:
47% of the week at the time of writing, reset Sun 4 Oct 13:00 (Mexico). The Cowork drafting of 28 Sep (vols. 22, 24, 21,
20, 25, 14/3 + 4/3, ~29 M agent tokens) fell in this week, so very roughly 0.6 M tokens per 1% of the weekly limit — an
inference, not a measurement. A one-off reset of both limits is available until 22 Oct; the $250 cloud credit until 5 Nov
(whether cloud sessions also draw on the weekly limit is not verified: look at the Usage page after the first cloud job).*

**Where things run.** *Mac* (the editor in Terminal, or the Cowork VM for Python on the folder): git, tags, `git gc`, OCR and
re-cuts, the article step, witness joins, Reader data, wrangler. *Cowork*: anything needing `db/`, `witness/`, `tmp/` or the
PDFs (image checks: stage the PDF, render a crop in the cloud container, look at it), article-step development, decision
sheets, Project sync, **redrafts and rule changes** (decided: on the plan's limits, the one-off reset as backup). *Claude Code
cloud* (credit): only what is pushed (`articles.jsonl`, `pali.jsonl`,
`meanings/`, tools): `prep` / `merge` for books without a join (14/2, 14/3, 4/3, 20–25), redrafts, rule application, code
fixes testable on committed data (decided: **code fixes only**, on the credit). It cannot reach the page images (§55) and has no witness: nothing that re-preps a PCED book.

**Counted now** (28 Sep, light counts): flag rows in `meanings/*-flags.tsv` **41,060**; those mentioning "run-on" **2,443**
(14/3 330, 20 378, 21 306, 22 389, 23 240, 24 311, 25 180, 4/3 307, 14/2 2; none in the PCED books); `revision-queue.tsv`
3,397 lines; articles with no body in the books drafted from our text (brief §49, §56–64): 14/2 125, 14/3 845, 4/3 400,
20 352, 21 238, 22 301, 23 174, 24 268, 25 196 = **2,899**.

### Phase 0 — unblock (this week; cheap)
- ~~**0.1**~~ Done 29 Sep (the editor): `git gc` (item 4); 367.8 MiB packed, 0 loose. Was: `git count-objects -vH` and `git gc` before the article step rewrites 29 books.
  `tmp/_to_delete/` was deleted (28 Sep). (v0.26.0 is tagged, and editor mode is on: PR #33 came from it.)
- **0.2** ~~Slim the brief~~: done 28 Sep (v0.26.1): §2–49 moved unchanged into `docs/abhidhana-brief-archive.md` (Project:
  `claude/abhidhana-brief-archive.md`), a summary of the facts still in use in their place. The brief went from 248,594 to 114,880 bytes
  (the archive 137,481); §50–64 are most of what is left. Moving §50–61 too is possible later.
- **0.3** ~~Code fixes~~: done 28 Sep in Cowork (v0.26.2, brief §65; branch `v0.26.2-merge-fixes`, for the editor's review): 18, 16,
  19 re-merge byte-identically with their corrections; 4c's links 57.4 → 77.8%; 174722 (7); 176231 and 193595 are spelling marks, left
  for the editor. Was: Claude Code cloud (credit), ~300–500 k, code fixes on committed data (v0.26.2): `merge` re-applies `corrections-es.tsv`
  (needed before any re-merge in phases 1–2); 4/3's "see X" targets with ဩ read as သြ / သ (164 targets, 155 rows, 1c (af))
  restored in `prep`'s formula targets, then re-`merge 4c` (no redraft); a Burmese sense letter after "see X" written as the
  Latin one (174722, 176231, one 14/3 row).
- **0.4** ~~Cowork, ~20 k: find what fills the VM's `/sessions` disk~~: done 28 Sep (brief §67): **not this session's**
  (716 KB); 180 other Cowork session folders (15 Jun – 28 Sep), unreadable from here, fill it (9.2 GB used, 42 MB free). Nothing
  freed. Keep running romanisation and `merge` / `report` in Terminal or the cloud container, as since §57.

### Phase 1 — (a) + (b): the article step (Cowork develops, the Mac runs, the cloud redrafts)
**Reduced (the editor, 28 Sep, after §67).** Phase 1 is now: **1.3** the split pass **only in the books without PCED** (14/2, 14/3,
20–25, 4/3): about **200 articles gaining a body** (202 of the 2,899 no-body articles, §67: 14/2 64, 20 49, 24 24, 22 23, 23 21, 14/3 8,
21 5, 4/3 5, 25 3); **1.4** those splits checked by **B + C**; **1.6** their redraft. **No splitting in books 01–19** (4/1, 4/2, 14/1
included): there the Meaning comes from PCED per headword, so a split changes no Meaning box. The larger groups become **optional later
items** (1.8 below): the ~700 headwords inside a farther body on the page, the 311 homonym swaps of item 5b, the 4,601 headwords not in
the page text. **Phase 2 comes next after the reduced Phase 1.** 1.5 (the Mac re-run) and 1.7 stand as written, 1.5 for the nine books
only (no witness join needed, as none is a PCED book). The text of 1.1–1.7 below is kept as planned; where it differs, this paragraph wins.
(a) and (b) are mostly one problem: an unlocated article with no body usually has its text run on inside the article before
it (brief §49, §56–64). Measure first, then one new pass. **Measured (1.1, brief §67): true of 14/2 only.** Elsewhere the rule
reaches few rows; the plan below needs re-sizing before 1.3 (see 1.1).
- **1.1** Cowork, ~200–300 k, measurement only: for every unlocated headword, and every located one whose own line is a stub
  while the line before holds its headword + label, is the headword found at a line start inside a neighbour's body, followed
  by a label or `[`? Counts per book: run on / elsewhere in the page text / not in the text. In books 01–19 PCED says whether
  the text after each split is that headword's definition: **a precision figure without images**; in the OCR books only the
  image can say.
  **Done 28 Sep, Cowork (brief §67; tokens not measured).** Of 13,014 unlocated headwords **430 run on**
  (3.3%; 14/2 64 of 123, vol. 20 48 of 315), 1,204 are elsewhere on the page at a line start + label, 6,779 there only as a
  substring, 4,601 not in the page text; of 980 stubs, 41 run on. **Of the 2,899 no-body articles, 202 would gain a body.** PCED
  precision (books 01–19, 265 splits): the text after the split is ≥ 0.6 alike to that headword's definition in **67.2%** (≥ 0.8
  42.3%, < 0.4 16.6%), against 86.3% for articles located the usual way; closer to its own definition than the host's in 80.7%.
  Also measured: of the 1,204 "line start" ones, 696 sit in a farther article's body on the page, 311 on a located homonym's own
  line (item 5b); of the 2,443 "run-on" flags only 102 host a split this test finds (246 with located rows that have neither label
  nor analysis: 3,486 such rows, 185 run on). **For the editor, before 1.3:** the split pass by itself reaches ~470 articles (656
  with the no-label rows), not the ~2,000–3,500 assumed in 1.4 (A: ~1.5–2 M tokens, not 6–10 M); worth adding to 1.3: the
  farther-body host (up to ~700, precision not measured) and 5b's homonyms (311 here). The 4,601 not in the text are 1.7's; the
  run-on flags of the OCR books are mostly not reached by any rule measured so far.
- **1.2** ~~The gutter re-cut before the split~~: **not now** (the editor, 28 Sep); item 6 stays an optional later job, and the
  article step will then run again.
- **1.3** **Done 28 Sep, v0.27.0 (brief §69)**: 241 splits in the nine books, 234 articles gained a body (no-body 2,899 → 2,665); per-row
  digest PASS; 01–19 byte-identical. *(Reduced: the nine books without PCED only, ~200 articles; item 5b's homonyms moved to 1.8.)* Cowork, ~400–700 k: the split pass in `abhidhana_articles.py` (rule 1), with item 5b's homonym runs (177) in the same
  pass; each split row carries `split_from` / `split_rule`; tested as always (per-row digest: no field changes outside the
  split rows), measured against PCED in 01–19.
- **1.4** **Done 28 Sep (brief §69): every split checked on the image** (the editor's decision of 28 Sep, replacing B + C): 248 checked,
  234 right, 7 wrong (left out), 7 unsure (for the editor); `docs/splits-checked.tsv`. The image check of the splits. **Decided: B + C** (the editor, 28 Sep; confirmed for the reduced 1.3: the ~200 splits of the nine
  books; B's PCED half has no splits left to measure, §67's 67.2% stands as the indication). The options were: (A) every split on the image by Claude, ~2,000–3,500 splits × ~3 k ≈
  6–10 M tokens, several days of Cowork usage; (B, recommended) PCED's precision for 01–19 plus a stratified image sample in
  the OCR books (~150 splits, ~0.5 M); if ≥ 97–98% right, the rest kept by rule, marked `split_checked: sample`, with the page
  pane showing the image beside each on the site; (C) a review page (one line a split, the page image from R2) for the editor
  to tick, ~150 k to build plus the editor's hours; can go with (B).
- **1.5** **Done in the cloud container** (brief §69): articles, romanisation and reports of the nine books re-run; no witness join
  needed. Push v0.27.0 and the live check remain (the editor). Was: The Mac, minutes: articles + romanisation for the books changed, witness joins (01–19); push v0.27.0;
  live check.
- **1.6** **Done 29 Sep, v0.28.0 (brief §70)**: 238 split rows drafted (+2 formula rows), 29 hosts redrafted and 1 (186261) left with
  nothing, 126 hosts that had put the run-on text in `omitted` kept their Meaning with `flag` / `omitted` trimmed; 0.62 M agent tokens
  (drafting 0.32 M, host classification 0.30 M). Meaning rows 217,212 → 217,450. Was: **Next.** Sized by §69: 241 split rows + 156 hosts = 397 rows (≈ 0.25–0.3 M agent tokens at ~600–700 a row).
  *(Reduced: the ~200 split articles and their hosts; size to be re-estimated after 1.3.)* Cowork (plan's limits; the reset as backup), ~2.5–3 M: redraft the rows that gain their own text (OCR books; `prep NN --ids`,
  `merge NN --ids`) and the host rows whose drafts translated run-on text (the departures in 1c: 14/2 shards 05, 06, 08, 09,
  14; vol. 23 shard 04; vol. 24 shards 02, 06, 10, 13, 14; vol. 21 shards 04, 12, 14; vol. 20 shards 00, 03, 06, 14; 14/3
  shards 10, 11). Hosts that put the run-on text in `omitted` keep their Meaning; only their `omitted` line shrinks. PCED books
  need no redraft (their Meaning is PCED's, per headword). v0.28.0.
- **1.7** (b)'s remainder after 1.3 — still unplaced and bodiless: the `page.psm6` fallback (item 6's last step; Cowork ~300 k
  plus Mac OCR), or accept "not yet translated" with the page image. Sized by 1.1; **decide then.** (`/w/ogha`'s ogha¹, 175181,
  with no Meaning row, is one to look at.) **Sized by 1.1** (brief §67): 4,601 unlocated headwords are not in their page's text
  (13: 462, 06: 298, 16: 292, 4/1: 246, 10: 244, 15: 240, 03: 225, 18: 221, 14/3: 213, 09: 213); 6,779 are there only as a substring.

- **1.8** *Optional, later* (the editor, 28 Sep): the larger groups of §67 — the ~700 headwords at a line start inside a farther body on the
  page (the host taken from the page, not the neighbour; precision not measured), the 311 homonym swaps of item 5b (a homonym placed on
  the other's line), the 4,601 unlocated headwords not in their page's text (1.7's `page.psm6` fallback or the index's page errors).
  Not before Phase 2.
  **Homonyms planned 29 Sep (brief §85), docs only**: 489 runs / 1,050 flagged rows (§67 320, §32 175 runs, §69 10); PCED decides 154 of
  the 269 in 01–19 (133 rows hold another homonym's text, 4 of 4 confirmed on the image); in the nine books 17 of 30 sampled rows placed
  wrong. Proposed: the order rule R in `abhidhana_articles.py` (row i takes the i-th entry line when the counts agree; ¹ read as ံ/ာ
  allowed): 20 of 20 right on the image, PCED agrees with 95.8% of its moves; in 01–19 PCED gates it and moves 401 rows more; the nine
  books' residue (152 runs) on the image; addresses unchanged by construction. ~1.4–2.6 M. Five questions for the editor in §85.
  **Answered by the editor 30 Sep** (§86): R in all runs of all 29 books, PCED gating it in 01–19; PCED's permutation after a 20-row image
  check; the nine books' residue every run on the image (stage 2); rows without an entry of their own `same_as`; the 78 repeats and three
  misspellings to `index-errata.md` (stage 3).
  **Stage 1 done 30 Sep (brief §86)**: R (`order_rule`), `pced_gate`, `pced_homonyms` in `abhidhana_articles.py`, `ABH_HOMONYM=0` to turn
  them off (then all 29 books byte-identical: articles, reports, `pali.jsonl`). On: R moves 668 rows (PCED books 429, the nine 239), PCED 274
  (143 take a sibling's text); 341 hosts cut, 72 grown; digest 0 other changes; 46 new split candidates reported, not made. Image samples:
  C (R in the nine, outside the flagged runs) 28 right / 2 wrong / 0 unsure; D (PCED only) 19 / 1 / 0; the three wrong rows all beside an
  -ṃ form. Lists for stages 2–3 in `tmp/homonym18/` (`moved-ids.tsv` 1,356 ids for the D1 check; `stage2-runs.tsv` 153 runs / 397 rows;
  `stage2-mform-runs.tsv` 20 runs; `new-splits.tsv`; `s1/out/meaning-rows.tsv`, `recheck.tsv`). ~1.66 M tokens.
  **Next**: the editor reviews and commits stage 1 (no push, no tag); **stage 2**: the image table (`docs/homonyms-checked.tsv`,
  `HOMONYM_FIX`, `same_as`) for the 153 runs + 20 -ṃ runs + the three wrong rows + the 46 split candidates (~0.6–1.0 M at §85's rate;
  more at this session's ~25 k a row); **stage 3**: the redraft of ~230–340 OCR-book lines, the errata, the re-reads, the D1 check, the
  address check, the witness joins on the Mac, a version bump and the push.

  **Stage 2 done 30 Sep (brief §88)**: 172 runs / 456 rows read on the image (238 units, long runs by page; a second reader on 159 runs,
  93.4% agreement where one decided; the 26 disagreeing rows read here): 166 right now, 193 wrong now, 61 `same_as`, 36 unsure;
  `docs/homonyms-checked.tsv` → `HOMONYM_FIX` (420 rows, 16 books), applied before R, R and PCED skip those runs; §86's three wrong rows
  corrected; the 46 split candidates 44 right (made) / 1 wrong / 1 unsure. `ABH_HOMONYM=0` byte-identical to pre-1.8 (64 files); digest vs
  stage 1: 547 rows, 0 unexplained. `moved-ids.tsv` 1,844 ids; `meaning-rows.tsv` 860 rows for stage 3. Sub-agents 3.65 M tokens (gate:
  7.4 k a run on the first agent). **Next**: the editor reviews and commits stage 2 locally (no push); **stage 3** as above, with the
  larger redraft list of §88 §6, the witness joins on the Mac, `recheck.tsv` redone, and the unsure rows (H047 သ …) left for the editor.

  **Farther-body run-ons built 30 Sep (brief §89)**: `farbody_split()` in `abhidhana_articles.py`, all 29 books, after the homonym passes;
  `ABH_FARBODY=0` byte-identical to stage 2 (116 files). Candidates after stage 2: the measurement's 495 found again (494 the same); the rule
  proposes 604 (492 of them + 112 by the `normalise_label()` test). 01–19: PCED gate, 427 of 473 made (8 own < 0.4, 38 by a new end test: a
  neighbour's entry in the text's tail). The nine books: every split and moved row read on the image (147 items, second reader on 51): 108
  right, 39 wrong (12 start, 18 end too long, 9 end a line short); 96 splits made. 523 split rows, 272 hosts cut, 35 chained rows on their own
  line, 83 left unlocated (`farbody_unlocated`); digest 913 rows, 0 unexplained. Lists: `moved-ids.tsv` 2,754 rows, `meaning-rows.tsv` +177
  (105 drafts, 1 redraft, 6 withdrawals, 31 trims, 22 hosts to classify). Sub-agents 1.38 M. **Next**: the editor reviews and commits locally
  (no push); stage 3 as above, now with §89's rows; ~~the 39 wrong items~~ (done, v0.29.4, §95) and a better end
  rule for a later pass; the one-line-short ends PCED cannot see in 01–19.

  **Stage 3 done 30 Sep (brief §91), v0.29.0 prepared, not pushed. 1.8 is done** but for what is left open below. The 1,036 Meaning rows of
  the nine books: 330 drafted, 11 new formula rows, 263 redrafted (hosts classified the §70 way: 38 translated, 175 kept with `flag` /
  `omitted` trimmed; "about the same" 30 kept, 21 redrafted), 6 re-merged as formula, **53 withdrawn** (`docs/translation/withdrawn.tsv`);
  Meaning rows 217,450 → 217,738. Check files re-read in place (page-checks 17: 7 valid / 10 superseded; splits 24: 15 / 9; queue 26: 24 / 2).
  `index-errata.md` §5: 4 rows left, 174421 re-read on the image. `/w/` address → id: 0 differences of 221,154. D1 not reachable from the
  cloud: `tmp/stage3/d1check.py` on the Mac. §90 (citation tooltips) folded in. Sub-agents 1.72 M tokens.
  **Left open**: the 36 unsure image rows of §88 (H047 သ …) and 168888 သတ (§76 read it as သတ⁸; §88 left it without text); 174421 / 174419
  ဧဓတိ (the index lists ² before ¹); ~~the 39 wrong farther-body items of §89~~ (done, v0.29.4, §95: 36 made, 3 for the editor) and a better
  end rule, **for a later pass**; the one-line-short ends PCED cannot see in 01–19 (§89 §5).

### Phase 2 — (c) the final revision (1c)  — next after the reduced Phase 1
- **2.1** **Done 29 Sep** (`docs/translation/decisions.md`, Project `claude/decision-sheet.md`: a Markdown file, as the editor asked, not a
  Claude Docs doc). Was: Cowork, ~200–300 k: **one decision sheet** (a Claude Docs doc) with every open question, grouped by kind, not by
  volume: verb person (-si / -esi aorists, -tha, -ttha, -etha, -ittha, -aṁ, future headwords with a past); "see the original";
  senses printed twice (kept once: confirm); ~60 renderings (soka, sāsana, saṁsāra, cakkavāḷa, sikkhāpada, ပြာသာဒ်, ကမ္ဘာ, ကံ as
  act / object, ကြိယာ as verb, ဘုံ as storey, ဥတု as menses, ဟင်္သာ, စောင်း for vīṇā …); a policy for plant, animal and mineral
  names (‹Burmese› plus a tentative name in a note, or a name only when sure); Burmese months and places (romanised or ‹ ›); the
  open items of 1b. Each with its count, two example ids and the drafts' current choices. Labels (item 3) and the History (7c)
  can go in too. The editor decides in one or two sittings; decisions go to `stems.tsv`, `glossary.tsv`, `drafting-prompt.md`,
  as on 27 Sep.
- **2.2** **Counted 29 Sep with 2.1** (sheet §H and Appendix B: 41,042 rows by kind and book, an action proposed per kind;
  `tmp/dec21/flags.py`); per-book id lists per action still to make. Was: Cowork, ~150 k, a script: triage of the 41,060 flag rows by kind (OCR read-through, run-on — mostly gone after
  phase 1 —, person, see-X, nothing to translate, truncated / garbled, check on the page, tentative identification …), counts
  per book and kind, and a proposed action per kind: accept, re-render by rule (2.3), image (2.4), the editor (2.5).
- **2.3** Applying settled rules. **By script** where the change is lexical and the Spanish word unambiguous (R4–R8, R10, R11
  of the queue — `tmp/dec0927/mech.py` exists, uncommitted — and 2.1's lexical decisions): Cowork, ~300–600 k, a diff TSV for
  the editor to skim before merging. **By agents** where it needs the sense or the person (R2 person 1,684, R3 ပယ် 565, R9
  ဖောက်ပြန် 437, R12 လေ 119, the aorists across the OCR books, ကမ္ဘာ, ကံ, ဘုံ …): a short per-row prompt (rule, Burmese,
  current Spanish; the answer only the changed Spanish), ~300–450 tokens a row; 5,000–10,000 rows ≈ 2–4 M in Cowork.
  Every changed row stays `drafted` and records the rule (`revised: Rn`); `corrections-es.tsv` wins over both (0.3 first).
- **2.4** Rows to check on the page (the lists of §55–64 and flags naming the page; a few hundred ids): mechanical ones
  (numbers, headword / text disagreement, run-on residue) by Claude in Cowork, ~3 k a row; doctrinal or garbled ones by the
  editor in the page pane (no tokens). **Mechanical part done 29 Sep (brief §73–76)**: `docs/page-checks.tsv`, ~7–10 k sub-agent
  tokens a row, not ~3 k.
- **2.5** The editor's own review, in editor mode (the weekly export brings it in): by stem first (the top 1,000 stems carry
  59% of stem occurrences, brief §37; an approved stem is carried everywhere by 2.3), then one volume through to `reviewed` for
  v1.0.0 (`CHANGELOG.md`). 217,212 rows will not all be reviewed by hand; the status says which are.

### Phase 3 — (d) housekeeping, alongside
- ~~**The Reader**~~: **retired** (the editor, 28 Sep): noted in "Every session" and the README; the artifact left as it is.
- **Labels (item 3) and the History (7c)**: the editor's; can go into 2.1's sheet.
- **Item 9** (the 207 supplement rows beside vols. 15, 4/2, 16): planned (brief §78): way (c), a sidecar table, no Mac re-run; Cowork ~150–250 k.
- **Later**: 7b (14/3's analysis), 8 (label disagreements on the image), 10 (vol. 13's sixteen pages), 3b (case and citation
  abbreviations), page records to `sources-v1` (the editor), the title-page counts (open questions). ~~Budistas / Buddhistas (00c)~~: Buddhistas, v0.29.5.

**Budget.** Phases 0–2 with B + C: ~10–15 M tokens in all, now mostly in Cowork on the plan's limits (1.6 ~2.5–3 M, 2.3 ~2.5–4.5 M),
spread over more than one week, with the one-off reset (until 22 Oct) as backup; only 0.3 runs on the cloud credit. At the rough
rate above, 1.6 alone is on the order of 5% of a week.

**Decided (the editor, 28 Sep):** (1) the order above; (2) shrink the brief now (done, 0.2); (3) no gutter re-cut before the splits
(item 6 optional, later); (4) splits: B + C; (5) retire the Reader (done in the docs; the artifact stays); (6) code fixes in Claude Code
on the credit; redrafts and rule changes in Cowork. ~~**Next**: the editor runs `git gc` and pushes v0.26.1; then 0.3 in a cloud session
and 1.1 in a Cowork chat~~: done (0.3 v0.26.2, 1.1 §67). ~~**Next**: the editor reads §67 and decides 1.3's scope~~: decided 28 Sep
(§68): the split rule alone, in the nine books without PCED; the rest optional (1.8). ~~**Next**: the editor reviews and tags v0.26.4; then 1.3 (reduced), 1.4, 1.5~~: done (v0.27.0, §69). ~~**Next**: push v0.27.0; the
editor decides the seven unsure splits; 1.6 (redraft of 397 rows) in Cowork~~: pushed; 1.6 done (v0.28.0, §70). **Next**: push v0.28.0;
the editor decides the seven unsure splits; then Phase 2 (2.1 first). ~~2.1~~: done 29 Sep. **Next** (29 Sep): the work that needs no
decision (below); the editor answers the decision sheet at the end, then 2.3.

## Work that needs no decision (29 Sep, before the decision sheet is answered)

Facts and mechanics only; nothing re-renders a translation. Each result is kept for the end, not applied to the Spanish.
- ~~**2.2's id lists**~~: done 29 Sep (brief §71): `tmp/dec21/lists/NN-{accept,rule,image,editor}.tsv`, `lists/summary.tsv`.
- ~~**2.4 page checks, first batch**~~: done 29 Sep (brief §73): `docs/page-checks.tsv` (56 rows: the 11 headword / index rows, 8 index
  errors to `index-errata.md`; the 44 rows the agents asked to check, 22 as drafted, 20 differ, 2 unreadable; vol. 25 p. 15 prints 1384).
  ~~F1, first half~~: done 29 Sep (brief §75): rows 1–194 of 393 (books 01–20), 83 as drafted, 111 differ, 0 unreadable, appended to
  `page-checks.tsv` (now 312 rows; §73's 156798 / 184099 marked `superseded (§74)`; counted 310: 143 as drafted, 166 differ, 1 unreadable).
  ~~F1, second half~~: done 29 Sep (brief §76): rows 195–393 (vols. 21–25), 108 as drafted, 91 differ, 0 unreadable (8 rows set to
  *as drafted* at the merge, as §75 counted "only the flag wrong"), appended to `page-checks.tsv` (now 511 rows; counted 509: 251 as
  drafted, 257 differ, 1 unreadable); §75's 159115 (p. 322) and 163323 (p. 860) finished in place. F1 whole: 191 as drafted, 202 differ.
  **2.4 is done.** Left unread inside it (noted in §76): 168484's glosses (p. 510), 192123's mountain fractions and months (p. 721 on),
  166596's own article (printed lower on p. 299). Sub-agents: ~6.8 k tokens a row, each in its own folder.
  ~~the 59 headword / text disagreements~~ done 29 Sep (brief §74:
  34 as drafted, 24 differ, 1 unreadable; 11 index errors to `index-errata.md`; 156798 found on p. 41, 184099 read on p. 749). The Spanish of the 20
  that differ is unchanged, for the final revision. Was: 2.4 page checks, mechanical rows.
- ~~**The 14 "see X" targets with a stray mark**~~: done 29 Sep, v0.28.1 (brief §71). Was: (brief §65): `merge NN --ids` from their old drafts; no redraft.
- ~~**Script diffs for the lexical rules of 27 Sep**~~: done 29 Sep (brief §72): `tmp/dec0927/diffs/R*.tsv`, 583 rows would change; not merged.
- **Item 9** (the 207 supplement rows beside vols. 15, 4/2, 16): **planned 29 Sep (brief §78), docs only**. Recommended (c):
  keep book 4c everywhere; a sidecar `docs/supplements.tsv` (id, belongs_to, after_id) read by `abhidhana_browse.py` / `abhidhana_site.py`
  and the scripts; addresses frozen (sl assigned in today's order, then re-ordered); no data file, D1 or Mac run touched; Cowork
  ~150–250 k. PCED and Pn Daza have none of the supplement entries: no join gains, whatever the book. Moving the rows (a) would
  reassign 30–51 `/w/` addresses. Before building: the editor checks `/api/edits?book=4c` for ids 177206–177428.
- ~~**Item 3b**~~: done 29 Sep, v0.28.2 (brief §77): vol. 15's key transcribed (`tmp/abbr3b/`, drafted); 23 new rows and 2 spelling
  variants in `citation-abbreviations.tsv` (123 rows); citations matched 84.7% → 84.8%; the rest is OCR damage (normaliser not built).
  Was: transcribe the citation abbreviations (vol. 4/1 pp. 31–36, vol. 15 pp. 17–22) and the case abbreviations from the images.
- ~~**Item 4**~~: done 29 Sep (the editor): `git gc`; 367.8 MiB packed, 0 loose (before: 59 MiB loose + 337.6 MiB packed).
  No further action until it nears ~1 GB. Was: repo size (`git count-objects -vH`, `git gc`; the editor, in Terminal).
- Optional, larger: 1.8 (homonym swaps, farther-body run-ons), 7b (14/3's analysis), 8 (label disagreements on the image).

## Next, in order

00. ~~Versions~~: tags v0.1.0–v0.11.0 created by the editor; the footer shows `VERSION` (brief §43). Tag **v0.13.0** on the push of §48
   (and v0.12.0 on §47's, if not yet made). Each push that changes data or the site: bump `VERSION`, add a `CHANGELOG.md` section, tag.
00x. ~~After the §64 push (v0.26.0)~~: done 28 Sep (the editor): 0.26.0 served; About reads "25 volumes, bound as 29 books";
   `/w/omakadesanā` keeps *Análisis corregido* and has its Meaning. `/w/ogha` opens ogha¹ (175181), which has no Meaning row; ogha²
   (175182) has one (not looked into; see plan step 1.7). Tag v0.26.0 (the editor). Was: `/data/version.json` 0.26.0; `/w/ogha` (vol. 4/3) and `/w/bhijja` (the supplement to vol. 15, filed
   under 4/3) show a Meaning box, *borrador*; `/w/omakadesanā` keeps *Análisis corregido* and now has a Meaning; About: "los 25 volúmenes,
   29 libros" and "vols. 4/3, 14/3 y 20–25" from our OCR. Tag v0.26.0.
00w. ~~After the §63 push (v0.25.0)~~: done 28 Sep (the editor): 0.25.0 served, `/w/puthujjana` shows vol. 14/3's Meaning box (*borrador*),
   About lists 14/1–25. Was: `/data/version.json` 0.25.0; `/w/pīti` and `/w/puthujjana` (vol. 14/3) show a Meaning box,
   *borrador*; About: "vols. 1–3, 4/1, 4/2, 5–13 y 14/1–25". Tag v0.25.0.
00v. ~~After the §61 push (v0.24.0)~~: done 28 Sep (the editor): 0.24.0 served, `/w/hetu` shows vol. 25's Meaning box (*borrador*), About
   lists 15–25. Was: `/data/version.json` 0.24.0; `/w/hetu` and `/w/soka` (vol. 25) show a Meaning box, *borrador*;
   About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2 y 15–25". Tag v0.24.0.
00u. ~~After the §60 push (v0.23.0)~~: done 28 Sep (the editor): 0.23.0 served, `/w/vedanā` shows vol. 20's Meaning box (*borrador*), About
   lists 15–24. Was: `/data/version.json` 0.23.0; `/w/vīriya` and `/w/vedanā` (vol. 20) show a Meaning box, *borrador*;
   About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2 y 15–24". Tag v0.23.0.
00t. ~~After the §59 push (v0.22.0)~~: done 28 Sep (the editor): 0.22.0 served, `/w/saddhā` shows vol. 21's Meaning box (*borrador*), About
   lists 21–24. Was: `/data/version.json` 0.22.0; `/w/saddhā` and `/w/sati` (vol. 21) show a Meaning box, *borrador*;
   About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2, 15–19 y 21–24". Tag v0.22.0.
00s. ~~After the §58 push (v0.21.0)~~: done 28 Sep (the editor): 0.21.0 served, `/w/sīla` shows vol. 24's Meaning box (*borrador*), About
   lists 22–24. Was: `/data/version.json` 0.21.0; `/w/sīla` and `/w/sukha` (vol. 24) show a Meaning box, *borrador*;
   About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2, 15–19 y 22–24". Tag v0.21.0.
00r. ~~After the §57 push (v0.20.0)~~: done 28 Sep (the editor): 0.20.0 live, `/w/samādhi` *borrador*, About lists 22 and 23, search
   ranks na before ṅa / ña (v0.19.1). Was: `/data/version.json` 0.20.0; `/w/samādhi` and `/w/samatha` (vol. 22) show a Meaning box,
   *borrador*; About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2, 15–19, 22 y 23". Tag v0.20.0 (and v0.19.1, if not yet tagged).
00q. ~~After the §56 push (v0.19.0)~~: done (the editor, 28 Sep; checked with 00r). Was: `/data/version.json` 0.19.0; `/w/sāsana` (191175) and `/w/sāvaka` (190948) show a Meaning
   box, *borrador*; About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1, 14/2, 15–19 y 23". Tag v0.18.5 and v0.19.0 (both on this branch).
00p. **v0.18.4** (28 Sep, no brief section): vol. 4/3's article step re-run (`abhidhana_articles.py 4c`, `abhidhana_romanise.py 4c`)
   with the three analyses corrected in editor mode and exported in v0.18.2 (176136 omakapatta, 176140 omakasatta, 176144
   omakkhi). Checked live 28 Sep (the editor): `/w/omakasatta` shows *Análisis corregido*.
00o. ~~After the §54 push (v0.18.3)~~: done, checked 28 Sep (the editor): 0.18.3 live, `/w/pamattakaraṇaṭṭha` shows the new
   draft. Was: `/data/version.json` 0.18.3; `/w/pamattakaraṇaṭṭha` (210168) shows the new draft
   (*el significado / sentido que es el hacer / producir el descuido*), *borrador*. Tag v0.18.3.
00n. ~~The weekly export workflow~~: done. Added in v0.18.1; its first run opened PR #33 (v0.18.2, three analyses of 4/3),
   merged 28 Sep (brief §53, corrected). Was: **The weekly export workflow** (v0.18.1): `.github/workflows/export-edits.yml`, Monday 10:00 UTC and on demand
   (Actions → Export edits → Run workflow). The repository and the organisation allow Actions to open pull requests
   (the editor, 28 Sep); the workflow asks for `contents: write` and `pull-requests: write` itself, so the default
   permission can stay read-only. First manual run: to do after the push; with no edits it ends "No new edits", with edits
   it opens a PR `vX.Y.Z: edits from editor mode (date)`. After merging such a PR: tag it, and on the Mac re-run the
   article step for the books the PR lists. This settles 00m (b).
00m. **After the §53 push (v0.18.0)**: `/data/version.json` 0.18.0; Browse unchanged for a visitor. Once editor mode is on
   (00l): open an article's *Editar*, switch *Análisis* to *Latín*, type `omaka + patta`: *se guarda* ဩမက + ပတ္တ, *relectura*
   ✓; type a capital: *Guardar* disabled. Check the Burmese in the Mac's font (the cloud's Chromium lacks a Myanmar shaper).
   For the editor: (a) the tall ā ါ / ာ is invisible in roman; the converter writes Aksharamukha's form (သမ္ပာ, while most
   volumes print သမ္ပါ): keep, or follow the print for ္ပ (brief §53)? (b) ~~the weekly export workflow~~: done in v0.18.1 (00n). Was: the weekly export workflow
   (`.github/workflows/export-edits.yml`, cron `0 10 * * 1` + manual; export via `--api`, patch bump, CHANGELOG line, PR on
   `edits/YYYY-MM-DD`) was not written: the cloud session's permission check refused the file. The export tool's new
   `--summary FILE` gives the books, fields and books to re-run for it. Allow it in a new session, or add it by hand; it
   needs Settings → Actions → General → Workflow permissions: *Read and write* and *Allow GitHub Actions to create and
   approve pull requests*.
00l. **After the §52 push (v0.17.0)**: check the live site (fetch `/data/version.json` first): 0.17.0; Browse unchanged for a
   visitor (`/w/luñcana`: *corregido*, no *Editar* button); `/api/edits?book=18` answers 503 "no database bound" until step C
   below (the page ignores it and shows the published data). Tag v0.17.0.
   **Then switch editor mode on** (the editor, Cloudflare dashboard; `docs/editor-mode.md` §2, steps 1–15): create the D1
   database `abhidhana-edits` and run `site/d1/schema.sql`; an Access application (self-hosted) on `abhidhana.buddha-dhamma.net`
   paths `edit` and `api/admin`, policy *Allow* the editor's e-mail; in the Pages project check the root directory is the repo
   root, bind D1 as `DB`, set `ACCESS_TEAM_DOMAIN`, `ACCESS_AUD`, `EDITOR_EMAILS`; redeploy; run the checks of §2 D.
   To bring edits into the repo (on the Mac): `npx wrangler d1 export abhidhana-edits --remote --output …/edits.sql`, then
   `python3 tools/abhidhana_edits_export.py --d1 …/edits.sql` (report) and `--write`; re-run the article step for the books it
   lists (`abhidhana_articles.py NN && abhidhana_romanise.py NN`); VERSION, CHANGELOG, push, tag.
00k. ~~After the §51 push, check the live site~~: done 27 Sep: version 0.16.0; `/w/omakadesanā` and `/w/omakadassa` show the
   analysis marked *corregido* (Análisis corregido); `/w/vātakuppa` shows *corregido*. Tag v0.16.0 (the editor).
00j. ~~After the §50 push, check the live site~~: done 27 Sep (in-app browser): `/data/version.json` and every page's meta 0.15.0;
   `/w/pamattakaraṇaṭṭha` (vol. 14/2): the Burmese definition begins မေ့ လျော့ခြင်းကို; `/w/akālacārī` (id 356) begins (က).
   Pushed as `e79103b`, tagged v0.15.0 by the editor.
00i. ~~After the §49 push, check the live site~~: done 27 Sep (the editor). Was: 0.14.0; `/w/parinibbāna` shows *borrador*; About lists 14/2.
00h. ~~After the §48 push, check the live site~~: done 27 Sep (the editor): 0.13.0 live, About lists vols. 15–19, the five
   /w/ pages show *borrador*. Was (fetch `/data/version.json` first): 0.13.0; `/w/bhava` (vol. 15),
   `/w/magga` (vol. 16), `/w/rūpa` (vol. 17), `/w/loka` (vol. 18), `/w/vipāka` (vol. 19) show a Meaning box, *borrador*;
   About: "vols. 1–3, 4/1, 4/2, 5–13, 14/1 y 15–19".
00g. ~~After the §47 push, check the live site~~: done 27 Sep (brief §48). Was (fetch `/data/version.json` first): 0.12.0; `/w/dukkha` (vol. 10),
   `/w/nibbāna` (vol. 12), `/w/paṭisandhi` (vol. 14/1) show a Meaning box, *borrador*; About: "vols. 1–3, 4/1, 4/2, 5–13 y 14/1".
00f. ~~After the §46 push, check the live site~~: done 26 Sep (brief §47). Was (fetch `/data/version.json` first): 0.11.0; `/w/cakkavatti` (vol. 7),
   `/w/jhāna` (vol. 8), `/w/taṇhā` (vol. 9) show a Meaning box, *borrador*; About: "vols. 1–3, 4/1, 4/2 y 5–9".
00e. ~~After the §45 push, check the live site~~: done 26 Sep (brief §46). Was (the Cloudflare build takes some minutes: fetch `/data/version.json`
   first): `/w/kilesa` shows vol. 6's Meaning box, *borrador*; About: "vols. 1–3, 4/1, 4/2, 5 y 6"; version 0.10.0.
00d. ~~After the §44 push, check the live site~~: done 26 Sep (brief §45). Was: `/w/katvā` shows `[kara + tvā]` with the Burmese analysis on its own
   line below; `/w/ulūka` the romanised derivation (`… dhān ṭī 638. ula + ṇūka. …`) and the Burmese line; the article
   line and the page pane read "p. 620 · p. del PDF 662" (`/w/ehalokika`; page the pane with ‹ › and the printed page
   follows); the search list; vol. 2 PDF 241 (p. 224) and vol. 22 PDF 920 (p. 881); `/volumes/` read page view (printed
   p. on pages without records); vol. 5's Meaning boxes (`/w/kaṅkhā`); About: "vols. 1–3, 4/1, 4/2 and 5".
00c. ~~After the §43 push, check the live site~~: done 26 Sep (brief §44).
   ~~**"Budistas" or "Buddhistas"**~~: decided **Buddhistas** (the editor, 1 Oct 2026); applied in v0.29.5 (brief §96).
00b. ~~Check the live site after `5db316f`~~: done 26 Sep (brief §42).

0. ~~Vol. 25 at 200 dpi~~, ~~the README~~, ~~the website~~: done 25–26 Sep. **The site is live** at
   https://abhidhana.buddha-dhamma.net (the editor deployed it; checked 26 Sep in the browser: all 29 books,
   221,154 headwords, search, label pop-ups, About and Labels pages, 404 page). `site/src/_headers` now
   makes browsers revalidate `/data/*` and `/assets/*` on every load; with the old one-hour cache a
   visitor saw vol. 25 as "coming" after it was published.
1. ~~Page images~~: all 29 books live, 25,700 pages, 2.5 GB; `check` clean (brief §35).
0b. ~~**Push the 26 Sep night work** (brief §40)~~ (pushed as `5db316f`; the §42 check covered the Meaning box,
   (ti) labels, PCED and "corrected" marks, versioned assets). Still to look at on the live site: the search list, Hide index
   (`\`), the ES/EN switch at ~1,000 px, the alphabet in roman mode, the About credits. (`tmp/sitetest/`, the test tarballs,
   was deleted by the editor on 26 Sep.) (The Reader was not republished; it is retired, 28 Sep.)
0c. **Hand corrections** go in `docs/corrections.tsv` (brief §40); re-run `abhidhana_articles.py NN` and
   `abhidhana_romanise.py NN`. Confirm the `roman` column of `docs/labels.md` §0.
1a. ~~**Vol. 14/2 drafted**~~: done, with the redraft of 28 Sep (brief §54); what follows is for review and the Mac. (Approved by the editor, 27 Sep, after trial shard 00; brief §49): 6,795 rows from the text layer,
   1,406 flagged, omissions in `meanings/14b-omitted.tsv`. Live check of v0.14.0 done 27 Sep (the editor).
   ~~Redraft 497 rows~~ whose Burmese now begins with the restored first words: done 28 Sep (brief §54, v0.18.3), two shards,
   339,035 agent tokens; flags 1,406 → 1,128. For the editor: aorists in -esi were put in the 2nd person by one agent (213807,
   213826, 214262) and the 3rd by the other (215427, 215433, 215546), all flagged: which person for -esi? 211785 runs on into
   six headwords (ပရသက္ကာရ … ပရသတ္တ), only the first translated. 213590 and 215011: `prep` still drops the restored ပရိ with a
   Pāḷi span (the drafts read it back, flagged).
   ~~On the Mac: re-run `prep 15` and compare with a copy made before the §49 changes~~: done 28 Sep, byte-identical to
   `tmp/meanings/v15/` (brief §62, v0.24.1).
   For review:
   - run-on headwords with no body: 210255, 210257, 210262 (their text is inside 210254, 210256, 210261); left without a
     Meaning for now (the editor, 27 Sep). Across 14/2, 123 unlocated articles have no body; brief §49 lists the host rows,
     which the agents handled two ways (left out, or translated inside the host);
   - 210324: starts with a grammarian's note (…ဝ-ပစ္စည်း); its analysis bracket is not flagged as damaged, so prep did not cut it;
   - ~~the first word(s) of a body lost~~ in `abhidhana_articles.py`: fixed 27 Sep (brief §50), 6,003 bodies in 29 books; in books
     01–19 kept only where PCED agrees. 324 rows now have the restored words read as a Pāḷi span (brief §50): cosmetic, for the
     span finder (§40).
1c. **The final revision** (the editor, 27 Sep): the translations are revised after the whole dictionary is drafted; until then
   no re-rendering. `docs/translation/revision-queue.tsv` lists 3,382 rows that conflict with the rules of 27 Sep (brief §51);
   new drafts follow the rules through `drafting-prompt.md`. Corrections go in `docs/translation/corrections-es.tsv` (a re-`merge`
   of a book must re-apply them: `merge` does not yet). Rule 1 (split run-on articles, e.g. 210255 inside 210254) is for the
   article step on the Mac, each split checked on the page image.
   **Added 28 Sep (the editor: review questions wait for this revision, not asked before):** (a) the 20 ids of vol. 23 shard 00
   listed in brief §55, against the page image; (b) aorists in -si / -esi, drafted in the 3rd person and flagged as the prompt
   says (vol. 23: 185770, 185942 and the rest of the book's "aorist" flags; 14/2: brief §54); (c) run-on articles in the
   OCR books: only the headword's own text translated, the run-on text in `omitted`, flagged "run-on article: X" (vol. 23:
   185509/10, 185571/72, 185646–48, 185791/92, 185844/45, 185852/54 and the rest in `23-flags.tsv`; 177547 sannipatita inside
   177546 in vol. 22), to be split by rule 1; the «Sn» of a run-on article kept in its host row (185509, 185874).
   From the rest of vol. 23 (brief §56): (d) shard 04 translated a headword's definition from the previous line's run-on text in
   187500, 187501, 187506, 187608, 187609, 187611 (the other shards left it in `omitted`); (e) renderings that differ between
   shards: sikkhāpada *regla de entrenamiento* (shard 08) vs ⟦=sikkhāpada⟧ (11, 12); သဘောလက္ခဏာ (03); ဦးချို *copete* in 191722,
   191731; Burmese month names romanised or in ‹ ›; Pāḷi kept without a stem: sarūpa, saraṇagamana, sāsana, kahāpaṇa, meru;
   (f) headword and text disagree, and rows to check on the page: the lists in brief §56.
   From vol. 22 (brief §57): (g) the person of -si / -esi aorists and of -tha was not applied alike: most shards 3rd person, flagged;
   shards 00 (177619, 177654), 07 (180994), 08 (181408) 2nd person by the rule, flagged; -tha as a 3rd-person aorist in 180237,
   180549, 180993; (h) run-on articles (368 flags) and senses printed twice (68), as in vol. 23; shard 14 translated both parts of
   184524, shard 12 the second copy of 183148, 183239, 183446; (i) renderings the agents chose: ဝါဒ ⟦ဝါဒ⟧, သဗ္ဗညု kept Pāḷi, ပူပန်
   *angustia*, ငြိမ်းအေး *aquietamiento*, ရဟန်းတရား ⟦=dhamma⟧, ကောင်းစွာ (sam-) *completamente*, the ပယ်နုတ်-ပယ်ဖျက်-… chain,
   ကျမ်းတက် *nexo textual*, ဒြဗ် *cosa*; (j) rows to check on the page and headword / text disagreements: the lists in brief §57.
   From vol. 24 (brief §58): (k) run-on articles handled four ways: most shards as the prompt says; shard 10 moved proper-name articles'
   senses to the line where the article starts (207948/49, 208084/85, 208153/54, 208185/86); shard 13 translated a gloss from the previous
   line (209515, 209651); shard 06 translated run-on articles inside the host row (206033, 206202); shards 02 and 14 translated homonyms
   together (204189–90, 204388, 209954, 210023); (l) ~25 truncated glosses in 203784–203800, and split glosses (209243/44, 209453/54,
   209511/12, 209059/60); (m) renderings: ချမ်းသာ *felicidad*, သိမ်မွေ့ *sutil*, အဆောက်အဦ *equipamiento*, သုသာန် *osario*, အင်ကြင်း
   ⟦=sāla⟧, ‹ကညစ်› (209855 vs 209881–84); 134 rows keep Burmese names in ‹ ›; (n) headword / text disagreements and rows to check on
   the page: the lists in brief §58; shard 05 corrected မွှေး (fragrant) without flagging it.
   From vol. 21 (brief §59): (o) run-on articles and senses printed twice handled apart from the prompt: shard 04 translated five sagga
   homographs together (166028); shard 12 translated both printed copies of satti 170052, sattha 170159, satthaka 170167, satthu 170259;
   shard 01 moved «S» placeholders out of run-on text (6 lines); saddhā 171012–15 and saddhādhimutta 171074–75 spread over several ids;
   saṅkhāra 166574's two copies disagree on vitakka / vicāra (kāya- or vacīsaṅkhāra); (p) renderings the agents chose: saṁsāra kept Pāḷi,
   ဆုတ်နစ် *hundirse*, cakkavāḷa / lokadhātu / sāsana kept Pāḷi, သံဂါယနာတင် *llevar a la saṅgāyanā*, the robe names (ဒုကုဋ်, သင်းပိုင်,
   ကိုယ်ရုံ), သစ္စာ kept ⟦ ⟧ also as truthfulness or vow, ထာဝရဘုရား *Dios*, ပြာသာဒ် ⟦=pāsāda⟧ vs *palacio* (shard 11), သီတင်းတစ်ပတ်
   *semana de observancia*, သဒ္ဒါ *palabra*, grammatical သုတ် *regla*, သူတော်ကောင်းတရား *la Enseñanza de los buenos*, သပြေ *jambolán*;
   (q) person: 170811, 170829 follow the Burmese pronoun against the Pāḷi ending; 164276 saṁsariṁ 1st person against "they"; -si / -ttha
   aorists in the 3rd (saṅkhobhesi, saṅgamesi, 167879); (r) to fix or check: 166145 left ‹ရွဲရှာ› (ရွံရှာ, *recelar*); lost numbers in
   167097, 167190, 167285–88, 167293–94, 170013, 170259; garbled sense numbers in 171365–66, 171730–31; 169835's headword
   (sattavidhabojjhaṅga?); the rest in brief §59 and `21-flags.tsv`.
   From vol. 20 (brief §60): (s) run-on and split articles handled apart from the prompt: shard 14 translated text run on into the line
   before under its own headword (163650, 163859), shard 00 likewise (156817, 157106); shard 06 translated each fragment of vuṭṭhāna
   (159659–61) and vuḍḍha (159786/88) where it sits; shard 03 merged doubled sense lists (158148 … 158575 vihāra); 160483 vutti's sense 1
   untranslated; (t) person: -si / -esi in the 2nd by the rule in shards 09, 11, 14 (161357; 162064 … 162313; 163593, 164032, 164046), in
   the 3rd against it in 00 and 04 (156880; 158718, 158720, 159105); -etha optatives 3rd (163759, 163911, 163935/36); future headwords
   with a past or ပြီ (158190, 158221, 162215–19); (u) renderings: စောင်း *arpa* for vīṇā (a lute); …သဒ္ဒါ *regla gramatical* vs *palabra*
   (shard 00); ဆို / ဟော / မိန့် *dicho / enseñado / declarado*, အပြားရှိသော *de la clase ya dicha* (07); vagga / saṁyutta / peyyāla plain,
   *la* ⟦saṅgha⟧ (13); ဥပုသ်ကံ ⟦=kamma⟧ (14); Burmese place names romanised (10); 96 rows keep Burmese in ‹ ›; (v) to fix or check:
   161886 (Vessabhū, "did not lay down" against the scan), 157122, 158447, 159535–36, 159779, 160369 (headword and text disagree),
   159512 (120 for 20?), 163323 saṁyuttanikāya (totals), 158386 (garbled list); the rest in brief §60 and `20-flags.tsv`.
   **Added 28 Sep (the editor, at the v0.23.0 live check):** (w) `/w/vedanā` (vol. 20) skips from sense (1) to (3), and (1) *que suele
   experimentar* looks like a neighbour's gloss: check on the page image at the final revision (the OCR body, `prep`'s Burmese and the draft).
   From vol. 25 (brief §61; the noisiest book: 10.4% of drafted lines clean): (x) run-on and split articles: 219098 hadanti holds hadaya's
   whole article (hadaya has no row), 218758/59 split, 220180 hira holds hirañña, 17 empty own lines in shard 00 (soṇḍa, sota², sotāpatti,
   sottiya, sogandhika, soṇadinna, soceyya), «S1» of run-on text kept in 218207, 218553; (y) person: -si / -esi aorists in the 3rd against
   the rule (sodhāpesi, sobhesi, hanāpesi, harāpesi, hasāpesi, shard 05's), -ittha / -ittho 2nd (shard 02), hāyetha 3rd sg attanopada,
   passives with an active gloss (220177, 220489), 220556 negative, 220333 hissāmi with "we"; (z) renderings: soka kept ⟦=soka⟧ (89 rows),
   ‹ဟင်္သာ› kept (vol. 9: *cisne*), ကံကြမ္မာ *castigo* (218561), ကျပ် *kyat*, tentative plant and mineral names (Oroxylum, moringa, Cassia
   fistula, myrobalan, orpiment, *cúrcuma*, chickpea, asafoetida, ginger), 140 rows with Burmese in ‹ ›; (aa) to check on the page: 218795,
   218819, 218937/38, 218962, 219080, 220960, 220963, 221043 (garbled), 220741, 221016, 221101 (rebuilt from context), 220291, 221136–40
   (ဟမ်း), 220870, 220888 (အမွန်), 221148 (ḷa "30th of 41 letters"); the rest in brief §61 and `25-flags.tsv`.
   From vol. 14/3 (brief §63): (ab) run-on articles: 199993 makulārāmavihāra holds ~13,500 characters of puṇṇa's stories (199989?), 194629
   pasūrasuttaniddesa a Pasenadi article (untranslated), paharati 194966 / 194982–91, 197689 pāḷi translated in both passes (cut one), 198085
   holds the -sutta's article (translated); (ac) person: -si / -esi aorists in the 3rd against the rule in most shards, in the 2nd in shard 10
   (pāhāsi, pāhesi), -ttha 2nd in 193484 (*llovisteis*), pasādesi 194465/66 split, -aṁ forms as 1st (196508, 196512, 196513); (ad) renderings:
   ကြည်ညို *devoción*, တရား *norma* / *estado*, ပုဂ္ဂိုလ် *persona*, ပုစ္ဆာ kept, သုံးသပ် *tocar*, ပူဇော် *venerar*, ပြာသာဒ် *palacio*, ပါဠိ
   *texto ⟦pāḷi⟧*, ဆွမ်း *comida de limosna*, ပဟိုရ် *vigilia*, ⟦=vibhatti⟧ ⟦=bahuvacana⟧ ⟦=puthujjana⟧, ကောင်းမှုကုသိုလ် *buena acción
   meritoria*; (ae) to fix: 196223 ⟦=kappa⟧ for ကမ္ဘာ, 196519/20/33 Spanish plural agreement, 192761 / 192811 `terms`, 202742 poṭalikā (see
   202745), 201993; headwords pāpatara, pāparāgī, pāpabhikkhamānā, pāpintave, pāvikatara; the rest in brief §63 and `14c-flags.tsv`.
   From vol. 4/3 (brief §64): (af) the drafting agents' reports for 4/3 were not kept (brief §64): read `4c-flags.tsv` (2,232 rows) and
   `4c-omitted.tsv`; the 207 supplement rows (177206–177428) are kept under 4c until item 9; "see X" targets with ဩ read as သြ / သ
   (*sravādattha* in 176688, *sratarati*, *sradahati* …: 164 targets in 155 rows would link once restored) want a fix in `prep`'s formula
   targets and a re-`merge 4c`, not a redraft (**done**, v0.26.2, brief §65: 884 of 1,136 links match; 103 of the 252 left hold a
   line-break hyphen); a Burmese sense letter after "see X" in 174722 (ရ: the digit ၇, now (7)), 176231 (န) and 193595 (လ): spelling
   marks (ဏ / န, ဠ / လ), not senses, left as drafted for the editor to render; 14 rows in 14/3 and 20–25 get a cleaner link at their next
   re-merge (brief §65).
   From the redraft of the split rows and hosts (brief §70): (ag) 219099 hadaya lacks sense (1) *heart* (နှလုံးသား), which stood in the
   host's old text: the split begins in the article's second, garbled pass (check on the page, vol. 25); 180232 samacchera's own gloss may
   sit in the split-off 180231; 214130 paripūresuṁ and 216712 palāyana open with a leftover "see" fragment, then a second homonym translated
   as the host's own; 195010 pahari holds a second ပဟရိ article, translated; 208563 «S1» inside a run-on bracket; 163881 saṁvidhāna sense (d)
   Spanish *repartir* vs English "breaking open"; 180718 (27 thousand vs 27 × 100,000); 176432 *vosotros* (vosotros or ustedes: for 2.1);
   216659 ကြံ read ကြံ့ (rhinoceros); 210984–85 causative -စေ kept.
1b. **Translation** (brief §37, §39–64). **Drafted: all 25 volumes, 29 books** (217,212 rows, 98.2% of the index, none reviewed; 217,450, 98.3%, after the split redraft of v0.28.0, brief §70; flags in `meanings/NN-flags.tsv`). **Vol. 4/3 merged** (v0.26.0, brief §64, from §63's drafts; the editor decided 28 Sep to draft it; it was deferred on 26 Sep, brief §44). **Next is the final revision (1c).** PCED's vols. 1–19 are all drafted (brief §48).
   **The OCR books** (brief §55–56): **vol. 23 drafted and merged** (v0.19.0; 6,906 rows, 67.6% of drafted lines flagged,
   with `omitted` or empty; 3.75 M agent tokens). **Vol. 22 drafted and merged** (v0.20.0, brief §57; in Cowork, one wave of 17
   agents, no usage-limit stop; 7,613 rows; 75.0% of drafted lines flagged, with `omitted` or empty; 4.73 M agent tokens, ~626 a
   line). The Cowork VM's `/sessions` disk is full (pip fails there): run `merge` / `report` in the cloud container, or free space
   first. ~~On the Mac: re-run `prep 15` against the real witness~~: done 28 Sep, byte-identical (brief §62, v0.24.1).
   **Vol. 24 drafted and merged** (v0.21.0, brief §58; one wave of 15 agents, no usage-limit stop; 6,685 rows; 69.0% of drafted
   lines flagged, with `omitted` or empty; 3.94 M agent tokens, ~600 a line; the VM's disk still full, merge / report in the cloud).
   **Vol. 21 drafted and merged** (v0.22.0, brief §59; one wave of 17 agents, no usage-limit stop; 7,752 rows; 67.9% of drafted
   lines flagged, with `omitted` or empty; 4.77 M agent tokens, ~627 a line; the VM's disk still full, merge / report in the cloud).
   **Vol. 20 drafted and merged** (v0.23.0, brief §60; one wave of 15 agents, no usage-limit stop; 6,947 rows; 67.3% of drafted
   lines flagged, with `omitted` or empty; 4.86 M agent tokens, ~717 a line, the most so far: long encyclopaedic articles; the VM's
   disk still full, merge / report in the cloud).
   **Vol. 25 drafted and merged** (v0.24.0, brief §61; one wave of 8 agents, no usage-limit stop; 3,732 rows; 89.6% of drafted
   lines flagged, with `omitted` or empty, only 10.4% clean, the noisiest book; 2.26 M agent tokens, ~599 a line; merge / report in the cloud).
   **Vol. 14/3 drafted and merged** (v0.25.0, brief §63; two waves, 20 agents then 1, no usage-limit stop; 9,348 rows; 71.7% of drafted
   lines flagged, with `omitted` or empty; 5.59 M agent tokens, ~590 a line; merge / report in the cloud container). **Vol. 4/3 with its
   supplements merged** (v0.26.0, brief §64): drafted in §63 (11 shards in 14/3's second wave), unpacked from
   `tmp/meanings/mean4c-out-0928u.tar.gz` (md5 `1c050a8…`) into `tmp/meanings/v4c/out/`, checked again (4,803 lines, 0 errors), merged and
   reported in the cloud container (the VM's disk still full); 4,784 rows, 75.9% of drafted lines flagged, with `omitted` or empty, 24.1%
   clean; 207 rows are the supplements to vols. 15 (50), 4/2 (107) and 16 (50), kept under 4c (brief §16, item 9).
   **14/3 and 4/3 prepared** (brief §62, measurement only): `tmp/meanings/v14c` (9,465 to draft, 21 shards) and
   `tmp/meanings/v4c` (4,803 to draft with the three supplements, 11 shards). `witness/join-4c.jsonl` pairs nothing;
   since v0.24.1 `prep` counts such a join as none, and `prep 4c --shards 11` gives `v4c` byte for byte (`prep_nojoin.py` is no
   longer needed; never draft from `v4c-rawbody`). Clean-row signal: 14/3 49.1%, 4/3 40.5% (vols. 20–25: 23.0–56.1%).
   **Decided (the editor, 28 Sep): draft both 14/3 and 4/3, drafts only, reviewed at the final revision (1c).** Same path: `prep NN --shards N --work
   tmp/meanings/vNN` (~445 lines a shard), agents with `23-shard00-prompt.md` (vol., shard, line count and paths changed).
   ~~**Next: the books with no PCED**~~: 14/3 done (§63), 4/3 merged (§64). Was: could only be drafted from
   our OCR body: the editor to decide, as for 4/3 (brief §44 measured the OCR body against PCED on 4/1 and 4/2). If yes:
   `prep('NN', N)` from Python (N so that shards are ~450 lines), each book's `workNN.json` and `shards/` in
   `tmp/meanings/vNN/`; one agent and scratch folder per shard (20 at once) with `docs/translation/drafting-prompt.md`
   (brief §48; a wave can stop at the usage limit: its RESUMING note covers that); for `merge NN` and `report NN` move the
   book's three up to `tmp/meanings/` and back after (brief §46). Vol. 15's supplement in 4c (53 ဘိဇ္ဇ rows, item 9) was
   drafted with 4/3 (§64: 50 rows with a Meaning), still under 4c. Seven vol. 10 rows have `#NAME?` in PCED (brief §47): draft
   them from our OCR. **The future's person**: the print writes …လတ်အံ့ for the 1st person and …လတ္တံ့ for the 3rd (brief §47);
   the rule "3rd unless marked" now says so (`drafting-prompt.md`, brief §48). Decided 26 Sep: ဂုဏ် *cualidad / virtud* (L105), လူ as layperson *laico*
   (L106). Open from vols. 15–19 (brief §48): ပယ် for physical removal (*quitar* or *abandonar*); the three stacked future
   endings (one rendering or three); ငရဲ *infierno* or ⟦=niraya⟧; ဖောက်ပြန်; အကျိုး in -attha (*beneficio* / *propósito*);
   မင်္ဂလာ, ဝဋ်, ဝါ kept Pāḷi; ငရုတ် (marica) *ají* vs pepper. Open from vols. 6–9: ခေတ် ⟦=khetta⟧; ရှုတ်ချ *denigrar* vs ကဲ့ရဲ့ *censurar*; စောဒနာ *reprender*; ဥတု as menses.
   Settled for vol. 5 on: ကုသိုလ် as merit → *mérito / meritorio*; stems
   L101–L104 (နတ် ⟦=deva⟧, ရဟန်း *monje*, ပယ် *abandonar*, ဥတု ⟦=utu⟧ / *estación*). Raised by vol. 5's agents, for the
   editor: ကံ as the Saṅgha's act or the grammatical object, and ကြိယာ as "verb" (both kept Pāḷi, flagged); ကမ္ဘာ *eón*
   or *mundo*; ဘုံ, ဘီလူး, နတ်သား, နတ်သမီး; ပယ် where it means "reject"; the future (အံ့) in 1st or 3rd person; the
   source tag ထောမ; (သျ) as in 4/2. Source: **PCED** (the editor, 26 Sep). kusala = *sano*, akusala =
   *insano* (`docs/translation/glossary.tsv`); the other batch-1 stems are not yet reviewed. Six vol. 1
   rows have no draft (ids 21, 2190, 3938, 3988, 5435, 7881); row 2767 needs its Burmese tree names. Vol. 1's Meaning boxes are filled with **drafts**: 8,144 rows in
   `docs/translation/meanings/01.jsonl`, all `drafted`. Waiting for the editor:
   - the batch 1 stems (`docs/translation/batch01-review.md`);
   - further doctrinal terms for `glossary.tsv` (no IEBH doctrinal glossary was found; the one lead,
     `~/Tipitaka/nissaya/anchor/glosario-data.json`, is grammatical and names `comun/glosario.md`
     in another repo);
   - a look at the flagged rows (`meanings/01-flags.tsv`, 816) and the kept Pāḷi terms
     (`meanings/01-terms.tsv`, 555).

   Once stems are approved, re-render the rows that use them. The next volumes follow the same path:
   `python3 tools/abhidhana_meanings.py prep NN`, draft the shards per `docs/translation/drafting-brief.md`
   (give each drafting agent its **own** scratch folder: shared helper scripts crossed shards in vol. 1),
   then `merge NN`.
2a. ~~Site redesign~~: built 26 Sep (brief §38). After the editor's push, check the live site. Browse is
   the home page; `/volumes/` and `/abbreviations/` are new; run `git rm -r site/src/labels`.
2. **The Introduction page** (brief §35) rebuilds itself from `docs/introduction/` on every push; keep the
   chapter files to the contract in `tools/abhidhana_intro.py`'s docstring. It shows drafts under a banner,
   while the About page's History waits for review (item 7c): decide whether ch. 4's names should wait too.
3. **Labels, the editor's to confirm** (`docs/labels.md` §0; `python3 tools/abhidhana_labels.py` checks
   the table after an edit): kammavācaka-kriyā for ကံဟောကြိယာ; sakkata, pākata (and ဗု၊သံ,
   ဗုဒ္ဓဘာသာသက္ကတ, "Buddhist Sanskrit", vol. 2 p. 14); (နာမ-ကြိ) nāmadhātu?; the provisional
   combinations (ပု၊ထီ) (န၊ပု) (န၊ထီ) (ပု၊တိ) (န၊တိ) (တိ၊န) and (ကာ၊ကြိ၊ဝိ), (စတုတ္ထန္တ),
   (တတိယန္တ-ဗျ), (အ-လိင်); all the Spanish meanings (drafts) and the Spanish abbreviations.
   The site's pop-ups and Labels page follow the table on the next build.
3b. **Case and number abbreviations** (ဧ, ဗ, ပ, ဒု, တ, စ, ပဉ္စ, ဆ, သ; `docs/abbreviations.md`) appear
   inside analyses and definitions; the site could explain them the same way. And the **citation
   abbreviations** (vol. 4/1 pp. 31–36, vol. 15 pp. 17–22) are the key for resolving citations
   against OSBCT: transcribe them from the images when that work starts.
4. ~~**Repo size**~~: done 29 Sep (the editor): `git gc`, 367.8 MiB packed, 0 loose (before: 59 MiB loose + 337.6 MiB packed); no
   further action until it nears ~1 GB. Was (brief §28): run `git count-objects -vH` and `git gc` (the objects are loose;
   a pack stores a re-run as deltas). If it still grows fast: stop committing `raw` (articles) and
   `body_joined` (pali), which repeat other fields (~40%), and keep them in a release tarball;
   only past ~1 GB move `articles.jsonl` / `pali.jsonl` to release assets, with the site build
   downloading them.
5. ~~Weak `ID_PAGE_FIX` candidates~~: done 25 Sep (brief §32): four 14/3 runs and vol. 10's ဒသ² applied,
   vol. 18's rejected (the index is right). (The Reader was not republished; retired 28 Sep.)
5b. **Homonyms paired one entry late, the converse of §18** (brief §32): 177 runs where an earlier
   identical headword is unplaced and a later one placed on the same page (vol. 10 p. 220: 81977–81978
   hold ဒသ³⁻⁴). Sort them with the witness joins for books 01–19 (a placed row whose body ratio
   against its own witness row is low but high against the next one's), on the image elsewhere; then
   a rule in `abhidhana_articles.py`, tested so that it moves nothing already right.
6. **Re-cut the gutters** with `tools/abhidhana_recut.py` (brief §24), natively, book by book, when
   no OCR is running: `python3 tools/abhidhana_recut.py NN --scan --workers 10`, then `--run
   --workers 10`. Then re-run articles, romanisation and the witness joins for every
   book, and compare. Vol. 24 has 15 pages with a gutter ≥ 0.54 (column recall 80.8%). **Vol. 9
   p. 823** (brief §23): move `ocr/09/pages/p0823.json` aside and re-run it before that. Afterwards
   try the `page.psm6` fallback for headwords still unlocated.
7. ~~Why is compound analysis low in vols. 23 and 14/3~~: done 25 Sep for vol. 23 (brief §33: a lost
   opening bracket; all books re-run, analysis 75.0 → 77.2%, witness agreement of the gains 97.2%).
7b. (Done 2 Jan, brief §104: 66.7%.) **14/3's analysis** (60.0%): its `+` signs are lost and its `]` read as ု/ျု/ါ. Try delimiting the
   analysis by the headword (the elements spell it out, sandhi aside), test on books 01–19 against
   the witness, and image-check a 14/3 page before keeping it.
7c. **History on the About page** (brief §34): review the romanised names in `docs/history.md` (and
   its open points: vol. 25's era year, vol. 4's compiler, vol. 14's), then change its status line to
   `<!-- site: publish -->`. The Project description and instructions still credit the Masoeyein
   board with the whole dictionary.
8. **Image-check the label disagreements** with the witness (`docs/witness-join.md` §3): a sample
   of (တိ)/(gender), (ပု)/(ပု၊န), (ကြိ)/(တိ). And (ထိန), (ထီ၊၇), (ထိ၊န) (`docs/labels.md` §7; ids
   51227, 51941, 54340; vol. 24 has (ထီ၊ ၇) 17 and (ထိ၊ န) 11 unnormalised) before mapping them.
9. ~~**Vol. 15** must be joined with 4c's supplement to it~~: done 29 Sep, v0.28.3 (brief §79, way (c) of §78). The rows stay
   under 4c; `docs/supplements.tsv` (88 anchors checked on the images) places them in their volume's alphabet on the site.
   The 22 supplement headwords the index misspells, the 4 index rows with no article of their own and 177412 are in
   `docs/index-errata.md` §3 (brief §80). The editor tests passed on the Mac against v0.28.3 (API 28/0, UI 48/0, twice; §80).
10. **Vol. 13's sixteen pages of vol. 15 headwords** (`docs/index-errata.md` §2): their real
   headwords can only come from our OCR; a later task.

Translate volume by volume only as drafts, never presented as readings. Flag uncertainty rather than guessing.

## Open questions

- **Title-page entry counts vs the index**: vol. 4/3 prints 5,163; the index has 5,007 for 4/3 itself
  and 223 for the supplements bound after it. Neither matches. Read the title page again; explain per volume.
- **The witness's labels for rows we could not read** (7,002): usable privately; not published
  until its licence is known.
- **Body text of a head placed by its superscript** starts with the debris (ာါ, ဝ်): cosmetic, not yet stripped.
- **The last 160 pages of 4a** are worn print. `pdfs-drive/` has another copy of vol. 4/1; compare a page before re-OCRing.
- **`myap` redistribution**: check Pn Daza's licence before attaching the model to the release.
- **Zenodo / DOI**: not now (the editor, 29 Sep). Wait until the licence of the OCR'd Burmese is settled or v1.0.0; then either
  archive the whole repo via a GitHub Release (`.zenodo.json`, IEBH as creator), or archive only the code and the project's own
  additions, without the OCR'd Burmese.
- (Retired 28 Sep, kept for anyone using the old artifact.) **The Reader needs `DecompressionStream`** (Safari 16.4+, Chrome 80+, Firefox 113+). Say so if someone reports a blank page.
