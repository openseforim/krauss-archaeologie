"""The pieces for the translating agents: the kit's `oskit.pieces` on Krauss's *Talmudische Archäologie* (commands: see the kit).

  py -3.13 scripts/pieces.py plan 1 2 3-5         py -3.13 scripts/pieces.py split 1:s001 --auto

A section is a numbered paragraph of the print, "2", or a run of them, "3-5"; its slug is s002, s003. The text comes from Itkin's
edition (corpora/krauss-itkin/talmudische-archaeologie.json, CC BY 4.0). What stays of its marks:
  <a r="Mishnah Sukkah 1:11">MSukka 1,11</a>    a reference and its address; a wrong address is corrected like any other text
  <abbr t="...">ZDMG</abbr>                     an abbreviation with its explanation
  ^{36})                                        the call of note 36; the notes follow the text, one row each
  <sup>91</sup>                                 a second call of the same note (56 places in the work)
  [p. 4]                                        a printed page begins here (data/page-starts.json)"""
import functools
import json
import re
import sys
from pathlib import Path

from oskit.pieces import Work

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
JUDAICA = [ROOT.parent, Path("C:/Users/ezrab/Ezra Brandt/Claude/judaica")]
SUP, NOTE = '<sup class="footnote-marker">', '<i class="footnote">'


@functools.cache
def itkin() -> dict:
    path = next(p for p in (j / "corpora/krauss-itkin/talmudische-archaeologie.json" for j in JUDAICA) if p.exists())
    return {s["section"]: s for s in json.loads(path.read_text("utf-8"))["sections"]}


def data(name: str):
    return json.loads((ROOT / "data" / name).read_text("utf-8"))


def marks(t: str) -> str:
    # a note inside a note (once, Löw's in note 249): in brackets at its place
    t = re.sub(r'<sup class="footnote-marker">\*</sup><i class="footnote">(.*?)</i>', r"* [* \1]", t)
    t = re.sub(r'<a class="aref" data-sref="([^"]*)"[^>]*>', r'<a r="\1">', t)
    t = re.sub(r'<abbr class="gab kbib" data-t="([^"]*)">', r'<abbr t="\1">', t)
    return re.sub(r"\s+", " ", t.replace("<br>", " ")).strip()


def take_notes(t: str) -> tuple[str, list[dict]]:
    """The notes stand in the text, behind their numbers, in an <i> that can hold others."""
    out, notes, at = [], [], 0
    for m in re.finditer(re.escape(SUP) + r"(\w+)</sup>", t):
        again = not t.startswith(NOTE, m.end())
        out.append(t[at:m.start()] + (f"<sup>{m[1]}</sup>" if again else f"^{{{m[1]}}})"))
        at = m.end()
        if again:
            continue
        depth = 0
        for x in re.finditer(r"<i\b[^>]*>|</i>", t[at:]):
            depth += -1 if x[0] == "</i>" else 1
            if not depth:
                notes.append({"marker": f"^{{{m[1]}}})", "text": marks(t[at + len(NOTE):at + x.start()])})
                at += x.end()
                break
    return marks("".join(out) + t[at:]), notes


def set_pages(group: list[dict], starts: list[dict], first: int) -> None:
    """[p. N] before the first words of a printed page; a block that begins with a page has the page itself instead."""
    page = first
    for x in group:
        for s in starts:
            if s["sec"] != x["sec"] or s.get("note", x.get("marker", "")[2:-2]) != x.get("marker", "")[2:-2]:
                continue
            x["text"] = x["text"].replace(s["words"], f"[p. {s['page']}] {s['words']}", 1)
        m = re.match(r"\[p\. (\d+)\] ", x["text"])
        if m:
            page, x["text"] = int(m[1]), x["text"][m.end():]
        x["page"] = page
        page = max([page, *map(int, re.findall(r"\[p\. (\d+)\]", x["text"]))])


SPLIT_NOTES = {"112-113": [("102", "103"), ("114", "115")], "154-155": [("973", "973", "973a")], "183-184": [("645", "646")], "213-215": [("184", "185/186", "185")], "239-240": [("197", "197a")], "249": [("146", "147")], "268-270": [("335", "336")]}           # section key: (note, the note printed inside it as "[103] ...")
NOTE_NUMBERS = {(35, 15): "688", (56, 8): "299", (90, 12): "36", (113, 3): "115a", (120, 1): "289", (129, 11): "451", (231, 7): "699", (242, 21): "283"}  # (section, place of the note in it): the right number (698 stood there twice; 399; 63; 689; 238)


