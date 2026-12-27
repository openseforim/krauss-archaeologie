"""Links from a citation of Krauss's dictionary (Lehnwörter, vol. II, p. 495b) to its entry in our reader /krauss-lehnwoerter/.

  py -3.13 scripts/lehnwoerter.py        writes data/lehnwoerter-pages.json from the built pages of the reader beside this one

The file stays in git, because the build on GitHub has no clone of the other reader. It gives, for each printed page of vol. II, the entries
that stand on it. A citation goes to the entry on that page whose headword stands near the citation; when no headword is there, to the first
entry of the page."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lehnwoerter-pages.json"
URL = "/krauss-lehnwoerter/"
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
CITE = re.compile(r"(<i>Lehnwörter</i>|Lehnwörter)(,? vol\. (?:II|2),? pp?\. ?(\d+)[a-d]?)")
BOUND = re.compile(r"</p>|<p\b")


def norm(word: str) -> str:
    return re.sub("[^א-ת]", "", word.translate(FINALS))


def loose(word: str) -> str:
    return re.sub("[אהוי]", "", norm(word))


def make(docs: Path) -> dict:
    pages: dict[int, list] = {}
    for f in sorted(docs.glob("*-[0-9][0-9].html")):
        for i, label in re.findall(r'<div class="row (?:entry|sub|xref)[^"]*" id="(u\d+)" data-label="([^"]*)"', f.read_text(encoding="utf-8")):
            if m := re.match(r"(.*), pp?\. (\d+)(?:[–-](\d+))?$", html.unescape(label)):
                for p in range(int(m[2]), int(m[3] or m[2]) + 1):
                    row = pages.setdefault(p, [])
                    if m[1] not in [w for w, _ in row]:
                        row.append((m[1], f"{f.name}#{i}"))
    return {str(p): pages[p] for p in sorted(pages)}


def target(pages: dict, page: str, near: list[str]) -> tuple[str, str] | None:
    """(address, headword or "") for a page; near = the Hebrew words of the clause, the nearest first."""
    entries = pages.get(page)
    if not entries:
        return None
    for key in (norm, loose):                                                  # the same letters first, then the same firm consonants
        for w in near:
            for head, at in entries:
                if len(key(w)) > 2 and key(w) in {key(x) for x in re.split(r"[\s,]+", head)}:
                    return at, head
    return entries[0][1], ""


def link(t: str, pages: dict) -> str:
    """The text with each citation of vol. II as a link. The Hebrew words near it decide the entry."""
    out, last = [], 0
    for m in CITE.finditer(t):
        if t.rfind("<a ", 0, m.start()) > t.rfind("</a>", 0, m.start()):
            continue
        before, after = t[max(0, m.start() - 500):m.start()], t[m.end():m.end() + 200]
        cuts = [x.end() for x in BOUND.finditer(before)]
        heb = lambda s: re.findall("[א-ת]{3,}", re.sub(r"[\u0591-\u05C7]", "", html.unescape(re.sub(r"<[^>]+>", " ", s))))
        near = heb(BOUND.split(after)[0])[:2] + heb(before[cuts[-1] if cuts else 0:])[::-1]
        if got := target(pages, m[3], near):
            title = f"Open the entry {got[1]} in Krauss’s dictionary" if got[1] else f"Open p. {m[3]} of Krauss’s dictionary"
            out += [t[last:m.start()], f'<a class="work" href="{URL}{got[0]}" title="{html.escape(title)}">{m[0]}</a>']
            last = m.end()
    return "".join(out) + t[last:]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    got = make(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "krauss-lehnwoerter" / "docs")
    DATA.write_text(json.dumps(got, ensure_ascii=False, indent=0).replace("[\n", "[").replace("\n]", "]").replace(",\n\"#", ",\"#") + "\n", encoding="utf-8", newline="\n")
    print(len(got), "pages,", sum(map(len, got.values())), "entries")
