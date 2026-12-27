"""Builds docs/ from data/entries: German beside English, row by row, with the notes of the volume under the text of their page.

  py -3.13 scripts/build_site.py

data/layout.json says which sections (data/entries/<slug>) make one page of the site: a page is made when all of its sections are finished;
data/plan.json has the chapters and their parts, data/section-names.txt the English names of the numbered paragraphs.
A row of the page is a run of sentences of one paragraph (at least ROW words); each sentence keeps its partner in the other language
(the Display option "Sentences"). The marks of the text are listed at the top of pieces.py."""
import html
import json
import re
import sys
from collections import Counter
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
ITKIN = ('Igor Mendel Itkin (ed.), <i>Samuel Krauss – digital edition</i>, version 1.3.0 (2026), '
         '<a href="https://doi.org/10.5281/zenodo.24724901">DOI 10.5281/zenodo.24724901</a>, CC BY 4.0')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Syriac&family=Noto+Naskh+Arabic&display=swap">\n')
HEB = re.compile(r"[\u0590-\u05ff](?:[\u0590-\u05ff'׳״]|\"(?=[\u05d0-\u05ea]))*(?:(?: \.)* [\u05d0-\u05ff](?:[\u0590-\u05ff'׳״]|\"(?=[\u05d0-\u05ea]))*)*")        # a straight " inside a word too: רד"ל
PAGE = re.compile(r"\[p\. (\d+)\]\s*")
CALL = re.compile(r"\^\{(\w+)\}\)")
GREEK = "\u0300-\u03ff\u1f00-\u1fff"
LETTER_ALONE = re.compile(rf"(?<![\w{GREEK}\[])(?<![{GREEK}] )(?<!\d, )([α-ωΑ-Ω])(?![\w{GREEK})\]]| [{GREEK}])")
# names in Itkin's links that Sefaria writes in another way
SEFARIA = [("Tosefta Kelim Bava ", "Tosefta Kelim "), ("Mishnah Pirkei Avot", "Pirkei Avot"),
           ("Mishnah Tohorot", "Mishnah Tahorot"), ("Tosefta Tohorot", "Tosefta Tahorot"), ("Tosefta Oktzin", "Tosefta Oktsin")]
USED: set[tuple[int, int]] = set()
FIGURE = re.compile(r'<img src="figures/([^"]+)" alt="([^"]*)">')


def data(name: str):
    return json.loads((ROOT / "data" / name).read_text("utf-8"))


NAMES = dict(x.split(" ", 1) for x in (ROOT / "data/section-names.txt").read_text("utf-8").splitlines())
IMAGE = data("images.json")                   # volume -> printed page -> image file, from 0; archive.org's viewer counts one less
# The digital text has a picture too many in two rows: the door without a number stands also among Figs. 8-9 (vol. I, p. 37), and the
# wagon of vol. II, p. 336 also beside the ship of p. 341 (the print has "Fig. 60" twice).
NOT_HERE = {(25, "ec9af4658ce5"), (216, "f8810a703638")}
MOVED = {"s087": (60, 62, 30, 201)}  # the digital text has Fig. 24 at the end of the section: rows from, to -> before row, page
ALT = {"ec9af4658ce5": "Double-leaf stone door"}
NOTES = {(x["vol"], x["page"]) for x in data("page-starts.json") if x["in"] == "notes"}


def on_text(page: str, fn) -> str:
    """fn on the text between the tags."""
    return "".join(x if x.startswith("<") else fn(x) for x in re.split(r"(<[^>]+>)", page))


def sefaria(address: str) -> str:
    for a, b in SEFARIA:
        address = address.replace(a, b)
    return "https://www.sefaria.org/" + re.sub(r"\s(\d+[ab]?)", r".\1", html.unescape(address)).replace(":", ".").replace(" ", "_") + "?lang=bi"


