"""Builds docs/ from data/entries: German beside English, row by row, with the notes of the volume under the text of their page.

  py -3.13 scripts/build_site.py

data/pages.json says which finished sections (data/entries/<slug>) make one page of the site; data/plan.json is the whole work.
A row of the page is a run of sentences of one paragraph (at least ROW words); each sentence keeps its partner in the other language
(the Display option "Sentences"). The marks of the text are listed at the top of pieces.py."""
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from types import SimpleNamespace

from oskit import cite, oslib, toc, translit

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SLUG = "krauss-archaeologie"
GERMAN = "Talmudische Archäologie"
ROW = 60
ITEM = "https://archive.org/details/talmudischearch{vol:02d}krau"
NOTES_FROM = {1: 268}                     # volume -> the first page of its notes
OFFSET = {1: 19}                          # volume -> number in the address of archive.org's viewer minus the printed page (the image file: + 20)
ITKIN = ('Igor Mendel Itkin (ed.), <i>Samuel Krauss – digital edition</i>, version 1.3.0 (2026), '
         '<a href="https://doi.org/10.5281/zenodo.24724901">DOI 10.5281/zenodo.24724901</a>, CC BY 4.0')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Syriac&family=Noto+Naskh+Arabic&display=swap">\n')
HEB = re.compile(r"[\u0590-\u05ff][\u0590-\u05ff'׳״]*(?:(?: \.)* [\u05d0-\u05ff][\u0590-\u05ff'׳״]*)*")
PAGE = re.compile(r"\[p\. (\d+)\]\s*")
CALL = re.compile(r"\^\{(\w+)\}\)")
GREEK = "\u0300-\u03ff\u1f00-\u1fff"
LETTER_ALONE = re.compile(rf"(?<![\w{GREEK}\[])(?<![{GREEK}] )(?<!\d, )([α-ωΑ-Ω])(?![\w{GREEK})\]]| [{GREEK}])")
# names in Itkin's links that Sefaria writes in another way
SEFARIA = [("Tosefta Kelim Bava ", "Tosefta Kelim "), ("Mishnah Pirkei Avot", "Pirkei Avot"),
           ("Mishnah Tohorot", "Mishnah Tahorot"), ("Tosefta Tohorot", "Tosefta Tahorot"), ("Tosefta Oktzin", "Tosefta Oktsin")]
USED: set[int] = set()


def data(name: str):
    return json.loads((ROOT / "data" / name).read_text("utf-8"))


def on_text(page: str, fn) -> str:
    """fn on the text between the tags."""
    return "".join(x if x.startswith("<") else fn(x) for x in re.split(r"(<[^>]+>)", page))


def sefaria(address: str) -> str:
    for a, b in SEFARIA:
        address = address.replace(a, b)
    return "https://www.sefaria.org/" + re.sub(r"\s(\d+[ab]?)", r".\1", html.unescape(address)).replace(":", ".").replace(" ", "_") + "?lang=bi"


def scan(vol: int, page: int) -> str:
    USED.add(page)
    label = f"{'Notes' if page >= NOTES_FROM[vol] else 'Vol.'} {'I' * vol}, p. {page}"
    return (f'<a class="scanlink" href="{ITEM.format(vol=vol)}/page/n{page + OFFSET[vol]}/mode/1up" data-scan-img="scans/v{vol}-p{page:03d}.jpg" '
            f'data-scan-label="{label}" title="Scan of {label}">p.&nbsp;{page}</a>')


def foreign(t: str) -> str:
    """Hebrew in its direction; Greek, Syriac and Arabic with their transliteration, a single Greek letter too."""
    t = on_text(t, lambda s: HEB.sub(lambda m: f'<bdi class="heb" lang="he" dir="rtl">{m.group(0)}</bdi>', s))

    def one(m) -> str:
        x = translit.GREEK[m[1].lower()]
        return f'<span class="nl" data-tr="{x.capitalize() if m[1].isupper() else x}" tabindex="-1">{m[1]}</span>'
    return "".join(x if x.startswith("<") else LETTER_ALONE.sub(one, x)
                   for x in re.split(r'(<span class="nl"[^>]*>.*?</span>|<[^>]+>)', translit.mark_html(t), flags=re.S))


