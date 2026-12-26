# Samuel Krauss, *Talmudische Archäologie*: German and English

A reading edition of Krauss's handbook of daily life in the time of the Mishnah and the Talmud (three volumes, Leipzig 1910-1912), with an English
translation beside the German text. Live: <https://openseforim.org/krauss-archaeologie/>. The state is on the index page.

## Sources

- German text: Igor Mendel Itkin (ed.), *Samuel Krauss – digital edition*, version 1.3.0 (2026), DOI 10.5281/zenodo.24724901, CC BY 4.0. It is compared with the
  scan piece by piece; the corrections are in `data/corrections.json`.
- Scans: Internet Archive, `talmudischearch01krau`, `…02…`, `…03…` (public domain). The image of each page: `data/images.json` (the number in the address of the viewer is one less).
- English: translated with AI models, each piece read a second time against the German and the scan.

## Files

| Path | Content |
|---|---|
| `BRIEF.md`, `AGENT-TRANSLATOR.md`, `AGENT-REVIEWER.md` | rules for a translator and a reviewer |
| `data/plan.json` | the twelve chapters and their parts, §§, words (`scripts/plan.py`) |
| `data/page-starts.json`, `data/first-pages.json`, `data/images.json` | the first words of each printed page; the first page of each section (text, notes); page -> image (all by `scripts/align_pages.py`) |
| `data/pieces/` | work files of the translators (not in git) |
| `data/entries/<slug>/de.json`, `en.json` | the finished sections |
| `data/layout.json` | the 80 pages of the site and their sections (`scripts/layout.py`); a page is published when all its sections are finished |
| `data/section-names.txt` | the English names of the 300 paragraphs |
| `docs/scans/` | page images, 820 px wide (`py -3.13 scripts/images.py 2 1-60`: volume, pages) |

## Work on a new section

1. The sections and their names are in `data/layout.json`; `py -3.13 scripts/pieces.py split 6:s006 --auto` cuts one into pieces.
2. A translator (`AGENT-TRANSLATOR.md`), then a reviewer (`AGENT-REVIEWER.md`). `py -3.13 scripts/pieces.py merge s006`.
3. `py -3.13 tests/test_build.py`; `py -3.13 scripts/build_site.py`; push (GitHub Actions publishes).

Licence: texts and translation CC BY-SA 4.0, code MIT.
