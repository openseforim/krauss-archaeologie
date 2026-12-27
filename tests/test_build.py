"""Tests of the extraction and of the marks. The first two need Itkin's text on disk and are left out where it is missing.

  py -3.13 tests/test_build.py"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_site as B  # noqa: E402
import pieces as P  # noqa: E402


def test_every_note_has_its_call():
    secs = P.itkin()
    calls = notes = 0
    for s in secs.values():
        for t in s["paragraphs"]:
            text, own = P.take_notes(t)
            assert len(re.findall(r"\^\{\w+\}\)", text)) == len(own), (s["section"], text[:80])
            assert 'class="footnote' not in text + "".join(n["text"] for n in own), s["section"]
            calls, notes = calls + len(re.findall(r"<sup>\w+</sup>", text)), notes + len(own)
    print(f"   {notes:,} notes, {calls} second calls")


def test_links_to_the_dictionary():
    import lehnwoerter as L
    pages = {"254": [["טבון", "tet-01.html#u1"], ["טבלא", "tet-01.html#u9"]], "300": [["כרכד", "kaf-08.html#u2"]]}
    cite = "<i>Lehnwörter</i>, vol. II, p. "
    a = L.link(f"<bdi>טַבְלָא</bdi>, see {cite}254b.", pages)
    assert 'href="/krauss-lehnwoerter/tet-01.html#u9"' in a and "entry טבלא" in a, a
    assert "tet-01.html#u1" in L.link(f"See {cite}254.", pages)                 # no headword near: the first entry of the page
    assert L.link(f"{cite}999", pages) == f"{cite}999"                          # a page that the dictionary has not
    inside = f'<a href="x">{cite}254</a>'
    assert L.link(inside, pages) == inside                                      # never a link in a link
    assert L.link("<i>Lehnwörter</i>, vol. I, p. 254", pages) == "<i>Lehnwörter</i>, vol. I, p. 254"


def test_page_starts_are_found():
    """Every page start stands one time in the pieces, in the right order, in the whole work."""
    want = {"text": [], "notes": []}
    for s in P.data("page-starts.json"):
        want[s["in"]].append((s["vol"], s["page"]))
    got = {"text": [], "notes": []}
    for page in P.data("layout.json"):
        for _, key, _ in page["sections"]:
            d = P.source(key)
            for name, rows in (("text", d["main"]), ("notes", d["notes"])):
                for x in rows:
                    for n in [x["page"], *map(int, re.findall(r"\[p\. (\d+)\]", x["text"]))]:
                        if n is not None and (page["vol"], n) not in got[name][-1:]:
                            got[name].append((page["vol"], n))
    for name in want:
        assert got[name] == sorted(set(got[name])), [x for x, y in zip(got[name], got[name][1:]) if x >= y][:5]
        assert not set(want[name]) - set(got[name]), sorted(set(want[name]) - set(got[name]))[:9]


def test_links():
    assert B.sefaria("Tosefta Kelim Bava Metzia 1:14").endswith("/Tosefta_Kelim_Metzia.1.14?lang=bi")
    assert B.sefaria("Sukkah 3a").endswith("/Sukkah.3a?lang=bi")
    en = B.convert('Mishnah Sukkah 1:11 and <a r="Sukkah 3b">3b</a>^{36})', "en", 1)
    assert en.count('class="ref') == 2 and 'id="en-r36"' in en, en


def test_original_has_no_transliteration():
    assert "data-tr" in B.convert("ὄρχατοι", "en", 1)
    assert "data-tr" not in B.convert("ὄρχατοι", "de", 1)


def test_finished_pages():
    done = B.Reader().pages
    assert done
    for p in done:
        for slug in p["slugs"]:
            errors, _, rows = P.WORK.check_entry(slug) if (P.WORK.registry).exists() else ([], [], 1)
            assert rows and not errors, (slug, errors[:3])


if __name__ == "__main__":
    has_text = any((j / "corpora/krauss-itkin/talmudische-archaeologie.json").exists() for j in P.JUDAICA)
    for name, fn in [(k, v) for k, v in globals().items() if k.startswith("test_")]:
        if not has_text and name in ("test_every_note_has_its_call", "test_page_starts_are_found", "test_finished_pages"):
            print("left out (no source text):", name)
            continue
        fn()
        print("ok", name)