def convert(t: str, lang: str, vol: int, before: str = "") -> str:
    """The marks of the pieces -> HTML. `before`: the words that come before in the same paragraph (for a bare "ch. 3:2")."""
    t = re.sub(r"&(?!\w+;|#)", "&amp;", t)
    t = re.sub(r'<a r="([^"]*)">(.*?)</a>', lambda m: m[2] if m[1].startswith("plain:") else
               f'<a class="ref sef" href="{html.escape(sefaria(m[1]))}">{m[2]}</a>', t)
    t = re.sub(r'<abbr t="([^"]*)">', r'<abbr title="\1">', t)
    t = CALL.sub(lambda m: f'<a class="fn" href="#{lang}-n{m[1]}" id="{lang}-r{m[1]}">{m[1]}</a>', t)
    t = re.sub(r"<sup>(\w+)</sup>", rf'<a class="fn" href="#{lang}-n\1">\1</a>', t)
    if lang == "en":
        t = re.sub(r"\{tn:(\w+)\}", r'<sup class="tn" id="tnr-\1"><a href="#tn-\1">\1</a></sup>', cite.link(t, before))
        t = foreign(t)
        return PAGE.sub("", t)
    t = foreign(t)
    # the original has no transliteration (owner, 26-Dec-2026): only the marks of script and direction stay
    t = re.sub(r'<span class="nl"[^>]*>(.*?)</span>', r"\1", t, flags=re.S)
    return PAGE.sub(lambda m: scan(vol, int(m[1])) + " ", t)


def plain(t: str) -> str:
    return re.sub(r"<[^>]+>|\^\{\w+\}\)|\{tn:\w+\}|\[p\. \d+\]", "", t)


