"""The page numbers of the print: Itkin's text has none. The text of each volume (first the §§, then the notes, as printed) is compared with the
machine-read text of the scan, image by image.

  py -3.13 scripts/align_pages.py          # -> data/page-starts.json, data/first-pages.json, data/images.json

Needs the page texts of archive.org (openseforim-scans/scans/krauss-archaeologie/*_hocr_searchtext.txt.gz and *_hocr_pageindex.json.gz).
Method (as for the Lehnwörter): three words in a row that stand once in the text and once in the scan are an anchor; the longest rising chain
of anchors is kept; between two anchors the words are compared one by one.
page-starts.json: page, in (text or notes), sec (the §), words (the characters of the text where the page begins, once in the volume),
note (the page begins with this note),
join (the paragraph break there comes only from the end of the page), sure (false: look at the scan).
first-pages.json: § -> [page of its text, page of its first note]. images.json: volume -> printed page -> number of the image file (from 0)."""
import bisect
import collections
import difflib
import gzip
import json
import re
import sys
import unicodedata

from pieces import JUDAICA, ROOT, itkin, take_notes

VOLUMES = {1: (1, 108), 2: (109, 234), 3: (235, 300)}
ADDENDA = (3, 301)                                                  # they stand behind the notes
# set by eye: (volume, page) -> the note with which the page begins, or its first words in the text
BY_EYE = {(1, 8): "hängen, wie es die Araber", (1, 272): "ואילנות מסככות על ראשי", (1, 276): "קשר binden und התיר", (1, 278): "עורות אהלים Sifra",
          (1, 281): "n112", (1, 389): "כפותין שתחת הרגלים", (1, 417): "n1", (1, 425): "n42", (1, 471): "n417", (1, 479): "n478", (1, 540): "כד מתלש",
          (1, 555): "n235", (1, 677): "n118", (1, 688): "n254", (2, 90): "jeden Augenblick loskaufen", (2, 375): "autonomen Stadtzöllen",
          (2, 568): "(אפי׳ שופתא", (2, 634): "לווחין, טבלה", (2, 535): "", (3, 151): ""}
RAISED = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉ᵃᵇᶜᵈ", "01234567890123456789    ")


JOINED = {(1, 6)}                                                   # the end of the page cuts a list in two


def tokens(t: str) -> list[str]:
    t = unicodedata.normalize("NFD", t.translate(RAISED).replace("ß", "ss"))
    return re.findall(r"[a-z]{3,}|\d+|[\u05d0-\u05ea]{3,}", "".join(c for c in t if not unicodedata.combining(c)).lower())


def scan_pages(vol: int) -> list[str]:
    base = next(j / "openseforim-scans/scans/krauss-archaeologie" for j in JUDAICA if (j / "openseforim-scans/scans/krauss-archaeologie").exists())
    part = lambda name: gzip.open(base / f"talmudischearch{vol:02d}krau_hocr_{name}.gz").read().decode("utf-8")     # noqa: E731
    text = part("searchtext.txt")
    return [text[p[0]:p[1]] for p in json.loads(part("pageindex.json"))]


def numbers(pages: list[str]) -> list[int | None]:
    """The printed number of each image. The difference (image - number) changes only at a plate: of the differences that many images show,
    the cheapest way through the volume is taken (an image that does not show the difference costs 1, a change costs 4,
    or 1 at an empty image: there the plates are)."""
    seen = [{i - int(x) for x in re.findall(r"(?<!\d)\d{1,3}(?!\d)", " ".join(p.split()[:9] + p.split()[-3:]))} for i, p in enumerate(pages)]
    count = collections.Counter(d for s in seen for d in s if 0 < d < 40)
    ways = {d: (0, []) for d, n in count.items() if n > 25}
    for s, p in zip(seen, pages):
        best = min(ways.values(), key=lambda w: w[0])
        new, change = {}, 4 if p.strip() else 1
        for d, w in ways.items():
            w = w if w[0] <= best[0] + change else (best[0] + change, best[1])
            new[d] = (w[0] + (d not in s and bool(p.strip())), w[1] + [d])
        ways = new
    return [i - d if i - d > 0 and pages[i].strip() else None for i, d in enumerate(min(ways.values(), key=lambda w: w[0])[1])]