def scan(vol: int, page: int) -> str:
    USED.add((vol, page))
    label = f"{'Notes' if (vol, page) in NOTES else 'Vol.'} {'I' * vol}, p. {page}"
    return (f'<a class="scanlink" href="{ITEM.format(vol=vol)}/page/n{IMAGE[str(vol)][str(page)] - 1}/mode/1up" data-scan-img="scans/v{vol}-p{page:03d}.jpg" '
            f'data-scan-label="{label}" title="Scan of {label}">p.&nbsp;{page}</a>')


def foreign(t: str) -> str:
    """Hebrew in its direction; Greek, Syriac and Arabic with their transliteration, a single Greek letter too."""
    t = on_text(t, lambda s: HEB.sub(lambda m: f'<bdi class="heb" lang="he" dir="rtl">{m.group(0)}</bdi>', s))

    def one(m) -> str:
        x = translit.GREEK[m[1].lower()]
        return f'<span class="nl" data-tr="{x.capitalize() if m[1].isupper() else x}" tabindex="-1">{m[1]}</span>'
    return "".join(x if x.startswith("<") else LETTER_ALONE.sub(one, x)
                   for x in re.split(r'(<span class="nl"[^>]*>.*?</span>|<[^>]+>)', translit.mark_html(t), flags=re.S))


ONE_NOTE = {("v", "562"): "561", ("vi", "644b"): "644a", ("vi", "735"): "734", ("vi", "742"): "741", ("vii", "52"): "51", ("vii", "162"): "161", ("vii", "327"): "326", ("vii", "328"): "326", ("vii", "330"): "329", ("viii", "8"): "7", ("viii", "143"): "142", ("viii", "186"): "185"}      # (chapter, call) -> the note that the print gives for both numbers ("561. 562.")


def convert(t: str, lang: str, vol: int, before: str = "", second=None) -> str:
    """The marks of the pieces -> HTML. `before`: the words that come before in the same paragraph (for a bare "ch. 3:2").
    `second(note)`: the page with a note that is called a second time ("" for the same page, None: not on the site yet) and the number of that note."""
    def again(m) -> str:
        page, of = second(m[1]) if second else ("", m[1])
        return f'<sup class="fn2">{m[1]}</sup>' if page is None else f'<a class="fn" href="{page}#{lang}-n{of}">{m[1]}</a>'
    t = re.sub(r"&(?!\w+;|#)", "&amp;", t)
    t = re.sub(r'(<a r="[^"]*">[^<\[]*)(\[p\. \d+\]) ?', r"\2 \1", t)       # a page that ends inside a reference: its mark before the link
    t = re.sub(r'<a r="([^"]*)">(.*?)</a>', lambda m: m[2] if m[1].startswith("plain:") else
               f'<a class="ref sef" href="{html.escape(sefaria(m[1]))}">{m[2]}</a>', t)
    t = re.sub(r'<abbr t="([^"]*)">', r'<abbr title="\1">', t)
    t = CALL.sub(lambda m: f'<a class="fn" href="#{lang}-n{m[1]}" id="{lang}-r{m[1]}">{m[1]}</a>', t)
    t = re.sub(r"<sup>(\w+)</sup>", again, t)
    if lang == "en":
        t = re.sub(r"\{tn:(\w+)\}", r'<sup class="tn" id="tnr-\1"><a href="#tn-\1">\1</a></sup>', cite.link(t, before))
        t = re.sub(r"\{ad:(\w+)\}", r'<sup class="tn ad" id="adr-\1"><a href="#ad-\1" title="Krauss’s addendum">+\1</a></sup>', t)
        t = foreign(t)
        return PAGE.sub("", t)
    t = foreign(t)
    # the original has no transliteration (owner, 26-Dec-2026): only the marks of script and direction stay
    t = re.sub(r'<span class="nl"[^>]*>(.*?)</span>', r"\1", t, flags=re.S)
    return PAGE.sub(lambda m: scan(vol, int(m[1])) + " ", t)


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


def plain(t: str) -> str:
    return re.sub(r"<[^>]+>|\^\{\w+\}\)|\{(?:tn|ad):\w+\}|\[p\. \d+\]", "", t)


