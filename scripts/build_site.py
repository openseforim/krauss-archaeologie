"""Builds docs/ from data/entries: German beside English, with the notes of the volume under the text of their page.

  py -3.13 scripts/build_site.py

The builder is the kit's (oskit.german; its docstring lists the files of data/). Here is only what is Krauss's own: the facts of the work and
his addenda at their places. The marks of the text are listed at the top of pieces.py."""
import re
import sys
from pathlib import Path

import lehnwoerter
from oskit import german
from oskit.german import plain

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
GERMAN = "Talmudische Archäologie"
ITEM = "https://archive.org/details/talmudischearch{vol:02d}krau"
ITKIN = ('Igor Mendel Itkin (ed.), <i>Samuel Krauss – digital edition</i>, version 1.3.0 (2026), '
         '<a href="https://doi.org/10.5281/zenodo.24724901">DOI 10.5281/zenodo.24724901</a>, CC BY 4.0')

MARKS = re.compile(r"<[^>]+>|\^\{\w+\}\)|\{(?:tn|ad):\w+\}|\[p\. \d+\] ?")


def put_mark(t: str, after: str, mark: str) -> str:
    """The mark directly behind the words `after` (which have no tags) in a text with tags; never inside a link."""
    at, words, i = [], "", 0
    while i < len(t):
        if m := MARKS.match(t, i):
            i = m.end()
            continue
        at.append(i)
        words += t[i]
        i += 1
    if words.count(after) != 1:
        raise SystemExit(f"addendum: {words.count(after)} times {after!r} in {words[:80]!r}")
    end = at[words.index(after) + len(after) - 1] + 1
    a, b = t.rfind("<a ", 0, end), t.rfind("</a>", 0, end)
    if a > b:
        end = t.index("</a>", end) + 4
    return t[:end] + mark + t[end:]