def anchors(a: list[str], b: list[str], n: int = 3) -> list[tuple[int, int]]:
    def once(t):
        seen = collections.defaultdict(list)
        for i in range(len(t) - n + 1):
            seen[tuple(t[i:i + n])].append(i)
        return {k: v[0] for k, v in seen.items() if len(v) == 1}
    x, y = once(a), once(b)
    pairs = sorted((x[k], y[k]) for k in x.keys() & y.keys())
    tails, idx, back = [], [], [-1] * len(pairs)
    for i, (_, v) in enumerate(pairs):
        k = bisect.bisect_left(tails, v)
        back[i] = idx[k - 1] if k else -1
        tails[k:k + 1], idx[k:k + 1] = [v], [i]
    out, i = [], idx[-1] if idx else -1
    while i >= 0:
        out.append(pairs[i])
        i = back[i]
    return out[::-1]


def words_of(t: str):
    """The visible words of a text with marks: (word, where it begins in the raw text; the start of a tag that opens just before it counts)."""
    out, at, inside = [], 0, 0
    for m in re.finditer(r"<[^>]*>|[^\s<]+|\s+", t):
        x = m[0]
        if x.startswith("</"):
            inside = max(0, inside - 1)
        elif x.startswith("<"):
            if not x.startswith("<img"):
                at = at if inside else m.start()
                inside += 1
        elif not x.isspace():
            out.append((x, at if inside else m.start()))
    return out


def step_back(text: str, raw: int, page: str, k: int) -> int:
    """The first compared word of a page is not always its first word (short words, Greek, badly read ones): go back in the text as far as
    the words of the scan between the running head and that word go."""
    lines = [x.split() for x in page.split("\n") if x.strip()]
    head = len(lines[0]) if lines and len(lines[0]) <= 9 and len(lines) > 3 else 0
    before = " ".join(page.split()[head:k])
    if not before or k - head > 14:
        return raw
    cuts = [p for _, p in words_of(text[:raw])][-(k - head + 3):]
    seen = lambda x: re.sub(r"<[^>]*>|\s+", "", x)                    # noqa: E731
    best = max([raw, *cuts], key=lambda c: difflib.SequenceMatcher(None, seen(before), seen(text[c:raw]), autojunk=False).ratio() if c < raw else 0.25)
    return best


