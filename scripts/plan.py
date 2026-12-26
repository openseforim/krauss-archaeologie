"""data/plan.json: the twelve chapters with their parts, the printed §§ and the words of the German text (with the notes). Made from Itkin's
edition, which stays outside the repository; the build reads only the file.

  py -3.13 scripts/plan.py"""
import json
import re

from pieces import ROOT, itkin

# volume, number, German, English, first §, [(letter, German, English, first §)]
CHAPTERS = [
    (1, "I", "Wohnung und Hausgerät", "Dwelling and household goods", 1, [
        ("A", "Höhle, Hütte, Zelt", "Cave, hut, tent", 1), ("B", "Haus und Hof; Baumaterial", "House and courtyard; building materials", 6),
        ("C", "Der Bau", "The building", 12), ("D", "Umgebung", "Surroundings", 32), ("E", "Hausgerät", "Household goods", 39)]),
    (1, "II", "Nahrung und ihre Zubereitung", "Food and its preparation", 50, []),
    (1, "III", "Kleidung und Schmuck", "Clothing and ornament", 75, []),
    (1, "IV", "Körperpflege", "Care of the body", 89, [
        ("A", "Waschungen und Badewesen", "Washing and bathing", 89), ("B", "Kosmetik", "Cosmetics", 96),
        ("C", "Anthropologisches", "The human body", 101), ("D", "Medizin", "Medicine", 104)]),
    (2, "V", "Das Familienleben", "Family life", 109, [
        ("A", "Familie", "The family", 109), ("B", "Trauerriten", "Mourning rites", 126),
        ("C", "Sklaven und Lohnarbeiter", "Slaves and hired workers", 134),
        ("D", "Haustiere, Hirten- und Jagdleben", "Domestic animals, herding and hunting", 141)]),
    (2, "VI", "Landwirtschaft", "Agriculture", 158, [
        ("A", "Zur Landeskunde", "The land", 158), ("B", "Ackerbau", "Farming", 162),
        ("C", "Wald- und Gartenbau", "Forestry and gardening", 174), ("D", "Öl- und Weinbau", "Oil and wine", 177)]),
    (2, "VII", "Gewerbe", "Crafts", 189, [
        ("A", "Allgemeines vom Gewerbe", "Crafts in general", 189), ("B", "Leder- und Holzarbeiten", "Leather and wood", 192),
        ("C", "Ton- und Steinarbeiten", "Clay and stone", 198), ("D", "Metallarbeiten", "Metal", 205)]),
    (2, "VIII", "Handel und Verkehr", "Trade and travel", 209, [
        ("A", "Reisemittel", "Means of travel", 209), ("B", "Handel", "Trade", 217),
        ("C", "Maße, Gewichte, Münzen", "Measures, weights, coins", 224), ("D", "Zeitrechnung", "Reckoning of time", 233)]),
    (3, "IX", "Geselligkeit", "Social life", 235, [
        ("A", "Umgangsformen", "Manners", 235), ("B", "Das Mahl", "The meal", 241), ("C", "Armenwesen", "Care of the poor", 244)]),
    (3, "X", "Unterhaltung", "Entertainment", 247, [
        ("A", "Musik", "Music", 247), ("B", "Spiele", "Games", 251), ("C", "Feste", "Festivals", 257)]),
    (3, "XI", "Schrift- und Buchwesen", "Writing and books", 260, [
        ("A", "Schriftwesen", "Writing", 260), ("B", "Gewerbsmäßige Schrift", "Writing as a trade", 267),
        ("C", "Graphische Erzeugnisse", "Written works", 271), ("D", "Schriftenverwahrung", "The keeping of writings", 277)]),
    (3, "XII", "Schule", "School", 282, [
        ("A", "Schulen", "Schools", 282), ("B", "Lehrhaus", "The house of study", 285), ("C", "Schulbetrieb", "Teaching", 291)]),
    (3, "", "Nachträge und Berichtigungen", "Addenda and corrections", 301, []),
]
LAST = 301


def main() -> None:
    words = {n: sum(len(re.sub("<[^>]+>", " ", p).split()) for p in s["paragraphs"]) for n, s in itkin().items()}
    out, starts = [], [c[4] for c in CHAPTERS[1:]] + [LAST + 1]
    for (vol, num, de, en, first, parts), end in zip(CHAPTERS, starts):
        parts = parts or [("", de, en, first)]
        ends = [p[3] for p in parts[1:]] + [end]
        out.append({"vol": vol, "n": num, "de": de, "en": en, "parts": [
            {"key": "-".join(filter(None, [num.lower(), a.lower()])) or "addenda", "letter": a, "de": d, "en": e, "from": f, "to": t - 1,
             "words": sum(words[n] for n in range(f, t))} for (a, d, e, f), t in zip(parts, ends)]})
    (ROOT / "data" / "plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", "utf-8", newline="\n")
    for c in out:
        print(c["n"], c["en"], *(f'{p["key"]} §§{p["from"]}-{p["to"]} {p["words"]:,}' for p in c["parts"]), sep=" | ")
    print(f"{sum(p['words'] for c in out for p in c['parts']):,} words")


if __name__ == "__main__":
    main()
