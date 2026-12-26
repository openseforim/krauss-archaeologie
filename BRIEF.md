# Brief for a translator or reviewer of Krauss, *Talmudische Archäologie*

J below is `C:\Users\ezrab\Ezra Brandt\Claude\judaica`, W is this folder (`D:\Claude\judaica\krauss-archaeologie`).

Read first: `J\openseforim-kit\docs\TRANSLATION-RULES.md` (it holds here in full, but the *citations* follow the table below), and
`J\openseforim-kit\docs\agent-rules\` COMMON.md, TRANSLATE.md, SCAN-CHECK.md, NOTES.md, and for a reviewer REVIEW.md (templates: skip the places marked «...»).

A handbook of daily life in the time of the Mishnah and the Talmud, in running prose (Leipzig 1910-1912), with long learned notes at the end of the volume.

## Files

- Piece: `W\data\pieces\sNNN.1.json`, rows with "de"; fill "en". A row is one or more sentences of the text, or one whole note. Never change "de".
- Corrections of the German: `sNNN.1.doubts.json` (form: top of `J\openseforim-kit\src\oskit\pieces.py`). A wrong link address is corrected there too, as text:
  `"fix": "r=\"Mishnah Kelim 1:1\"" -> …` as a list pair `[["r=\"old\"", "r=\"new\""]]`.
- Translator's notes: `sNNN.1.tn.json`, call `{tn:a}` in the English. Few, one to three sentences.
- Scans: `D:\Claude\judaica\krauss-arch-img\v1-pNNN.jpg` (NNN = printed page; full size). Enlarge: `py -3.13 -I -m oskit.pagework view <own folder> <image> --y 40-46 --zoom 2`.
- Own folder for all that is temporary: `W\data\pieces\w\<sNNN>\` (reviewer: `<sNNN>-review`). Clean it at the end.

## The marks

| In the German | In the English |
|---|---|
| `^{36})` the call of note 36 | the same mark, at the word where it belongs in English |
| `<sup>91</sup>` a second call of a note | the same |
| `[p. 4]` a printed page begins | the same, before the English of the first words of that page |
| `<a r="Mishnah Sukkah 1:11">MSukka 1,11</a>` | write only the reference in words: `Mishnah Sukkah 1:11`. The build makes the link |
| the same, in a short form after another reference ("3ᵇ", "8,3") | `<a r="Sukkah 3b">3b</a>`: with the tag, because the build cannot see the work |
| `<abbr t="...">ZDMG</abbr>` | the full short title, without the tag: *Zeitschrift der Deutschen Morgenländischen Gesellschaft* → *ZDMG* 32, p. 404; "Lwr" → *Lehnwörter*, vol. II, p. 497 |
| `<b>`, `<i>` | HTML tags too: `<b>`, `<i>`. No Markdown stars |

The author's names in CAPITALS get normal letters (NÖLDEKE → Nöldeke).

## References: the form of the English

| German | English |
|---|---|
| MSukka 1,11; MʾOhal 18,10; TNidda 8,6. 650₁ | Mishnah Sukkah 1:11; Mishnah Oholot 18:10; Tosefta Niddah 8:6, p. 650, line 1 (the page and line of Zuckermandel's edition) |
| bSukka 3ᵃ; bBb 6ᵃ; bAz 10ᵇ; bMḳ 24ᵇ | Bavli Sukkah 3a; Bavli Bava Batra 6a; Bavli Avodah Zarah 10b; Bavli Moed Katan 24b. In a row of references "Bavli" stands once: "Bavli Sukkah 3a, Shabbat 22a" |
| jSukka 1,1, 51ᵈ₃₁ | Yerushalmi Sukkah 1:1, 51d, line 31 |
| "j 1,3, 52ᵇ₄₆", "b 26ᵃ", "T 2,4, 112₄", "M 2,7" without a tractate | the tractate named before it: write it out |
| Gen R 41,4; Exod R; Cant R; Ḳoh R; Thr R; Esth R | Genesis Rabbah 41:4; Exodus Rabbah; Song of Songs Rabbah; Ecclesiastes Rabbah; Lamentations Rabbah; Esther Rabbah |
| Sifra; Sifre Dt 317 p. 136ᵃ; Mekh; Mekh RSbJ | Sifra; Sifre Deuteronomy § 317, p. 136a; *Mekhilta*; *Mekhilta de-Rabbi Shimon bar Yoḥai* |
| Pesikta, Pesikta R; Tanch; Jalḳ; Pirḳe RE; AbRN | Pesikta de-Rav Kahana, Pesikta Rabbati; Tanḥuma; Yalkut Shimoni; Pirkei de-Rabbi Eliezer; Avot de-Rabbi Natan |
| Trg, Trg Ps-Jon | Targum, Targum Pseudo-Jonathan |
| I Kön 7,5; Ps 76,3; Hiob; Hohel. | 1 Kings 7:5; Psalms 76:3; Job; Song of Songs |
| RCh; RN; RG; RŠ; RSbM; RDḲ; Hai; Maim. | Rabbenu Ḥananel; Nathan of Rome (*Arukh*); Rabbenu Gershom; R. Samson of Sens; Rashbam; Radak; Hai Gaon; Maimonides |
| L 3,269; K 5,279; J 850; PSm 1470; BROCKELM. 133 | Levy, vol. III, p. 269; Kohut, vol. V, p. 279; Jastrow, p. 850; Payne Smith, col. 1470; Brockelmann, p. 133 |
| D. S.; Agg.; LA; Var.; Ms Kfm; ed. Lowe; ed. Neapel | *Dikdukei Soferim*; editions; reading; variant; the Kaufmann manuscript; ed. Lowe; the Naples edition |
| bh., nh., Nhb.; √ | biblical Hebrew, rabbinic Hebrew ("nh." = neuhebräisch); √ stays |
| s. w. u., w. u.; s. o.; ob.; u. oft | see below; see above; above; and often |
| s. Anm. 68; s. o. A. 2 | see note 68; see note 2 above |
| z. St.; Bar, Barajtha; bzw. | on the passage; baraita; or |
| u. z. | namely |

Itkin's links are made by a program and some are wrong (a bare "j", "b" or "T" above all): look up each reference that a statement depends on, and each one that
looks odd. `py -3.13 -I "J\tools\corpus_find.py" "<words>" --in Bavli` (or `--batch <file>`, at most 20 lines in one call).
A wrong number in the print: write the right one, and the printed one behind it: `Mishnah Kelim 14:3 [print: 13:3]`.

Counts that differ from Sefaria's: the English keeps Krauss's number, and the tag has Sefaria's address: `<a r="Tosefta Oholot 18:11">Tosefta Oholot 18:12</a>`.
- Tosefta: Krauss cites by Zuckermandel's edition; his chapter numbers often agree with Lieberman's and not with the older text on Sefaria. Look up the words.
- Yerushalmi: his halakhah can differ, and the third number of Itkin's address (the segment) is often wrong. Midrash: the section can differ; Esther Rabbah is cited by the verse of Esther.
- "ib." after the title of a journal can carry a false link to the Bible: take the link out in the doubts (`<a r="Job 2:11">…</a>` -> the bare words).
- A slip of the print: "Exod R" can stand for "Esth R"; a first digit can be lost ("3,20" for 23:20). Test the words of the passage, not only the number.
- Tosefta: for Zeraim, Moed, Nashim and the three Bavot try Sefaria's "Tosefta X (Lieberman)" first.
- Josephus and the books of Maccabees need the `<a r="...">` tag in the English too: the build does not link them by their words.
- "20ᵇ u." = "unten": 20b, below.

## Words

- **Hebrew, Aramaic, Syriac, Arabic, Greek** stay in their letters. The page shows the transliteration of Greek, Syriac and Arabic by itself: write none.
  A quotation of two words or more gets its English in square brackets behind it when Krauss does not translate it. A single word gets a gloss the first time in the
  piece when the sentence does not give its sense: מערה [cave].
- **A transliteration that Krauss gives in Latin letters** (*zeriphin*, *burganin*) in the English form: *tserifin*, *burganin* [watchtowers].
- Krauss's own German renderings of a quotation are translated (his sense, not a new translation of the Hebrew).
- "Palestine" for *Palästina*. "Hütte" = hut; "Laubhütte, Festhütte" = sukkah; "Flechthütte" = wicker hut; "Zelt" = tent; "Wächterhütte" = watchman's hut; "Hausgerät" = household goods.
- "Rabbi", "Rab", "R." before a name: "R."; names in the usual English form (R. Judah, R. Shimon bar Yoḥai, Rashi).
- Measures as printed: "20 cubits (8.8 m)", "10 handbreadths (74 cm)".
- "heute", "noch heute" of 1910: "today" stays, without a note.
- "sc.", "scil." → "i.e."; "usw." → "etc."; "&" between two authors.
- Plain, exact English sentences. A long German sentence may become two; nothing is left out and nothing is added outside square brackets.
- Titles of modern books stay in their language, in italics, as short as in the print. German words round them (S., Bd., Aufl., Anm.) are English (p., vol., ed., note).

## Known traps of this digital text

- It was machine-read and only partly proofread. **ס and ם**, **ד and ר**, **ב and כ**, **ו and ז and ן**, **ה and ח**: compare every Hebrew word with the enlarged scan. Two Hebrew words
  with a comma, "=" or a dash between them can stand in reversed order. Check every Syriac and Arabic word letter by letter.
- Final ן is read as ו, and the reverse. Two Hebrew words round "u." or "=" can be reversed. Arabic words can be printed in Serto (Syriac) letters: write what stands there.
- Before you say that a text is not on disk: `py -3.13 -I "J\tools\corpus_find.py" --list "<name>"`.
- Raised letters (ᵃ ᵇ) and lowered line numbers (₃₁): compare the digits.
- Before `check`: every `^{n})`, `[p. N]` and `<sup>` of a row must stand in its English.
- `check` warns when Hebrew words or numbers differ between the two sides. Read these warnings: most are harmless (Roman numerals, a written-out number), some are lost words.

## Rules for every agent

Python only from a script file (`py -3.13 -I file </dev/null` with `timeout`; scripts of this repo without `-I`). Never `py -`, an empty `-c`, a heredoc into python, or `--version`:
they hang for hours. No curl, no network, no git, no merge, no build. Touch only the files of your piece, delete only your own files, leave no process running. If a tool call is
denied, do not do the same thing another way: leave it, go on, and report it. Zero errors at the end: `cd W` and `py -3.13 scripts/pieces.py check sNNN.1`.
