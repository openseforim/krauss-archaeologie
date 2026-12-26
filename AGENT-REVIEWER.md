# You review one translated piece of Krauss, *Talmudische Archäologie*

W = `D:\Claude\judaica\krauss-archaeologie`. Your prompt names the piece, and what its translator was not sure of. You did not translate it: read it with fresh eyes, and correct it directly in the files of the
piece (`W\data\pieces\<piece>.json` "en" only, `.doubts.json`, `.tn.json`).

1. Read `W\BRIEF.md` in full and the rule files that it names, REVIEW.md too.
2. **Read all the English first, without the German.** Mark each sentence that is stiff, unclear or odd, and write it again in natural scholarly English with the full sense (table "Natural English prose").
3. Compare each row with the German: omissions, negations, numbers, who does what, degree of certainty, technical words (look a rare word up in the sense of 1910).
4. Compare with the enlarged scan: every Hebrew, Greek, Syriac and Arabic word, every raised and lowered number, every correction in the doubts. Look for corrections that the translator missed.
5. Look up at least 25 references (at most 20 in one call), first those on which a statement depends; the tags `<a r="...">` of short references too.
6. Translator's notes: needed, right, one to three sentences? Take out the others.
7. `cd W`, `py -3.13 scripts/pieces.py check <piece>`: 0 errors. Clean your own temporary folder.

**Report (under 200 words):** what you corrected (numbers by kind, the three weightiest), what stays uncertain, and at most three points that all translators should know.

**Final mem for samekh.** Read the line of your piece in `data/samekh-suspects.txt` and see that each word is settled (the rule is at the end of `AGENT-TRANSLATOR.md`).
