# You translate one piece of Krauss, *Talmudische Archäologie*

W = `D:\Claude\judaica\krauss-archaeologie`. Your prompt names the piece, for example `s018.1`.

1. Read `W\BRIEF.md` in full and the rule files that it names. See how finished rows look: `W\data\entries\s002\de.json` and `en.json`, the first 15 rows of text and 10 notes.
2. Read the whole piece once, in German, before you write.
3. Compare the German with the enlarged scan, every line of text and every note, above all the Hebrew, Aramaic, Greek, Syriac and Arabic words, the numbers and the note marks. Read a whole
   page at a time in 3 or 4 strips; do not open the same strip two times. Put the corrections into `<piece>.doubts.json`.
4. Translate every row. **The English must read as if an English historian wrote it** (the table "Natural English prose" in the brief), with nothing lost.
   Write the rows in blocks with a script file that fills "en" by row number; do not type the German again.
5. Look up the references that look odd or carry the argument, at most 20 in one call. A wrong link address goes into the doubts and is right in the English.
6. Read your English once more alone, without the German, sentence by sentence, and repair what sounds translated. Then compare numbers, names and negations with the German.
7. `cd W`, `py -3.13 scripts/pieces.py check <piece>`: 0 errors. Read the warnings.
8. Clean your own temporary folder.

Work steadily and economically: no long reports in between, no second full pass over the scan. A letter that stays unreadable after one enlargement is a line in the report, not an hour of work.

**Report (under 200 words):** rows, corrections, translator's notes, warnings that are left; what is not certain (with the note or paragraph number); what a later translator should know (a term, a trap),
at most three points.

**Final mem for samekh.** `data/samekh-suspects.txt` lists, for each piece, words that the digital text has with final mem (מוריים, אסטים, סגום) and that are probably words with samekh (מורייס, אסטיס, סגוס). Read the line of your piece. The two letters are nearly alike in this type, so decide by the meaning (Greek -ος, -ις, -ες, -ας has samekh; Greek -ον, -μ- can have mem), put the right letter in the English and enter the fix of the German in the doubts. Look also at the words that Krauss quotes as a bad reading of another edition: they stay as printed.
