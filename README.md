# Samuel Krauss, *Talmudische Archäologie*: German and English

A reading edition of Krauss's handbook of daily life in the time of the Mishnah and the Talmud (three volumes, Leipzig 1910-1912), with an English
translation beside the German text. Live: <https://openseforim.org/krauss-archaeologie/>. The state is on the index page (`data/pages.json`).

## Sources

- German text: Igor Mendel Itkin (ed.), *Samuel Krauss – digital edition*, version 1.3.0 (2026), DOI 10.5281/zenodo.24724901, CC BY 4.0. It is compared with the
  scan piece by piece; the corrections are in `data/corrections.json`.
- Scans: Internet Archive, `talmudischearch01krau`, `…02…`, `…03…` (public domain). Volume I: image file = printed page + 20, address in the viewer = printed page + 19.
- English: translated with AI models, each piece read a second time against the German and the scan.

## Files

| Path | Content |
|---|---|
| `BRIEF.md` | rules for a translator and a reviewer |
| `data/plan.json` | the twelve chapters and their parts, §§, words (`scripts/plan.py`) |
| `data/page-starts.json`, `data/first-pages.json` | the first words of each printed page; the first page of each section (text, notes) |
| `data/pieces/` | work files of the translators (not in git) |
| `data/entries/<slug>/de.json`, `en.json` | the finished sections |
| `data/pages.json` | which sections make one page of the site |
| `docs/scans/` | page images, 900 px wide (`py -3.13 -I -m oskit.scans <zip> docs/scans --pages 1-8 --offset 21 --name "v1-p{page:03}.jpg"`) |

## Work on a new section

1. Page starts: add the first words of each printed page to `data/page-starts.json` (text and notes), the first pages to `data/first-pages.json`; make the scans.
2. `py -3.13 scripts/pieces.py plan 6-8`, then `split 6-8:s006 --auto`.
3. A translator, then a reviewer, by `BRIEF.md`. `py -3.13 scripts/pieces.py check s006.1`, `merge s006`.
4. Add the slug to `data/pages.json`; `py -3.13 tests/test_build.py`; `py -3.13 scripts/build_site.py`; push (GitHub Actions publishes).

Licence: texts and translation CC BY-SA 4.0, code MIT.
