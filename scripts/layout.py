"""How the work is cut: the parts of data/plan.json into pages of the site (at most PAGE words, cut between two §§), and each page into
sections for the translators (one long §, or a run of short ones, at most SECTION words where the §§ allow).

  py -3.13 scripts/layout.py            # -> data/layout.json, and the split commands' list on the screen

data/layout.json: [{"file": "iii-2", "key": "iii", "sub": 2, "vol": 1, "from": 78, "to": 80, "sections": [["s078", "78", 3512], ...]}]"""
import json
import math
import re

from pieces import ROOT, data, itkin, marks, take_notes

PAGE, SECTION = 13000, 4200
FIXED = {"i-a": [["s001", "1"], ["s002", "2"], ["s003", "3-5"]]}                # published before this script was made


def words(sec: dict) -> int:
    n = 0
    for t in sec["paragraphs"]:
        text, own = take_notes(t)
        n += sum(len(re.sub(r"<[^>]*>", "", marks(x)).split()) for x in [text, *(o["text"] for o in own)])
    return n


def runs(items: list[tuple[int, int]], most: int) -> list[list[tuple[int, int]]]:
    """Runs of §§ of nearly the same length, none longer than `most` where that is possible."""
    total = sum(w for _, w in items)
    k = max(1, math.ceil(total / most))
    goal = total / k
    best = [(0.0, [])] + [(math.inf, [])] * len(items)
    for j in range(1, len(items) + 1):
        for i in range(j):
            size = sum(w for _, w in items[i:j])
            cost = best[i][0] + (size - goal) ** 2 + (1e9 if size > most * 1.12 and j - i > 1 else 0)
            if cost < best[j][0]:
                best[j] = (cost, best[i][1] + [items[i:j]])
    return best[-1][1]


def main() -> None:
    secs, out = itkin(), []
    size = {n: words(secs[n]) for n in secs}
    for c in data("plan.json"):
        for p in c["parts"]:
            pages = runs([(n, size[n]) for n in range(p["from"], p["to"] + 1)], PAGE)
            for sub, page in enumerate(pages, 1):
                if p["key"] in FIXED:
                    groups = [[s, k, sum(size[n] for n in range(int(k.split("-")[0]), int(k.split("-")[-1]) + 1))] for s, k in FIXED[p["key"]]]
                else:
                    groups = []
                    for g in runs(page, SECTION):
                        a, b = g[0][0], g[-1][0]
                        groups.append([f"s{a:03d}", str(a) if a == b else f"{a}-{b}", sum(w for _, w in g)])
                out.append({"file": p["key"] + (f"-{sub}" if len(pages) > 1 else ""), "key": p["key"], "sub": sub if len(pages) > 1 else 0,
                            "vol": c["vol"], "from": page[0][0], "to": page[-1][0], "sections": groups})
    (ROOT / "data/layout.json").write_text("[\n" + ",\n".join(" " + json.dumps(x, ensure_ascii=False) for x in out) + "\n]\n", "utf-8", newline="\n")
    print(len(out), "pages,", sum(len(x["sections"]) for x in out), "sections,", sum(size.values()), "words")
    for x in out:
        print(x["file"], f"§§ {x['from']}-{x['to']}", sum(s[2] for s in x["sections"]), [f"{s[1]}:{s[2]}" for s in x["sections"]])


if __name__ == "__main__":
    main()