def source(key: str) -> dict:
    a, _, b = key.partition("-")
    secs, starts = itkin(), data("page-starts.json")
    main, notes = [], []
    for n in range(int(a), int(b or a) + 1):
        for t in secs[n]["paragraphs"]:
            text, own = take_notes(t)
            main.append({"type": "heading" if re.fullmatch(r"<b>[^<]*</b>", text) else "body", "sec": n, "text": text})
            notes += [{**o, "sec": n} for o in own]
        if n == 56:                                 # note 292a, printed as a note of its own, stands in the digital text inside note 292 of § 55
            own = take_notes(secs[55]["paragraphs"][-1])[1][-1]["text"]
            at = next(i for i, x in enumerate(notes) if x["sec"] == 56)
            notes.insert(at, {"marker": "^{292a})", "text": own.split(" [292a] ")[1], "sec": 56})
        if n == 55:
            notes[-1]["text"] = notes[-1]["text"].split(" [292a] ")[0]
    if a == "166":                                  # the legend a-f belongs to Fig. 39, not to Fig. 38; its last two lines stand before the rest of the sentence that the figures divide
        at = next(i for i, x in enumerate(main) if x["text"].startswith("<i>a buris</i>"))
        e, f, rest = re.fullmatch(r"(<i>e fulcrum</i>) (<i>f aures</i>) (.*)", " ".join(main[at + 4 + k]["text"] for k in range(2)) if main[at + 4]["text"] == "<i>e fulcrum</i>" else main[at + 4]["text"]).groups()
        n39 = next(i for i, x in enumerate(main) if 'alt="Fig. 39"' in x["text"])
        body = lambda s: {"type": "body", "sec": 166, "text": s}
        main[at:n39 + 4] = main[n39:n39 + 2] + main[at:at + 4] + [body(e), body(f)] + main[n39 + 2:n39 + 4] + [body(rest)]
    for i in reversed(range(1, len(main))):         # a paragraph that the end of a page cut in two
        if any(s.get("join") and s["sec"] == main[i]["sec"] and main[i]["text"].startswith(s["words"]) for s in starts):
            main[i - 1]["text"] += " " + main.pop(i)["text"]
    first = data("first-pages.json")[a]
    set_pages(main, [s for s in starts if s["in"] == "text"], first[0])
    set_pages(notes, [s for s in starts if s["in"] == "notes"], first[1])
    seen: dict = {}
    for x in notes:
        n = x.pop("sec")
        seen[n] = seen.get(n, 0) + 1
        if (n, seen[n]) in NOTE_NUMBERS:
            x["marker"] = "^{" + NOTE_NUMBERS[n, seen[n]] + "})"
    for first_n, inner, *new in SPLIT_NOTES.get(key, []):
        i = next(i for i, x in enumerate(notes) if x["marker"] == "^{" + first_n + "})")
        head, tail = re.split(rf" (?:\[{inner}\]|{inner}\.) ", notes[i]["text"])
        page = ([notes[i]["page"]] + [int(p) for p in re.findall(r"\[p\. (\d+)\]", head)])[-1]      # the page can change inside the first note
        notes[i:i + 1] = [{**notes[i], "text": head}, {**notes[i], "page": page, "marker": "^{" + (new or [inner])[0] + "})", "text": tail}]
    return {"main": main, "notes": notes, "meta": {"sections": key}}


class Arch(Work):
    # a full stop behind these words ends no sentence
    ABBR = frozenset("""Abh Abt Alt Altert Anf Anm Anz Arab Arch Archäol Aufl Ausg Barth Berl Bibl BRwb Comm Denkm Diss Erdk Freib Frankf frühchristl gaon Gesch
        gew Gr Griech Handb Hebr Hist hist Hwb Jahrb Jerus Jerusal jüd klass Komm lat Lehrb Leipz Lex Lpz Mitt Mus Nachr Nat neuhebr orient Pal Pfl Pflanzenn phön
        prähist prähistor Privatalt Realwb Rec Rez röm Rwb samarit Schr sem Semit Sitzungsber südd Syr talm Tos Übers urspr versch Wb Wörterb Ztschr Zschr z.B d.i u.z""".split())

    def mark_faults(self, data):
        """The notes stand at the end of the volume: their pages are not the pages of their calls."""
        return super().mark_faults({**data, "main": [{**x, "page": None} for x in data["main"]],
                                    "notes": [{k: v for k, v in x.items() if k != "page"} for x in data["notes"]]})


WORK = Arch(ROOT, source, SRC="de", WORDS=4500, CHAPTER=6000, MARK=re.compile(r"\^\{\d{1,4}[a-z]?\}\)"))

if __name__ == "__main__":
    raise SystemExit(WORK.main())
