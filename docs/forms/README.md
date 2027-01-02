# Inflected forms

`dpd-forms.json.gz`: `{form: [headwords]}`, 332,135 inflected forms met in the Pāḷi texts, each with the headword(s) of this dictionary it
belongs to (*dhammesu* → *dhamma*, *bhagavatā* → *bhagavantu*, *rañño* → *rāja*). The site's search uses it (`tools/abhidhana_forms.py`).

**Source and licence.** Derived from the `lookup` table of the [Digital Pāḷi Dictionary](https://digitalpalidictionary.github.io/) (DPD),
release v0.4.20261124, by Bodhirasa Bhikkhu and contributors, licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
This file, and `data/fm/` on the site, are an adaptation under that same licence, **not** under the CC BY-SA 4.0 of the project's other additions.

**What was changed.** Only the forms whose DPD lemma is a headword here are kept. DPD's stems are matched to this dictionary's:
-ant → -antu / -a, -ar → -u, -an → -a, -in → -ī. ṃ is written ṁ. 77,414 forms had no headword here and were left out (brief §104).
