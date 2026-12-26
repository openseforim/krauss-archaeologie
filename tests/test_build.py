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


def test_page_starts_are_found():
    got = set()
    for key in ("1", "2", "3-5"):
        d = P.source(key)
        for x in d["main"] + d["notes"]:
            got |= {x["page"], *map(int, re.findall(r"\[p\. (\d+)\]", x["text"]))}
    assert not [s["page"] for s in P.data("page-starts.json") if s["page"] not in got]


def test_links():
    assert B.sefaria("Tosefta Kelim Bava Metzia 1:14").endswith("/Tosefta_Kelim_Metzia.1.14?lang=bi")
    assert B.sefaria("Sukkah 3a").endswith("/Sukkah.3a?lang=bi")
    en = B.convert('Mishnah Sukkah 1:11 and <a r="Sukkah 3b">3b</a>^{36})', "en", 1)
    assert en.count('class="ref') == 2 and 'id="en-r36"' in en, en


def test_original_has_no_transliteration():
    assert "data-tr" in B.convert("ὄρχατοι", "en", 1)
    assert "data-tr" not in B.convert("ὄρχατοι", "de", 1)


def test_finished_pages():
    done = B.data("pages.json")
    keys = {p["key"] for c in B.data("plan.json") for p in c["parts"]}
    assert all(p["key"] in keys for p in done)
    for p in done:
        for slug in p["sections"]:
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