class Krauss(german.Reader):
    SLUG, AUTHOR, GERMAN, SHORT = "krauss-archaeologie", "Samuel Krauss", GERMAN, f"Krauss, {GERMAN}"
    ITEM, SOURCE = ITEM, ITKIN
    # names in Itkin's links that Sefaria writes in another way
    SEFARIA = [("Tosefta Kelim Bava ", "Tosefta Kelim "), ("Mishnah Pirkei Avot", "Pirkei Avot"),
               ("Mishnah Tohorot", "Mishnah Tahorot"), ("Tosefta Tohorot", "Tosefta Tahorot"), ("Tosefta Oktzin", "Tosefta Oktsin")]
    ONE_NOTE = {("v", "562"): "561", ("vi", "644b"): "644a", ("vi", "735"): "734", ("vi", "742"): "741", ("vii", "52"): "51", ("vii", "162"): "161", ("vii", "327"): "326", ("vii", "328"): "326", ("vii", "330"): "329", ("viii", "8"): "7", ("viii", "143"): "142", ("viii", "186"): "185"}
    # The digital text has a picture too many in two rows: the door without a number stands also among Figs. 8-9 (vol. I, p. 37), and the
    # wagon of vol. II, p. 336 also beside the ship of p. 341 (the print has "Fig. 60" twice).
    NOT_HERE = {(25, "ec9af4658ce5"), (216, "f8810a703638")}
    MOVED = {"s087": (60, 62, 30, 201)}  # the digital text has Fig. 24 at the end of the section: rows from, to -> before row, page
    ALT = {"ec9af4658ce5": "Double-leaf stone door"}
    ABBREVIATIONS = """The short names under which Krauss cites {n} works and periodicals, with the full titles, and the number of places. In the German text,
point at a short name to see its title; the English writes it out. Before the name of a tractate, M is the Mishnah, T the Tosefta, j the Yerushalmi and b the Bavli."""
    HOME = f"""<header class="home">
<h1>Talmudic Archaeology</h1>
<p class="title-he src" lang="de">{GERMAN}</p>
<p class="sub">Samuel Krauss · three volumes (Leipzig, 1910–1912)</p>
</header>
<article>
<p>A handbook of daily life in late antiquity as depicted in Talmudic literature (what is called “realia” today): the house, food, clothing, the
body, the family, agriculture, crafts, trade, social life, entertainment, books and school. The German text, with Krauss’s notes, stands beside an
English translation.</p>
<p>By the same author on this site: <a href="/krauss-lehnwoerter/">Greek and Latin Loanwords in the Talmud, Midrash and Targum</a>.</p>
{{about}}{{contents}}
<p class="source-attrib">Scans: Internet Archive, <a href="{ITEM.format(vol=1)}">vol. I</a>, <a href="{ITEM.format(vol=2)}">II</a>, <a href="{ITEM.format(vol=3)}">III</a>.
German text: {ITKIN}.</p>
</article>
"""

    def __init__(self, root: Path):
        super().__init__(root)
        self.dictionary = self.data(lehnwoerter.DATA.name)
        # Krauss's addenda (vol. III, pp. 359-376) at their places: data/addenda-places.json, one object for each addendum (its row in
        # s301, the segment and the English words behind which the mark comes). The numbers begin again on each page.
        self.addenda, self.add_at = {}, {}                                     # (slug, part, k) -> [(words, number)]; row of s301 -> (file, number)
        self.add_text = {}                                                     # file -> [(number, row, rows)]
        f = root / "data" / "addenda-places.json"
        places = [x for x in self.data(f.name) if "slug" in x] if f.exists() else []
        for p in self.pages:
            order = {(part, slug): i for i, (part, slug) in enumerate((q, x) for q in ("main", "notes") for x in p["slugs"])}
            mine = sorted((x for x in places if (x["part"], x["slug"]) in order), key=lambda x: (order[x["part"], x["slug"]], x["k"], x["i"]))
            for n, x in enumerate(mine, 1):
                self.addenda.setdefault((x["slug"], x["part"], x["k"]), []).append((x["after"], n))
                self.add_at.setdefault(x["i"], (p["file"], n))
                self.add_text.setdefault(p["file"], []).append((n, x["i"], [x["i"], *x.get("with", [])]))

    def add_marks(self, slug: str, part: str, k: int, t: str) -> str:
        for after, n in sorted(self.addenda.get((slug, part, k), []), reverse=True):
            t = put_mark(t, after, "{ad:%d}" % n)
        return t

    def prepare(self, p: dict, slug: str, de: dict, en: dict) -> None:
        for part in ("main", "notes"):
            for k, x in enumerate(en[part]):
                x["text"] = self.add_marks(slug, part, k, x["text"])
                if slug == "s301" and part == "main" and k in self.add_at:      # the page of the addenda: a link to the passage
                    to, m = self.add_at[k]
                    x["text"] += "{to:%s:%d:%d}" % (to[:-5], m, k)
        if slug in self.MOVED:
            i, j, to, page = self.MOVED[slug]
            for x in (de["main"], en["main"]):
                x[i:j] = [{**r, "page": page} for r in x[i:j]]
                x[:] = x[:to] + x[i:j] + x[to:i] + x[j:]

    def convert(self, t: str, lang: str, vol: int, before: str = "", second=None) -> str:
        """The English also gets a link from each citation of Krauss's dictionary to its entry on this site."""
        t = super().convert(t, lang, vol, before, second)
        return lehnwoerter.link(t, self.dictionary) if lang == "en" else t

    def own_marks(self, t: str) -> str:
        return re.sub(r"\{ad:(\w+)\}", r'<sup class="tn ad" id="adr-\1"><a href="#ad-\1" title="Krauss’s addendum">+\1</a></sup>', t)

    def after_notes(self, p: dict) -> str:
        """The addenda to this page, in English, under the notes."""
        file = p["file"]
        if file not in self.add_text:
            return ""
        en = self.data("entries/s301/en.json")["main"]
        out = []
        for n, i, rows in self.add_text[file]:
            t = " ".join(re.sub(r"\{tn:\w+\}", "", en[j]["text"]) for j in rows)
            out.append(f'<li id="ad-{n}"><span class="tn-lbl">+{n}.</span> {self.convert(t, "en", 3)} '
                       f'<a class="adsrc" href="addenda.html#add{i}">vol. III, p. {en[i]["page"]}</a> '
                       f'<a class="fnup" href="#adr-{n}" aria-label="Back to the text">↩</a></li>\n')
        return ('<section class="trans-notes addenda"><h2 class="fnhead">Krauss’s addenda</h2>\n<ol class="tn-list">\n' + "".join(out) + "</ol></section>\n")

    def finish(self, rows: list) -> list:
        return [re.sub(r"\{to:([\w-]+):(\d+):(\d+)\}", r' <a class="adto" id="add\3" href="\1.html#adr-\2">→ to the passage</a>', x) for x in rows]

    def where(self, p: dict, about: str) -> str:
        return super().where(p, about) if p["chapter"]["n"] else "Volume III"

    def work(self) -> dict:
        first = self.pages[0]
        return {
            "schema": 1, "slug": self.SLUG, "order": 72, "kind": "translation", "source_lang": "de",
            "title": f"Samuel Krauss, *{GERMAN}*", "short_title": f"*{GERMAN}*", "author": "Samuel Krauss (1866–1948)",
            "status_label": self.status("Complete · three volumes"),
            "start": first["file"], "start_label": first["en"],
            "summary": "Krauss's handbook of daily life in the time of the Mishnah and the Talmud (Leipzig, 1910–1912): house, food, clothing, family, "
                       "agriculture, crafts, trade, social life, books and school. The German text with its notes beside an English translation.",
            "base_edition": {"label": "Leipzig 1910–1912, three volumes; scan: Internet Archive", "scan_url": ITEM.format(vol=1), "scan_rights": {"name": "public domain"}},
            "method": "German text from Igor Mendel Itkin (ed.), Samuel Krauss – digital edition (version 1.3.0, 2026, DOI 10.5281/zenodo.24724901, CC BY 4.0), "
                      "compared with the scan and corrected; English translation with AI models.",
            "cite": f"Samuel Krauss, *{GERMAN}*, German text with English translation, ed. Ezra Brand. Open Seforim",
            "url": f"https://openseforim.org/{self.SLUG}/", "repo": f"https://github.com/openseforim/{self.SLUG}", "doi": "10.5281/zenodo.25715878",
            "licence": {"name": "CC BY-SA 4.0 (texts and translations); code: MIT", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}


if __name__ == "__main__":
    Krauss(ROOT).main()