def plates() -> dict:
    """{the first picture of a page that has only pictures: that page}: no text begins there, so the picture carries the page number."""
    text = {(x["vol"], x["page"]) for x in data("page-starts.json")}
    out, seen = {}, set()
    for f in sorted(data("figures.json"), key=lambda f: (f["volume"], f["found_page"], f["index"])):
        k = (f["volume"], f["found_page"])
        if k not in text and k not in seen and k[1] > min(q for v, q in text if v == k[0]):
            seen.add(k)
            out[f["hash"]] = k
    return out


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
    faults += re.findall(r"\^\{\w+\}|\{(?:tn|ad):\w*|\[p\. \d+\]|<a r=|<abbr t=", page)[:5]
    if faults:
        raise SystemExit(f"{name}: {faults}")
    (DOCS / name).write_text(page, "utf-8", newline="\n")


class Reader:
    def __init__(self):
        self.plan = data("plan.json")
        self.parts = {p["key"]: {**p, "chapter": c} for c in self.plan for p in c["parts"]}
        self.layout, self.no_figure, self.plates = data("layout.json"), [], plates()
        for p in self.layout:
            p |= {k: v for k, v in self.parts[p["key"]].items() if k not in p}
            p["name"], p["file"], p["slugs"] = p["file"], p["file"] + ".html", [s[0] for s in p["sections"]]
            p["words"] = sum(s[2] for s in p["sections"])
            p["done"] = all((ROOT / "data/entries" / s / "en.json").exists() for s in p["slugs"])
        self.words = sum(p["words"] for p in self.layout)
        self.pages = [p for p in self.layout if p["done"]]
        self.note_page: dict[tuple[str, str], str] = {}                        # (chapter, note) -> file
        for p in self.pages:
            for slug in p["slugs"]:
                for x in json.loads((ROOT / "data/entries" / slug / "de.json").read_text("utf-8"))["notes"]:
                    self.note_page[p["chapter"]["n"], CALL.fullmatch(x["marker"])[1]] = p["file"]

        # Krauss's addenda (vol. III, pp. 359-376) at their places: data/addenda-places.json, one object for each addendum (its row in
        # s301, the segment and the English words behind which the mark comes). The numbers begin again on each page.
        self.addenda, self.add_at = {}, {}                                     # (slug, part, k) -> [(words, number)]; row of s301 -> (file, number)
        self.add_text = {}                                                     # file -> [(number, row, rows)]
        f = ROOT / "data" / "addenda-places.json"
        places = [x for x in json.loads(f.read_text("utf-8")) if "slug" in x] if f.exists() else []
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

    def add_section(self, file: str) -> str:
        """The addenda to this page, in English, under the notes."""
        if file not in self.add_text:
            return ""
        en = json.loads((ROOT / "data/entries/s301/en.json").read_text("utf-8"))["main"]
        out = []
        for n, i, rows in self.add_text[file]:
            t = " ".join(re.sub(r"\{tn:\w+\}", "", en[j]["text"]) for j in rows)
            out.append(f'<li id="ad-{n}"><span class="tn-lbl">+{n}.</span> {convert(t, "en", 3)} '
                       f'<a class="adsrc" href="addenda.html#add{i}">vol. III, p. {en[i]["page"]}</a> '
                       f'<a class="fnup" href="#adr-{n}" aria-label="Back to the text">↩</a></li>\n')
        return ('<section class="trans-notes addenda"><h2 class="fnhead">Krauss’s addenda</h2>\n<ol class="tn-list">\n' + "".join(out) + "</ol></section>\n")

    def label(self, p: dict) -> str:
        return " ".join(filter(None, [p["chapter"]["n"], p["letter"], str(p["sub"] or "")])) or p["en"]

    def names(self, p: dict) -> str:
        """The first and the last § of a page, by name."""
        a, b = NAMES[str(p["from"])], NAMES[str(p["to"])]
        return a if a == b else f"{a} – {b[0].lower() + b[1:] if b.split()[0] in ('The', 'A') else b}"

    def build(self, p: dict) -> None:
        def second(n):
            n = ONE_NOTE.get((p["file"].split("-")[0], n), n)
            page = self.note_page.get((p["chapter"]["n"], n))
            return "" if page == p["file"] else page, n

        def conv(text, lang, volume, before=""):
            return convert(text, lang, volume, before, second)
        vol, rows, notes, trans, toc_line, n, shown = p["chapter"]["vol"], [], [], [], [], 0, 0

        def row(cls, name, left, right):
            nonlocal n
            n += 1
            return (f'<div class="row{cls}" id="u{n}" data-label="{name}"><a class="ln" href="#u{n}">{n}</a>'
                    f'<p class="he src" lang="de" dir="ltr">{left}</p><p class="en" lang="en">{right}</p></div>\n')
        for slug in p["slugs"]:
            de, en = (json.loads((ROOT / "data" / "entries" / slug / f"{x}.json").read_text("utf-8")) for x in ("de", "en"))
            for part in ("main", "notes"):
                for k, x in enumerate(en[part]):
                    x["text"] = self.add_marks(slug, part, k, x["text"])
                    if slug == "s301" and part == "main" and k in self.add_at:      # the page of the addenda: a link to the passage
                        to, m = self.add_at[k]
                        x["text"] += "{to:%s:%d:%d}" % (to[:-5], m, k)
            if slug in MOVED:
                i, j, to, page = MOVED[slug]
                for x in (de["main"], en["main"]):
                    x[i:j] = [{**r, "page": page} for r in x[i:j]]
                    x[:] = x[:to] + x[i:j] + x[to:i] + x[j:]
            names = {t["id"]: oslib_letters(len(trans) + i) for i, t in enumerate(en["trans_notes"], 1)}
            again = lambda t: re.sub(r"\{tn:(\w+)\}", lambda m: "{tn:%s}" % names[m[1]], t)          # noqa: E731
            trans += [{"id": names[t["id"]], "text": t["text"]} for t in en["trans_notes"]]
            group: list = []

            def flush():
                nonlocal shown
                if not group:
                    return
                a, b, before, was, first_mark = [], [], "", shown, ""
                for k, (x, y) in enumerate(group, 1):
                    mark = ""
                    own = any(f"[p. {x['page']}]" in q["text"] for q, _ in group)      # the text has the mark of this page itself
                    if k == 1 and x["page"] > shown and not own:
                        mark, shown = scan(vol, x["page"]) + " ", x["page"]
                        first_mark = mark
                    a.append(f'<span class="s" data-s="{k}">{mark}{conv(x["text"], "de", vol)}</span>')
                    b.append(f'<span class="s" data-s="{k}">{conv(again(y["text"]), "en", vol, before)}</span>')
                    before += plain(y["text"]) + " "
                    shown = max([shown, *map(int, PAGE.findall(x["text"]))])
                first = group[0][0]
                pic = FIGURE.findall(first["text"])
                if pic and not plain(FIGURE.sub("", first["text"])).strip():
                    for name, alt in dict(pic).items():
                        if len(pic) > 1 and (first["sec"], name[:12]) in NOT_HERE:
                            continue
                        alt = ALT.get(name[:12], alt)
                        if (DOCS / "figures" / name).exists():
                            line = first_mark + ("" if alt in captions or name[:12] in ALT else alt)      # the printed caption is the next row; a page can begin with a picture
                            first_mark = ""
                            if name[:12] in self.plates:
                                line = scan(*self.plates[name[:12]]) + " " + line
                            rows.append(f'<figure class="fig"><img src="figures/{name}" alt="{alt}" loading="lazy">' + (f"<figcaption>{line}</figcaption>" if line else "") + "</figure>\n")
                        else:
                            self.no_figure.append(f"{alt} (§ {first['sec']}, p. {first['page']}, {name})")
                    if first_mark:                                     # no picture: the page number goes to the next row
                        shown = was
                    group.clear()
                    return
                m = re.match(r"<b>(\d+)\.</b>", first["text"])
                if m:                                                  # a numbered paragraph begins: its anchor, and a link in the head
                    rows.append(f'<a class="anc" id="s{m[1]}" aria-hidden="true"></a>')
                    toc_line.append(f'<a href="#s{m[1]}">§ {m[1]} {NAMES[m[1]]}</a>')
                kind = " head" if first["type"] == "heading" else " segd" if len(group) > 1 else ""
                rows.append(row(kind + (" par" if first is firsts.get(first["para"]) else ""), f"§ {first['sec']}, p. {first['page']}", " ".join(a), " ".join(b)))
                group.clear()
            firsts = {}
            captions = " ".join(plain(x["text"]) for x in de["main"] if not FIGURE.search(x["text"]))
            for x, y in zip(de["main"], en["main"]):
                new = x["para"] not in firsts
                firsts.setdefault(x["para"], x)
                if new or FIGURE.search(x["text"]) or (group and group[-1][0]["para"] != x["para"]) or sum(len(plain(g[0]["text"]).split()) for g in group) >= ROW:
                    flush()
                group.append((x, y))
            flush()
            for x, y in zip(de["notes"], en["notes"]):
                x["text"], y["text"] = (FIGURE.sub("", z["text"]) for z in (x, y))
                k = CALL.fullmatch(x["marker"])[1]
                notes.append((k, x["page"], x["text"], again(y["text"])))
        n_text, shown, note_rows = n, 0, []
        top = data("notes-head.json").get(p["key"])           # a footnote of the print on the notes themselves
        if top:
            shown = top["page"]
            note_rows.append(row(" fnrow", f"p. {shown}", scan(vol, shown) + " " + conv(top["de"], "de", vol), conv(top["en"], "en", vol)))
        # the print gives some numbers twice (§ 84: 670-695): the second call and the second note have an address of their own
        calls: Counter = Counter()

        def own_address(m) -> str:
            calls[m[1], m[2]] += 1
            k = m[2] + (f"x{calls[m[1], m[2]]}" if calls[m[1], m[2]] > 1 else "")
            return f'href="#{m[1]}-n{k}" id="{m[1]}-r{k}"'
        rows = [re.sub(r'href="#(de|en)-n(\w+)" id="\1-r\2"', own_address, x) for x in rows]
        times: Counter = Counter()
        for k, page, a, b in notes:
            times[k] += 1
            i = k + (f"x{times[k]}" if times[k] > 1 else "")
            mark = scan(vol, page) + " " if page > shown and f"[p. {page}]" not in a and not PAGE.match(a) else ""
            shown = max([page, shown, *map(int, PAGE.findall(a))])
            back = '<a class="fnback" href="#{0}-r{1}" id="{0}-n{1}" title="Back to the text">{2}</a> '
            up = ' <a class="fnup" href="#{0}-r{1}" title="Back to the text" aria-label="Back to the text at note {2}">↩</a>'
            note_rows.append(row(" fnrow", f"note {k}, p. {page}", back.format("de", i, k) + mark + conv(a, "de", vol) + up.format("de", i, k), back.format("en", i, k) + conv(b, "en", vol) + up.format("en", i, k)))
        tn = "".join(f'<li id="tn-{t["id"]}"><span class="tn-lbl">{t["id"]}.</span> {foreign(cite.link(t["text"]))} '
                     f'<a class="fnup" href="#tnr-{t["id"]}" aria-label="Back to the text">↩</a></li>\n' for t in trans)
        tn = f'<section class="trans-notes"><h2 class="fnhead">Translator’s notes</h2>\n<ol class="tn-list">\n{tn}</ol></section>\n' if tn else ""
        pp = [int(x) for x in re.findall(r'data-scan-label="Vol\. I+, p\. (\d+)"', "".join(rows))]
        np = [int(x) for x in re.findall(r'data-scan-label="Notes I+, p\. (\d+)"', "".join(note_rows))]
        by = {q["name"]: q for q in self.pages}
        pager = oslib.pager(list(by), p["name"], lambda k: k + ".html", lambda k: self.label(by[k]))
        c = p["chapter"]
        about = f"§§ {p['from']}–{p['to']}" if p["to"] > p["from"] else f"§ {p['from']}"
        if p["sub"]:
            about += ": " + self.names(p)
        where = f"Chapter {c['n']}, {c['en']} · {about}" if c["n"] else "Volume III"
        notes_scan = f" · notes {scan(vol, min(np))} – {scan(vol, max(np))}" if np else ""
        notes_html = f'<h2 class="fnhead" id="notes">Notes</h2>\n<div class="blk notes-blk">\n{"".join(note_rows)}</div>\n' if note_rows else ""
        rows = [re.sub(r"\{to:([\w-]+):(\d+):(\d+)\}", r' <a class="adto" id="add\3" href="\1.html#adr-\2">→ to the passage</a>', x) for x in rows]
        write(p["file"], f'{p["en"]}{" (" + about + ")" if p["sub"] else ""} — Krauss, {GERMAN}', f"""<header class="chapter">
<nav class="crumb" aria-label="Chapters"><span><a href="index.html">All chapters</a> · {self.label(p)}</span>{pager}</nav>
<h1>{p["en"]}</h1>
<p class="title-he src" lang="de">{p["de"]}</p>
<p class="sub">{where}</p>
</header>
<main class="prose arch">
<p class="contents">{" · ".join(toc_line)}</p>
<p class="scans-top">Scan: {scan(vol, min(pp))} – {scan(vol, max(pp))}{notes_scan}</p>
<div class="blk">
{"".join(rows)}</div>
{notes_html}{self.add_section(p["file"])}{tn}<p class="source-attrib">German text: {ITKIN}. Scan: <a href="{ITEM.format(vol=vol)}">Internet Archive</a>. English: Open Seforim, CC BY-SA 4.0.</p>
</main>
<footer><nav class="crumb foot" aria-label="Chapters"><span><a href="index.html">All chapters</a></span>{pager}</nav></footer>
""")
        links = {x: len(re.findall(r'class="ref', "".join(re.findall(rf'<p class="{x}.*?</p>', "".join(rows + note_rows), re.S)))) for x in ("he src", "en")}
        print(f"{p['file']}: {n_text} rows, {len(notes)} notes, {len(trans)} translator's notes; links: German {links['he src']}, English {links['en']}")

    def percent(self) -> int:
        return max(1, round(100 * sum(p["words"] for p in self.pages) / self.words))

    def index(self) -> None:
        groups = []
        for c in self.plan:
            sections: list = []
            for q in c["parts"]:
                pages = [p for p in self.layout if p["key"] == q["key"]]
                items = []
                for p in pages:
                    count = "" if not c["n"] else f"§§ {p['from']}–{p['to']}" if p["to"] > p["from"] else f"§ {p['from']}"
                    items.append({"href": p["file"] if p["done"] else "", "n": q["letter"] or c["n"] if len(pages) == 1 else p["sub"],
                                  "title": f'{q["en"] if len(pages) == 1 else self.names(p)} <span class="cnt">{count}</span>'})
                label = f'{q["letter"]}. {q["en"]}' if len(pages) > 1 and q["letter"] else None
                if sections and not label and not sections[-1]["label"]:
                    sections[-1]["items"] += items
                else:
                    sections.append({"label": label, "items": items})
            groups.append({"title": f'{c["n"]}. {c["en"]}' if c["n"] else c["en"], "desc": c["de"],
                           "open": any(p["done"] for p in self.layout if p["chapter"] is c), "sections": sections})
        note = "" if len(self.pages) == len(self.layout) else f"{len(self.pages)} of {len(self.layout)} pages are translated. About {self.percent()}% of the work is done, counted in words."
        contents = re.sub(r'<a href="">(.*?)</a>', r'<span class="todo">\1</span>', toc.render(groups, extras=("Lists", [("abbreviations.html", "Abbreviations and works cited")]), note=note))
        about = '<p class="about-link"><a href="background.html">Background for the reader →</a></p>\n' if (ROOT / "BACKGROUND.md").exists() else ""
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
{about}{contents}
<p class="source-attrib">Scans: Internet Archive, <a href="{ITEM.format(vol=1)}">vol. I</a>, <a href="{ITEM.format(vol=2)}">II</a>, <a href="{ITEM.format(vol=3)}">III</a>.
German text: {ITKIN}.</p>
</article>
""")

    def abbreviations(self) -> None:
        """abbreviations.html: Itkin's explanations of the abbreviations, one row for each work with all its short forms in the finished pages."""
        forms: dict[str, Counter] = {}
        for p in self.pages:
            for slug in p["slugs"]:
                text = json.loads((ROOT / "data/entries" / slug / "de.json").read_text("utf-8"))
                for x in (*text["main"], *text["notes"]):
                    for full, short in re.findall(r'<abbr t="([^"]*)">(.*?)</abbr>', x["text"]):
                        short = re.sub(r"\[p\. \d+\] ?|<[^>]+>|\^\{\w+\}\)?", "", short).strip(" ,")
                        if short:
                            forms.setdefault(full, Counter())[short] += 1
        def heb(t: str) -> str:
            return on_text(t, lambda s: HEB.sub(lambda m: f'<bdi class="heb" lang="he" dir="rtl">{m.group(0)}</bdi>', s))

        rows = []
        for full, c in sorted(forms.items(), key=lambda x: (x[1].most_common(1)[0][0].casefold(), x[0])):
            names = [a for a, _ in c.most_common()]
            names = [a for k, a in enumerate(names) if re.sub(r"\W", "", a).casefold() not in [re.sub(r"\W", "", b).casefold() for b in names[:k]]]
            rows.append(f'<tr><td lang="de">{heb("; ".join(map(html.escape, names)))}</td><td lang="de">{heb(full)}</td><td class="num">{sum(c.values()):,}</td></tr>')
        write("abbreviations.html", f"Abbreviations and works cited — Krauss, {GERMAN}", f"""<header class="chapter">
<nav class="crumb" aria-label="Chapters"><span><a href="index.html">All chapters</a></span></nav>
<h1>Abbreviations and works cited</h1>
<p class="title-he src" lang="de">Abkürzungen</p>
</header>
<main class="prose arch">
<p class="lede">The short names under which Krauss cites {len(rows)} works and periodicals, with the full titles, and the number of places. In the German text,
point at a short name to see its title; the English writes it out. Before the name of a tractate, M is the Mishnah, T the Tosefta, j the Yerushalmi and b the Bavli.</p>
<table class="abbr" style="overflow-wrap:anywhere"><thead><tr><th>Short name</th><th>Title</th><th class="num" style="overflow-wrap:normal">Places</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table>
</main>
<footer><nav class="crumb foot" aria-label="Chapters"><span><a href="index.html">All chapters</a></span></nav></footer>
""")

    def work(self) -> None:
        first = self.pages[0]
        done = len(self.pages) == len(self.layout)
        oslib.work_json(DOCS, {
            "schema": 1, "slug": SLUG, "order": 72, "kind": "translation", "source_lang": "de",
            "title": f"Samuel Krauss, *{GERMAN}*", "short_title": f"*{GERMAN}*", "author": "Samuel Krauss (1866–1948)",
            "status_label": "Complete · three volumes" if done else f"In progress · about {self.percent()}% done",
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
    r.abbreviations()
    oslib.background_page(ROOT, DOCS, SimpleNamespace(SHORT=f"Krauss, {GERMAN}", SRC_NAME="German", TITLE_HE=GERMAN))
    r.work()
    lost = [f"{v}:{n}" for v, n in sorted(USED) if not (DOCS / "scans" / f"v{v}-p{n:03d}.jpg").exists()]
    if lost:
        raise SystemExit(f"no scan image in docs/scans for pp. {lost}")
    if r.no_figure:
        print("figures without a picture in docs/figures:", ", ".join(r.no_figure))
    print(f"{len(r.pages)} of {len(r.layout)} pages, {r.percent()}% of the words; English references without a link: {len(cite.SKIPPED)} {cite.SKIPPED[:12]}")
    oslib.postbuild(SLUG, DOCS)


if __name__ == "__main__":
    main()