def volume(vol: int, secs: dict) -> tuple[list, dict, dict]:
    a, b = VOLUMES[vol]
    rows = []                                                       # [in, §, text], in the order of the print
    notes = []
    for n in range(a, b + 1):
        for t in secs[n]["paragraphs"]:
            text, own = take_notes(t)
            rows.append(["text", n, text])
            notes += [["notes", n, o["text"], o["marker"][2:-2]] for o in own]
    rows += notes
    if vol == ADDENDA[0]:
        rows += [["text", ADDENDA[1], take_notes(t)[0]] for t in secs[ADDENDA[1]]["paragraphs"]]
    src, at = [], []
    for i, (_, _, t, *_) in enumerate(rows):
        for w, pos in words_of(t):
            for x in tokens(w):
                src.append(x)
                at.append((i, pos))
    pages, scan, begin, whole = scan_pages(vol), [], [], []         # whole: (image, number of its word) of each token
    for q, p in enumerate(pages):
        begin.append(len(scan))
        for k, w in enumerate(p.split()):
            for x in tokens(w):
                scan.append(x)
                whole.append((q, k))
    begin.append(len(scan))
    num, pairs = numbers(pages), anchors(scan, src)
    left = [x for x, _ in pairs]
    alltext = "\n".join(r[2] for r in rows)
    starts, images, last, bare = [], {}, -1, []
    for leaf, (s, e) in enumerate(zip(begin, begin[1:])):
        k, j = bisect.bisect_left(left, s), bisect.bisect_left(left, e)
        if num[leaf] is None:
            continue
        eye = BY_EYE.get((vol, num[leaf]))
        if j - k < 5 and not eye:
            if len(pages[leaf].split()) < 60:                       # a page with nothing but figures (or an empty one)
                bare.append((num[leaf], leaf))
            continue
        if num[leaf] in images:                                     # the same page photographed two times
            continue
        a1, b1 = pairs[k]
        a0, b0 = pairs[k - 1] if k else (s, max(0, b1 - (a1 - s) - 30))
        a0 = max(a0, s - 60)
        b0 = max(b0, b1 - (a1 - a0) - 60)
        pos, first, sure = b1, a1, a1 - s <= 6
        for x, y, size in difflib.SequenceMatcher(None, scan[a0:a1 + 3], src[b0:b1 + 3], autojunk=False).get_matching_blocks():
            if size and a0 + x + size > s:
                shift = max(0, s - a0 - x)
                pos, first = b0 + y + shift, a0 + x + shift
                sure = first - s <= 7
                break
        if pos <= last:
            sure, pos = False, last + 1
        last, images[num[leaf]] = pos, leaf
        i, raw = at[pos]
        raw = step_back(rows[i][2], raw, pages[leaf], whole[first][1])
        if eye is not None:
            sure = True
        if eye:                                                     # the place nearest to what the comparison found
            spots = [(x, 0) for x, row in enumerate(rows) if row[3:] == [eye[1:]]] if re.fullmatch(r"n\d+", eye) else \
                    [(x, m.start()) for x, row in enumerate(rows) for m in re.finditer(re.escape(eye), row[2])]
            i, raw = min(spots, key=lambda s: abs(s[0] - i))
        if rows[i][0] == "notes" and starts and starts[-1]["in"] == "text":
            i, raw = next(k for k, r in enumerate(rows) if r[0] == "notes"), 0
        if raw and not re.search(r"\w", re.sub(r"<[^>]*>", "", rows[i][2][:raw])):
            raw = 0
        t, n = rows[i][2], 24
        while alltext.count(t[raw:raw + n]) > 1 and raw + n < len(t):
            n += 8
        x = {"page": num[leaf], "in": rows[i][0], "sec": rows[i][1], "words": t[raw:raw + n]}
        if not raw and rows[i][0] == "notes":
            x["note"] = rows[i][3]
        elif sum(row[2].count(x["words"]) for row in rows if row[:2] == rows[i][:2]) > 1:
            print(f"vol. {vol}, p. {num[leaf]}: the words are not alone in § {rows[i][1]}: {x['words']}")
        if not raw and i and rows[i][0] == "text" == rows[i - 1][0] and rows[i][1] == rows[i - 1][1]:
            before = re.sub(r"<[^>]*>|\^\{\w+\}\)", "", rows[i - 1][2]).rstrip()
            if (vol, num[leaf]) in JOINED or before and before[-1] not in ".!?:“”)—" and not t.startswith("<b>"):
                x["join"] = True
        starts.append({**x, "at": (i, raw), "sure": sure})
    # pages of figures: they begin at the first <img> between the pages beside them
    for page, leaf in bare:
        k = next((k for k, s in enumerate(starts) if s["page"] > page), None)
        if not k or starts[k]["in"] != "text":
            continue
        (i0, r0), (i1, r1) = starts[k - 1]["at"], starts[k]["at"]
        spots = [(i, m.start(), m[0]) for i in range(i0, i1 + 1) for m in re.finditer(r"<img[^>]*>", rows[i][2]) if (i0, r0) < (i, m.start()) < (i1, r1)]
        if spots:
            i, raw, tag = spots[0]
            starts.insert(k, {"page": page, "in": "text", "sec": rows[i][1], "words": tag, "at": (i, raw), "sure": True})
            images[page] = leaf
        else:
            print(f"vol. {vol}, p. {page} (image {leaf}): only figures, no place found")
    # the pages of the beginning of each §: its text, its first note
    first = {}
    keys = [s["at"] for s in starts]
    for i, (kind, n, *_) in enumerate(rows):
        slot = 0 if kind == "text" else 1
        got = first.setdefault(str(n), [None, None])
        if got[slot] is None:
            k = bisect.bisect_right(keys, (i, 0))
            got[slot] = starts[k - 1]["page"] if k else min(images)
    for s in starts:
        del s["at"]
        if s["sure"]:
            del s["sure"]
    return starts, first, {str(k): v for k, v in sorted(images.items())}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    secs, starts, firsts, images = itkin(), [], {}, {}
    for vol in VOLUMES:
        s, f, im = volume(vol, secs)
        starts += [{"vol": vol, **x} for x in s]
        firsts |= f
        images[str(vol)] = im
        got = [x["page"] for x in s]
        gaps = [p for p in range(min(got), max(got)) if p not in got]
        print(f"vol. {vol}: {len(s)} page starts, pp. {got[0]}-{got[-1]}, not in order: {sum(a >= b for a, b in zip(got, got[1:]))}, "
              f"without a start: {gaps}, not sure: {[x['page'] for x in s if x.get('sure') is False]}, joined: {sum('join' in x for x in s)}")
    out = "[\n" + ",\n".join(" " + json.dumps(x, ensure_ascii=False) for x in starts) + "\n]\n"
    (ROOT / "data/page-starts.json").write_text(out, "utf-8", newline="\n")
    (ROOT / "data/first-pages.json").write_text(json.dumps(firsts) + "\n", "utf-8", newline="\n")
    (ROOT / "data/images.json").write_text(json.dumps(images) + "\n", "utf-8", newline="\n")


if __name__ == "__main__":
    main()