class Check(HTMLParser):
    """Every tag closed in order; ids unique; links inside the page have a target."""

    def __init__(self):
        super().__init__()
        self.open, self.ids, self.to, self.bad = [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in {"meta", "link", "br", "input", "img", "hr"}:
            self.open.append(tag)
        self.ids += [a["id"]] if "id" in a else []
        if a.get("href", "").startswith("#"):
            self.to.append(a["href"][1:])

    def handle_endtag(self, tag):
        if not self.open or self.open.pop() != tag:
            self.bad.append(f"</{tag}> at {self.getpos()}")


def write(name: str, head: str, body: str) -> None:
    page = oslib.HEAD_OWN_CSS.format(title=html.escape(head))
    page = page.replace("<script src", FONTS + f"<style>\n{translit.CSS}</style>\n<script src", 1) + body + "</body>\n</html>\n"
    c = Check()
    c.feed(page)
    faults = [f"open {c.open}"] * bool(c.open) + c.bad[:5] + [f"id {i} twice" for i in {i for i in c.ids if c.ids.count(i) > 1}]
    faults += [f"no target #{i}" for i in c.to if i not in c.ids]
    faults += re.findall(r"\^\{\w+\}|\{tn:\w*|\[p\. \d+\]|<a r=|<abbr t=", page)[:5]
    if faults:
        raise SystemExit(f"{name}: {faults}")
    (DOCS / name).write_text(page, "utf-8", newline="\n")


class Reader:
    def __init__(self):
        self.plan = data("plan.json")
        self.parts = {p["key"]: {**p, "chapter": c} for c in self.plan for p in c["parts"]}
        self.pages = data("pages.json")               # [{"key": "i-a", "sections": ["s001", ...]}]
        self.words = sum(p["words"] for p in self.parts.values())
        for p in self.pages:
            p |= {k: v for k, v in self.parts[p["key"]].items() if k not in p}
            p["file"] = p["key"] + ".html"

    def label(self, p: dict) -> str:
        return " ".join(filter(None, [p["chapter"]["n"], p["letter"]]))

    def build(self, p: dict) -> None:
        vol, rows, notes, trans, toc_line, n, shown = p["chapter"]["vol"], [], [], [], [], 0, 0

        def row(cls, name, left, right):
            nonlocal n
            n += 1
            return (f'<div class="row{cls}" id="u{n}" data-label="{name}"><a class="ln" href="#u{n}">{n}</a>'
                    f'<p class="he src" lang="de" dir="ltr">{left}</p><p class="en" lang="en">{right}</p></div>\n')
        for slug in p["sections"]:
            de, en = (json.loads((ROOT / "data" / "entries" / slug / f"{x}.json").read_text("utf-8")) for x in ("de", "en"))
            names = {t["id"]: oslib_letters(len(trans) + i) for i, t in enumerate(en["trans_notes"], 1)}
            again = lambda t: re.sub(r"\{tn:(\w+)\}", lambda m: "{tn:%s}" % names[m[1]], t)          # noqa: E731
            trans += [{"id": names[t["id"]], "text": t["text"]} for t in en["trans_notes"]]
            group: list = []

            def flush():
                nonlocal shown
                if not group:
                    return
                a, b, before = [], [], ""
                for k, (x, y) in enumerate(group, 1):
                    mark = ""
                    if k == 1 and x["page"] > shown:
                        mark, shown = scan(vol, x["page"]) + " ", x["page"]
                    a.append(f'<span class="s" data-s="{k}">{mark}{convert(x["text"], "de", vol)}</span>')
                    b.append(f'<span class="s" data-s="{k}">{convert(again(y["text"]), "en", vol, before)}</span>')
                    before += plain(y["text"]) + " "
                    shown = max([shown, *map(int, PAGE.findall(x["text"]))])
                first = group[0][0]
                m = re.match(r"<b>(\d+)\.</b>", first["text"])
                if m:                                                  # a numbered paragraph begins: its anchor, and a link in the head
                    title = re.search(r"<b>(?!\d+\.</b>)(.*?)</b>", group[0][1]["text"])
                    name = re.sub(r"\[[^]]*\]", "", plain(title[1])).strip(" .") if title else ""
                    rows.append(f'<a class="anc" id="s{m[1]}" aria-hidden="true"></a>')
                    toc_line.append(f'<a href="#s{m[1]}">§ {m[1]} {name[:1].upper() + name[1:]}</a>')
                kind = " head" if first["type"] == "heading" else " segd" if len(group) > 1 else ""
                rows.append(row(kind + (" par" if first is firsts.get(first["para"]) else ""), f"§ {first['sec']}, p. {first['page']}", " ".join(a), " ".join(b)))
                group.clear()
            firsts = {}
            for x, y in zip(de["main"], en["main"]):
                new = x["para"] not in firsts
                firsts.setdefault(x["para"], x)
                if new or sum(len(plain(g[0]["text"]).split()) for g in group) >= ROW:
                    flush()
                group.append((x, y))
            flush()
            for x, y in zip(de["notes"], en["notes"]):
                k = CALL.fullmatch(x["marker"])[1]
                notes.append((k, x["page"], x["text"], again(y["text"])))
        n_text, shown, note_rows = n, 0, []
        top = data("notes-head.json").get(p["key"])           # a footnote of the print on the notes themselves
        if top:
            shown = top["page"]
            note_rows.append(row(" fnrow", f"p. {shown}", scan(vol, shown) + " " + convert(top["de"], "de", vol), convert(top["en"], "en", vol)))
        for k, page, a, b in notes:
            mark = scan(vol, page) + " " if page > shown else ""
            shown = max([page, shown, *map(int, PAGE.findall(a))])
            back = '<a class="fnback" href="#{0}-r{1}" id="{0}-n{1}" title="Back to the text">{1}</a> '
            up = ' <a class="fnup" href="#{0}-r{1}" title="Back to the text" aria-label="Back to the text at note {1}">↩</a>'
            note_rows.append(row(" fnrow", f"note {k}, p. {page}", back.format("de", k) + mark + convert(a, "de", vol) + up.format("de", k), back.format("en", k) + convert(b, "en", vol) + up.format("en", k)))
        tn = "".join(f'<li id="tn-{t["id"]}"><span class="tn-lbl">{t["id"]}.</span> {foreign(cite.link(t["text"]))} '
                     f'<a class="fnup" href="#tnr-{t["id"]}" aria-label="Back to the text">↩</a></li>\n' for t in trans)
        tn = f'<section class="trans-notes"><h2 class="fnhead">Translator’s notes</h2>\n<ol class="tn-list">\n{tn}</ol></section>\n' if tn else ""
        pp = [int(x) for x in re.findall(r'data-scan-label="Vol\. I+, p\. (\d+)"', "".join(rows))]
        np = [int(x) for x in re.findall(r'data-scan-label="Notes I+, p\. (\d+)"', "".join(note_rows))]
        pager = oslib.pager([q["key"] for q in self.pages], p["key"], lambda k: k + ".html", lambda k: self.label(self.parts[k]))
        c = p["chapter"]
        write(p["file"], f'{p["en"]} — Krauss, {GERMAN}', f"""<header class="chapter">
<nav class="crumb" aria-label="Chapters"><span><a href="index.html">All chapters</a> · {self.label(p)}</span>{pager}</nav>
<h1>{p["en"]}</h1>
<p class="title-he src" lang="de">{p["de"]}</p>
<p class="sub">Chapter {c["n"]}, {c["en"]} · §§ {p["from"]}–{p["to"]}</p>
</header>
<main class="prose arch">
<p class="contents">{" · ".join(toc_line)}</p>
<p class="scans-top">Scan: {scan(vol, min(pp))} – {scan(vol, max(pp))} · notes {scan(vol, min(np))} – {scan(vol, max(np))}</p>
<div class="blk">
{"".join(rows)}</div>
<h2 class="fnhead" id="notes">Notes</h2>
<div class="blk notes-blk">
{"".join(note_rows)}</div>
{tn}<p class="source-attrib">German text: {ITKIN}. Scan: <a href="{ITEM.format(vol=vol)}">Internet Archive</a>. English: Open Seforim, CC BY-SA 4.0.</p>
</main>
<footer><nav class="crumb foot" aria-label="Chapters"><span><a href="index.html">All chapters</a></span>{pager}</nav></footer>
""")
        links = {x: len(re.findall(r'class="ref', "".join(re.findall(rf'<p class="{x}.*?</p>', "".join(rows + note_rows), re.S)))) for x in ("he src", "en")}
        print(f"{p['file']}: {n_text} rows, {len(notes)} notes, {len(trans)} translator's notes; links: German {links['he src']}, English {links['en']}")

    def percent(self) -> int:
        return max(1, round(100 * sum(p["words"] for p in self.pages) / self.words))

    def index(self) -> None:
        ready, groups = {p["key"] for p in self.pages}, []
        for c in self.plan:
            items = [{"href": p["key"] + ".html" if p["key"] in ready else "", "n": p["letter"] or c["n"],
                      "title": f'{p["en"]} <span class="cnt">{"§§ %d–%d" % (p["from"], p["to"]) if p["to"] > p["from"] else ""}</span>'} for p in c["parts"]]
            groups.append({"title": f'{c["n"]}. {c["en"]}' if c["n"] else c["en"], "desc": c["de"], "open": any(p["key"] in ready for p in c["parts"]),
                           "sections": [{"items": items}]})
        note = f"{len(ready)} of {len(self.parts)} parts {'is' if len(ready) == 1 else 'are'} translated. About {self.percent()}% of the work is done, counted in words."
        contents = re.sub(r'<a href="">(.*?)</a>', r'<span class="todo">\1</span>', toc.render(groups, note=note))
        write("index.html", f"Samuel Krauss, {GERMAN}: German and English", f"""<header class="home">
<h1>Talmudic Archaeology</h1>
<p class="title-he src" lang="de">{GERMAN}</p>
<p class="sub">Samuel Krauss · three volumes (Leipzig, 1910–1912)</p>
</header>
<article>
<p>A handbook of daily life in late antiquity as depicted in Talmudic literature (what is called “realia” today): the house, food, clothing, the
body, the family, agriculture, crafts, trade, social life, entertainment, books and school. The German text, with Krauss’s notes, stands beside an
English translation.</p>
<p>By the same author on this site: <a href="/krauss-lehnwoerter/">Greek and Latin Loanwords in the Talmud, Midrash and Targum</a>.</p>
{contents}
<p class="source-attrib">Scans: Internet Archive, <a href="{ITEM.format(vol=1)}">vol. I</a>, <a href="{ITEM.format(vol=2)}">II</a>, <a href="{ITEM.format(vol=3)}">III</a>.
German text: {ITKIN}.</p>
</article>
""")

    def work(self) -> None:
        first = self.pages[0]
        done = len(self.pages) == len(self.parts)
        oslib.work_json(DOCS, {
            "schema": 1, "slug": SLUG, "order": 72, "kind": "translation", "source_lang": "de",
            "title": f"Samuel Krauss, *{GERMAN}*", "short_title": f"*{GERMAN}*", "author": "Samuel Krauss (1866–1948)",
            "status_label": "Complete · three volumes" if done else f"In progress · {len(self.pages)} of {len(self.parts)} parts",
            "start": first["file"], "start_label": first["en"],
            "summary": "Krauss's handbook of daily life in the time of the Mishnah and the Talmud (Leipzig, 1910–1912): house, food, clothing, family, "
                       "agriculture, crafts, trade, social life, books and school. The German text with its notes beside an English translation.",
            "base_edition": {"label": "Leipzig 1910–1912, three volumes; scan: Internet Archive", "scan_url": ITEM.format(vol=1), "scan_rights": {"name": "public domain"}},
            "method": "German text from Igor Mendel Itkin (ed.), Samuel Krauss – digital edition (version 1.3.0, 2026, DOI 10.5281/zenodo.24724901, CC BY 4.0), "
                      "compared with the scan and corrected; English translation with AI models.",
            "cite": f"Samuel Krauss, *{GERMAN}*, German text with English translation, ed. Ezra Brand. Open Seforim",
            "url": f"https://openseforim.org/{SLUG}/", "repo": f"https://github.com/openseforim/{SLUG}",
            "licence": {"name": "CC BY-SA 4.0 (texts and translations); code: MIT", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}})


def oslib_letters(n: int) -> str:
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(97 + r) + s
    return s


def main() -> None:
    r = Reader()
    for p in r.pages:
        r.build(p)
    r.index()
    oslib.background_page(ROOT, DOCS, SimpleNamespace(SHORT=f"Krauss, {GERMAN}", SRC_NAME="German", TITLE_HE=GERMAN))
    r.work()
    lost = [n for n in sorted(USED) if not (DOCS / "scans" / f"v1-p{n:03d}.jpg").exists()]
    if lost:
        raise SystemExit(f"no scan image in docs/scans for pp. {lost}")
    print(f"{len(r.pages)} of {len(r.parts)} parts, {r.percent()}% of the words; English references without a link: {len(cite.SKIPPED)} {cite.SKIPPED[:12]}")
    oslib.postbuild(SLUG, DOCS)


if __name__ == "__main__":
    main()
