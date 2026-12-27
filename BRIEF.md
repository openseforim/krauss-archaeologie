# Brief for a translator or reviewer of Krauss, *Talmudische Archäologie*

J below is `C:\Users\ezrab\Ezra Brandt\Claude\judaica`, W is this folder (`D:\Claude\judaica\krauss-archaeologie`).

Read first: `J\openseforim-kit\docs\TRANSLATION-RULES.md` (it holds here in full, but the *citations* follow the table below), and
`J\openseforim-kit\docs\agent-rules\` COMMON.md, TRANSLATE.md, SCAN-CHECK.md, NOTES.md, and for a reviewer REVIEW.md (templates: skip the places marked «...»).

A handbook of daily life in the time of the Mishnah and the Talmud, in running prose (Leipzig 1910-1912), with long learned notes at the end of the volume.

## Files

- Piece: `W\data\pieces\sNNN.K.json` (K = 1, 2, …: a long section has more than one piece; your prompt names yours), rows with "de"; fill "en". A row is one or more sentences of the text, or one whole note. Never change "de".
- Corrections of the German: `sNNN.1.doubts.json` (form: top of `J\openseforim-kit\src\oskit\pieces.py`). A wrong link address is corrected there too, as text:
  `"fix": "r=\"Mishnah Kelim 1:1\"" -> …` as a list pair `[["r=\"old\"", "r=\"new\""]]`.
- Translator's notes: `sNNN.1.tn.json`, call `{tn:a}` in the English. Few, one to three sentences.
- Scans: `D:\Claude\judaica\krauss-arch-img\v1-pNNN.jpg` (volume I; v2-, v3- for the others; NNN = printed page; full size). The page of each row stands in it; notes are at the end of the volume. Enlarge: `py -3.13 -I -m oskit.pagework view <own folder> <image> --y 40-46 --zoom 2`.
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

| `<img src="figures/...">` a figure of the print, a row of its own | the same row, copied as it is |
| `<b>25.</b> <b>Die Türe.</b>` the number and the name of a § | the number and the name from `W\data\section-names.txt` (one list for all translators; a small change so that the name fits a running sentence is allowed). A cross-reference by name to another § uses the same name |

Bold headings A., B. inside a chapter and the names of the chapters: `W\data\plan.json` ("de", "en"). References to pages of this work ("S. 257", "Bd. I, S. 24", "o. S. 66"): "p. 257", "vol. I, p. 24", "p. 66 above".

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
- **Names of places and persons in English spelling** (owner, 26-Dec-2026: "need to anglicize the German transliteration of proper nouns"). Krauss writes Arabic and Hebrew names by the
  German sounds: j = y, dsch / ǧ / ġ (for ج) = j, sch / š = sh, ch / ḫ = kh (ḥ stays ḥ or h), w = w, z (for צ) = ts, ḳ = q, tsch = ch. Ed-Dhaharijeh → Ed-Dhahariyeh; Jabrûd → Yabrûd; Ḳatrane →
  Qatrane; Chirbe → Khirbe; Wadi Jarmuk → Wadi Yarmuk; Ḥaurân → Hauran; a well-known name in its usual English form (Jericho, Tiberias, Damascus, Aleppo). The same for persons, tribes and
  transliterated words outside titles (Jehuda → Judah, Jose → Yose, Mišna → Mishnah, Gebel → Jebel). Not changed: titles of books and articles, authors' names on title pages, quotations in another language.
- Measures as printed: "20 cubits (8.8 m)", "10 handbreadths (74 cm)".
- "heute", "noch heute" of 1910: "today" stays, without a note.
- "sc.", "scil." → "i.e."; "usw." → "etc."; "&" between two authors.
- **Natural English prose** (owner, 26-Dec-2026, on the pilot: "The prose of the translation seems a bit odd"). Close means: the whole content, nothing left out, nothing added,
  the same degree of certainty. It does not mean German idiom or German word order. Read each English sentence alone, without the German: would an English historian write it so?
  If not, write it again. Translate the sense of an idiom and of a compound, not its parts:

  | German | not | but |
  |---|---|---|
  | halachisch unter einen anderen Gesichtspunkt fallend | which in halakhah fall under a different point of view | which halakhah treats under a different heading |
  | als eine stets bewährte Wohnstätte anzusehen | to be regarded as an ever-proven dwelling place | must be counted as a dwelling that has always served people well |
  | wir stehen auf festem Boden | we stand on completely firm ground | we are on firm ground |
  | bietet sich dem Landmann von selbst dar | offers itself readily to the simple countryman | comes naturally to the simple countryman |
  | die Festigkeit muß derart sein, daß … | a firmness is required that holds out in … | it must be firm enough to withstand … |
  | wird es nur solche gegeben haben | there will have been only such caves | these were presumably the only kind |
  | kannte man schwerlich aus Autopsie | was hardly known from personal inspection | can hardly have been known at first hand |
  | unterschied man den Eingang von … | one distinguished the entrance from … | a distinction was made between the entrance, the walls and … |
  | verhinderte die größere Entfaltung | prevented a fuller development | prevented anything more elaborate |
  | läßt dieses Bauwerk als „Jurte“ erscheinen | lets this structure appear as | suggests a kind of "yurt" |
  | uneigentliche Wohnungen | dwellings in the improper sense | dwellings only in a loose sense |
  | es gibt für jene Zelte kein Waschen | for those tents there is no washing | they are never washed |
  | gerade, eben, ja, wohl, freilich, nämlich, bekanntlich | "it is precisely", "indeed", "namely" each time | often no word at all, or a change of the order |

  Also: a noun phrase of the German often becomes a verb; "man" becomes "people" or a passive; a chain of clauses becomes two sentences; "one" and "it is … that" only seldom.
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

## Settled terms and findings of earlier pieces (added by the coordinator)

- נדבך "course of masonry"; גויל "undressed stone"; מלבן (of bricks) "mold"; Fundament "foundation"; Mörtel "mortar"; Estrich "plaster floor"; Söller "upper room"; Stockwerk "story".
- Sefaria's address of Tosefta Kelim: "Tosefta Kelim Kamma / Metzia / Batra" (no "Bava"). Krauss's Tosefta numbers for Kelim, Negaim and Oholot often differ from Sefaria's.
- Exodus Rabbah often has a wrong section number in the print: look up the words.
- אריח where Krauss writes "Latte": "lath", Halbziegel "half-brick"; Läufer / Binder "stretcher / header"; Bruchstein "undressed stone"; Quader "squared stone"; Luftziegel "air-dried brick"; Ziegel streichen "to mold bricks"; Sparren "rafter"; Tefach "handbreadth".
- Krauss's Mishnah Bava Metzia "9,7" (clay and bricks in the street) is 10:5.
- Page and line of the Tosefta (Zuckermandel): machine-read text `D:\Claude\judaica\openseforim-scans\scans\loew-references\zuckermandel-tosefta-*_djvu.txt`. Test there a page number that cannot be right.
- Square brackets of the editor Itkin in the German (a diagram described): translate them, short.
- The door (§ 25 and wherever its parts come back): פצים "jamb"; מזוזה "doorpost"; Türsturz "lintel"; upper and lower "threshold"; ציר "pivot"; פותה "socket"; פתחי שמאי "breach doors"; דלת אלמנה "widow door". Hauran (not Ḥaurân).
- The digital text often drops ו or י in Hebrew words (גבתא for גובתא).
- מריש "ring beam"; Mauerfette "wall plate"; Unterzug "girder"; כופת "binder"; Tragbalken "bearing beam".
- "Num 3,1" or "Midr Ps" after the title of a Midrash can carry a false link to the Bible. In the doubts, "note N" counts the note rows from the start of the piece, not the printed number.
- Quarry and stone: מחצב "quarry" (also where Krauss writes "Schacht"); Josephus's ὄρυγμα "shaft"; חצב "quarryman"; סתת "stonemason"; Behauen "dressing"; Spitzhaue "pointed pick"; Hacke "mattock"; גזית "hewn stone";
  אבן פסיפס "ashlar"; Werkstück "dressed stone"; Bruchstein "undressed stone"; Ansichts-, Lager-, Stoßfläche "visible face, bed, joint face".
- Samekh has a rounded foot, final mem a square one. The digital text confuses סתת with חתם, חתנה, מכתת.
- טיט "clay" or "mortar" by the context; חרסית "brick dust"; צרור "gravel"; גיר: Krauss "stucco".
- Before you gloss a rare word, look for the explanation that Krauss gives in another § (search `corpora\krauss-itkin\talmudische-archaeologie.json`).
- Rare words, and ס against כ: Levy's dictionary on disk (`corpora\levy-itkin`) often decides. Tosefta Bava Metzia: look in the Lieberman text. Krauss's Pliny can have the wrong book number.
- Krauss's Tosefta Eruvin 7–9 is ch. 5–6, and ch. 11 is ch. 8, in Sefaria's Lieberman text. תקרה "beams" of the ceiling; מעזיבה "plaster floor"; דיורין "living quarters".
- מרפסת "gallery"; Hohltreppe / לול "enclosed staircase"; Brustwehr "parapet"; Walze (of the roof) "roller".
- ארדיכל "superintendent"; ארכיטקטון "architect"; קבלן "contractor"; משקלת "plumb level"; מטוטלת "plumb bob"; דומוס "course" or "layer".
- "oben" or "o." after a leaf number (67ᵃ oben) is "top of the page", not "above". American spelling (center, paneled, splendor).
- A wrong Bible number in the print: compare the exact spelling, and Radak; there can be one digit too many (38,14 for 38:4). No Hebrew word inside an English gloss.
- Test the section numbers of the Yalkut too. A foreign name that is "not found": search it in corrupt or split forms.
- פסיפס in walls "dressed stone" or "ashlar", in floors "mosaic". The lock (§ 26): מנעול "crossbar"; נגר "slanting bar"; פותחת "staple"; Klappe "clasp"; חפין "teeth" (of the staple), "pegs" (of the key).
- Two of Krauss's Tosefta numbers can be one paragraph on Sefaria: test the line in Zuckermandel's text.
- The digital text can hold a remark by Löw ("* … Löw.") that is not in the print: take it out. Check the order of words and brackets in lines of mixed Hebrew and German on the scan.
- ארובה "hatch"; Falltür "trapdoor"; Fenstergitter "window lattice"; Marienglas "selenite"; ביב "drain"; Mistgrube "manure pit"; עוקה "pit"; Abtritt "privy".
- Krauss's Mishnah Oholot 13 is one number higher than Sefaria's from 13:3 on. In Serto a "comma" with a dot below is the dalath of the next word.
- Link addresses "Tosefta Kelim Bava Metzia" and "Tosefta Kelim Metzia" both work.
- Wirtschaftsgebäude "outbuildings"; יציע "shed", "annex" or "lean-to" by the context; חדות "storage pit"; בית התבן "straw barn".
- Before you correct a number of the print, search the cited page for the key word: Krauss may mean another passage there. "Ibid." after an inserted reference can point to the wrong tractate: name the tractate. Sefaria's Tosefta can differ from Zuckermandel's in wording too.
- רחבה "plaza"; תרביצא "inner courtyard"; קרפיף "terrace" or "rampart" by Krauss's German word.
- Search Zuckermandel's text for a corrupt spelling before you write "not found". "Tanch" with a high section number can be Buber's edition. The digital rows can cut a sentence at "(o.)": the reviewer joins them.
- זיז "cornice" ("ledge" in the Eruvin passages); גזוזטרא "balcony"; גבלית "oriel"; בית שער "gatehouse"; סייד "to whitewash"; כייר "stucco"; Häuseraussatz "leprosy of houses".
- Krauss's Mishnah Bava Metzia 8:8–10 is 8:6–8. "TBb" with a page near 592 is Tosefta Kelim Batra.
- The bed (§ 41): Bettstelle "bedstead"; מלבן "bed frame"; לשונות "posts"; מיזרן "straps"; מסורג "interlaced"; נקליטין "backrest"; כילה "canopied bed"; כר "mattress" or "cushion"; כסת "pillow"; סדין "linen sheet"; מחצלת "mat"; Schemel "step stool".
- When a Bavli reference fails, try the same leaf in another tractate (bMeg 11ᵃ was Yoma 11a). Payne Smith vol. I on disk: PDF page = even column number / 2 + 14.
- A phrase "not found": search it in shorter parts, and with הוו as היו. A suspect Tosefta number: compare Krauss's other citations of the same page and line. Arabic vowel signs in the digital text can be additions: compare the scan.
- טבלא "tray" where it is carried, "table" where it stands (follow Krauss's German); delphica as it is, in italics; תיק "case".
- Tosefta address not found: search Zuckermandel's words at the page and line that Krauss cites, then find those words in Sefaria's text. Letter variants go into the doubts, not into a translator's note.
- Light (§ 44): אבוקה, לפיד "torch"; Gestellampe "lamp on a stand"; Tülle "nozzle"; Schnauze "spout"; פתילה "wick"; Leuchter, פמוט "lampstand"; Kandelaber "candelabrum"; Untersatz "stand"; עששית, פנס "lantern"; Pflock "peg". Kathedra "cathedra"; Schemel at a chair "footstool".
- Sefaria's Tosefta Kelim has other numbers than Krauss's (Batra 1:11–12 = 1:3, 1:14 = 1:4, 7:12 = 7:4; Metzia 10:6 = 10:2). Midrash Tehillim: Buber's sections can differ (78:11 = 78:7).
- "Grube" can be חריץ "trench": open the cited Mishnah. Schrägbalken = נגר, Querbalken = מנעול, outside § 26 too. Gloss an Aramaic phrase from its place in the Talmud, not from Krauss's sentence.
- "Von Heiden gemietet" and the like: open the source to see who lets and who rents. If a gloss can carry the point, write no translator's note.
- תיבה "box"; שידה "chest"; מגדל "cupboard"; מגורה "compartment"; ליזביז "molding". "I A. 409" is "I, note 409".
- Before you call a form of the print a slip, search the cited source. Compare Arabic hamzas with the scan. An unclear "s. o.": search the earlier pieces for the word.
- Fire (§ 51): קסם "splinter" or "chip"; תבן "straw"; קש "stubble"; עצה "stalks"; נעורת "tow"; גפת "pomace"; Ofen "oven"; Herd "stove"; Feuerstatt "fireplace"; כבשן "kiln"; גחלים "coals"; פחם "charcoal"; רמץ "glowing ash"; קטם "hot ash"; אפר "ash".
- Water (§ 50): באר "well"; בור "cistern"; שיח "pit"; Wasserleitung "water conduit"; חוליא "curb"; אוגן "rim"; קילון "well sweep"; דלי "bucket"; חבית "jar"; חצב "vat"; קיתון "pitcher"; כד "water jar"; לקנא "basin"; קנקן "jug"; טפיח "earthenware tub"; אסל "yoke". Maḥoza.
- Cleaning (§ 48): כיבד "sweep"; ריבץ "sprinkle"; הדיח "wash"; מרק "scour"; שטף "rinse". כלי גללים "dung utensils".
- Krauss's own cross-references to later §§ are often a few numbers too low (hot water § 88 = § 89, bath § 86 = § 92, incense § 91 = § 97): look in data/section-names.txt and give the right number with [print: …]. Notes from § 39 on have their own count.
- A passage of the Talmud can run over the leaf: test the next page before "not found". Krauss's own *Lehnwörter* (`corpora\krauss-itkin`) settles damaged loanwords.
- A remark in square brackets by another hand ("[Nein.]", "[Nach dem syr. …]"): look whether it is printed; if not, take it out.
- "Thr R … B." is Lamentations Rabbah by Buber's pages: 21b–40a are chapter 1, 54a–61a chapter 2; do not compare them with leaves of other editions. A Mishnah word "not found": search it with prefixes and suffixes (בעציצו). A gap before a Hebrew word can be a lost letter.
- Oven and stove (§ 52): Backofen "baking oven"; Herd, כירה "stove"; Feuerherd "hearth"; Schmelzofen "smelting furnace"; קמין kamin; טפלה "coating"; כיליא "pedestal"; מוסף "extension"; עטרת "enclosing border"; Vorherd "front piece"; Platte "top plate"; פטפוטין "tripods"; Kessel "cauldron"; לפס "stewpan"; מגריפה "shovel"; Brotfladen "flat loaf"; תנורו של עכנאי "oven of Akhnai".
- When a Tosefta number fails, read Zuckermandel's page and line first: the chapter number may be the misprint. "A. N" without "I" can mean a note of chapter I. A quoted word that the Talmud does not have can be the *Arukh*'s reading (Levy says so).
- Lighting (§ 44): קנדילא "candle"; סבקין "tallow candles"; קרינין "wax candles"; נעורת "tow"; מוחטין "snuff"; מלקחיים "snuffers" or "tongs"; שרגא, בוצינא "lamp"; Postament "pedestal"; Dreifuß "tripod"; Marienglas "selenite".
- Sefaria's numbers: Tosefta Kelim Metzia 1:8 = 1:3; 2:6–7 = 2:4; 3:13 = 3:8; 4:9 = 4:3; 6:7 = 6:3; 8:3–4 = 8:1; 8:5–6 = 8:2; 8:7 = 8:3; Kelim Batra 7:11 = 7:4. Genesis Rabbah 20:4 and 20:16 = 20:7. (Krauss's number stays in the text; only the link's address changes.)
- An unclear reference: search Krauss's parallel passage in volumes II–III (`corpora\krauss-itkin`). Cross-references can be 6 to 9 sections too low (the cook § 62 = § 71). "M" before a tractate can be a slip for "j".
- A suspect leaf letter: test it against Krauss's other citations of the passage (`krauss-itkin`). Open the Midrash when a statement rests on one German word. The verb "rub with chalk" is קרטס, not קרטם.
- Fuel (§ 51): סירים "brushwood"; חבילות "bundles"; חותל "palm-leaf basket"; סופלי "date stones"; גללים "cattle dung"; מגרה "saw"; קופיץ "cleaver"; אוד "charred log" or "poker"; מחתה "fire pan"; רותם "broom". Yerushalmi Shabbat 5c, lines 67–68 = Sefaria 3:1:6–7. The letters כ/ס and ה/ח look alike in this type.
- Water, more: דות "storage pit"; אמת המים "water conduit"; Sammelbecken "collecting basin"; גלגל "wheel"; כרמלית "lane"; רחבה "plaza"; צלוחית "flask".
- Links: Krauss's Tosefta Eruvin 2, 4, 9, 10, 11 = chapters 1, 6, 6, 7, 8 of the text on disk; Tosefta Parah 5:4–5 = 5:3, 5:9 = 5:7. "j" without a tractate means the tractate named just before.
- Baked and boiled food (§ 60): גלוסקין "rolls"; חלות "cakes"; Fladen, רקיק "flat loaf"; חבתים "pancakes"; חררה "ash cake"; פכסמין "rusk"; Mehlspeise "flour dish"; מעשה קדרה "boiled dishes"; Graupen "groats"; Grütze, ערסן "grits"; מקפה "porridge"; טיגין "pan"; עריבה "trough" (a small one "basin"); פינך "bowl"; חליטה "scalded".
- Compare what a midrash says, not only its number: if it says the reverse of Krauss, a translator's note.
- Grain and groats (§§ 53–54): נחתום "baker"; Auskocher "one who keeps a cookshop"; פלטר "dealer"; בעל הבית "householder"; גרוסות "groats makers"; מכתשת, אסיתא "mortar"; מדוך, עלי "pestle"; Untersatz "stand"; ריחים "mill"; רחת "riddle (coarse sieve)"; אבוב "roasting pan"; Graupe, גריסין "groats"; Grütze "grits"; טרגוס "wheat groats"; טיסני "barley groats"; מלילות, Sangen "parched ears"; סלת "fine flour"; מורסן "coarse bran"; סובין "bran". "TTebul Jom" is Tosefta Tevul Yom.
- Mill and flour (§§ 55–56): Handmühle "handmill"; שכב "the lier", רכב "the runner" or "the rider"; אפרכס "hopper"; חמור "trestle"; אצטרוביל "cone"; קלת "bushel"; נפה "sieve"; כברה "riddle"; קמח "ordinary flour"; קיבר "bran flour"; קלי "parched grain"; קופה "tub"; Backtrog "kneading trough".
- Bread (§ 59): ככר "loaf"; פרוסה "broken piece"; פת נקייה "fine bread"; פת קיבר "bran bread"; חיורתא "white flour"; סופגנין "spongy bread"; כיסנין kisnin; פת צנומה "dried-out bread"; פרורין "crumbs"; פרפרת "side dish"; לפת "relish"; מליח "salted food"; דוחן "millet"; Schaubrot "showbread"; כותח kutaḥ. Yerushalmi Challah 2,5 = 2:2 in Sefaria.
- Meat (§ 62): Wildpret "game"; Hirsch "deer"; Reh "roe deer"; Mastvieh "fattened cattle"; Fleischhalle "meat market"; Fleischbank "butcher's stall"; אליה "fat tail"; כחל "udder"; gepökelt "cured"; מליח "salted"; מעשן "smoked"; כבש "pickled"; שלק "scalded"; צלי "roasted"; מבושל "boiled". דייסא "grits".
- Dough and baking (§§ 57–58): שאור "sourdough"; חמץ "leavened bread" or "leavened matter"; Hefe "yeast"; שמרים "wine lees"; עיסה, בצק "dough"; Mehlspeise "boiled flour dish"; Teighebe "dough offering"; עריבה, Backtrog "kneading trough"; אגנא "basin"; דף, נסר "board"; מערוך "rolling pin"; דפוס "mold"; רדה "detach, take out"; Kruste "crust"; מרדה "peel"; Ofenkrücke "oven rake".
- Links: "Tevul Yom" is often linked wrongly to Mishnah Yoma. Sefaria's numbers: Tosefta Kelim Metzia 5:4 = 5:2, 5:5 = 5:3, 3:7 = 3:5; Kelim Kamma 6:6 = 6:2, 7:9 = 7:7, 3:5 = 3:3; Tevul Yom 2:14 = 2:7; Tahorot 9:15 = 9:8; Menachot 7:13 = 7:7; Yadayim 1:10–11 = 1:6; Oholot 13:5 = 13:4. The third number of a Yerushalmi link is often wrong: test it.
- Test Krauss's summary sentences against his own notes. Compare quoted Hebrew with its source too: the print can differ.
- "muß nicht" is "need not". Compare the number of letters of a Hebrew word with the scan: the digital text can lose the first one. Test Yalkut § numbers by the words. Take "[?]" out of the English when the scan settles the reading.
- Fish (§ 63): ציר "fish brine"; מוריים muries; הלמי "salt brine"; צחנה "fish paste"; רוטב "broth"; טרית tarit; חגבים "locusts"; קפריסין "capers"; קפלוטות "leeks"; Fischpastete "fish pie". "I. LÖW No. N" beside a fish means his Fischnamen. Tosefta Avodah Zarah 4:11–12 = 5:6 in Sefaria. The tractate is "Tosefta Oktsin" on disk.
- Sweets and pastry (§ 60): Nachtisch "dessert"; Naschwerk "dainties"; Oblaten "wafers"; Zuckerbäcker "confectioner"; Most "sweet must"; ריהטא, סריקין "noodles"; צפיחית "flat honey cake"; אשישה "flat flour cake"; חלט "scald". Some links to Krauss's Tosefta need "(Lieberman)" in the address.
- Fruit and pulses (§§ 65–66): Johannisbrot "carob"; etrog "citron"; דבילה "fig cake"; גרעין "stone"; עוקץ "stem"; קליפה "peel" (nut "shell", pomegranate "rind"); קטנית "pulses"; טופח "grass pea"; כרשינה "bitter vetch"; פצע "crack"; טבל "dip"; כבש "pickle"; קורדום "mattock" (for wood "axe"). "S-Fschr." is the Sokolow Festschrift. Löw's *Flora* on disk settles plant names. Tosefta Shabbat 12(13):16 = 12:17 in the Lieberman text.
- Compare each page mark [p. N] with the first word of the scanned page; a page that begins with a new paragraph can lack its mark. When Sefaria's Tosefta lacks a word, search Zuckermandel's text. Gloss a disputed term in Krauss's sense; the objection goes in the note.
- Vegetables and spices (§ 67): Rübe "turnip"; Kohl "cabbage"; Kresse "garden cress"; Lauch, קפלוט "leek"; Costus "costus"; Amomum "amomum"; Saflor "safflower"; Saturei "savory"; Ysop "hyssop"; קורנית "origanum"; Raute "rue"; תלתן "fenugreek"; Schwarzkümmel, קצח "black cumin"; Kümmel, כמון "cumin"; שלק here "steamed (stewed)".
- When a halakhah number of the Yerushalmi fails, trust the leaf and search the neighbouring chapters. When Krauss retells a story, open the source.
- Salt and roasting (§§ 69–70): sodomitisches Salz "salt of Sodom"; Steinsalz "rock salt"; Sole "brine"; Pökelfisch "cured fish"; שריף "herb extract"; Spieß "spit"; Rost "gridiron"; Pascha "Passover offering"; geschmort "braised"; versengt "singed"; מלג "scalded". שלק follows Krauss's German in each place: gedämpft "steamed", gebrüht "scalded".
- "Frucht" is often "grain". "oben" after a leaf is "top of the page". סאה is *seah*; "bushel" only for קלת = κόλλαθος. Test the number at the call and at the note separately.
- Tosefta Oktzin: in the address "Tosefta Oktsin", in the text "Oktzin"; its numbers differ. "u." after a leaf is "bottom of the page". gepökelt "cured", gesalzen "salted", for fish too. With two sources before one quotation, see which source carries the statement of the text.
- Krauss cites Zuckermandel's Tosefta: test the wording there, not only in Sefaria's text. עמילן is "amylon". Test a gloss against the note that it refers to.
- When Krauss says who does something, open the passage. "Huzal" (הוצל). *cakes* in his German is probably "biscuits".
- Clothes (§ 75, for the whole chapter III): Kleid "garment", plural "clothes"; Gewand "garment" (of priests "vestment"); Unterkleid "undergarment"; Oberkleid "outer garment"; Hülle, עטיפה "wrap"; Leibwäsche "body linen"; Wäsche "linen"; Mantel, טלית "cloak" (Tallith "tallit"); Überwurf "wrap"; חלוק "shirt"; סדין (worn) "linen undergarment"; אצטלא stola; Staatskleid, גולין, מדא "robe of state"; שק "garment of haircloth"; Schurz, חגרה "loincloth"; Gurt "belt"; Gürtel "girdle"; Sterbekleid "burial garment"; Byssus "byssus"; Musselin "muslin"; גהץ "press"; קפל "fold"; קופסא "box"; vestiarius "keeper of the wardrobe".
- Open the note that a cross-reference names: digits can be transposed (533 for 355). Check in the source what the verb acts on. "Crustumine pear" (as in the Flora).
- Washing (§ 77 h): Walker "fuller"; Wäscher "launderer"; Zeug "cloth"; Linnenzeug "linen". Salt, more: Saline "saltworks"; Schwefel "sulfur"; Alaun "alum"; Pech "pitch"; salinum "saltcellar"; dünsten "stew". Tosefta Menachot 9:15 = 9:5; Avodah Zarah 4(5):13 = 5:6; Mishnah Pesachim 7:1 (2) = 7:2.
- Raw materials (§ 76): Leibrock "tunic"; Fell "skin"; Lederschurz "leather apron"; אודרא "waste wool"; לִבֵּן "make white"; נִפֵּץ "beat"; סורק "carder"; krempeln "card"; מסרק "comb"; Zunft "guild"; Färber "dyer"; אבנט "girdle"; Ziegenhaar "goat hair"; שק (cloth) "haircloth", (thing) "sack"; Filz "felt"; צמר הצור "wool of the rock"; אונין "bundles" of flax; מערוכה "rolling pin"; משרה "retting place"; סרק (flax) "hackle"; Linnen "linen"; צמר גפן "vine wool"; Seidenraupe "silkworm"; halbseiden "half-silk"; Rohseide "raw silk"; Kette, Einschlag "warp, weft"; Bast "bast"; Beit She'an, Gischala, Arbela.
- Vegetables, more: תרדין "chard"; עולשין "endive"; כרפס "celery"; כוסבר "coriander"; גרגר "rocket"; קינרס "artichokes"; קורא "palm heart"; צלף "caper"; אטד "boxthorn"; כמהים "truffles"; כרכום "saffron"; כרויא "caraway"; חלתית "asafetida". "korr." before a Hebrew form can mean "corrupt".
- Pickling and the egg (§§ 73–74): כבש "pickling"; מיחם "saucepan"; Windei "wind egg"; מגולגלת "coagulated"; טרומיטן "still soft at the center"; טרופה "beaten"; חלבון "egg white"; חלמון "yolk"; Milchsatz "sour-milk relish" (כותח). Yerushalmi Terumot 10:10 = 10:6; Tosefta Tevul Yom 2:9 = 2:5, 2:10–11 = 2:6; Tosefta Oktzin 2:15–16 = "Tosefta Oktsin 2:6".
- Tailoring (§ 78): חייט "tailor"; Faden "thread"; Saum "hem"; Besatz "trimming"; Schaufäden "ritual fringes"; זהורית "bright red purple"; תכלת "violet purple"; מחט "needle"; Weberschiffchen "weaver's shuttle"; Kunststickerei "artistic embroidery".
- Clothes, more: גלימא, גולתא "coat"; מעיל "robe"; כתנת "tunic"; קמטרא "clothes case"; תכריך "cover"; מגוד "peg"; סגוס sagum; מטלניות "patches"; Lumpen "rags"; ציפתא "mat"; Purpur (garment) "purple robe"; ברדסין "hooded cloaks". "TBb" with a page near 595 is Tosefta Kelim Batra. Yerushalmi Shabbat 15a = 15:3:2.
- Parts of the garment (§ 80): Leisten "strip"; Troddel "tassel"; Quaste "tuft"; Franse "fringe"; Buntwirkerei "figured weaving"; Halsöffnung "neck opening"; Hohlsaum "hollow hem"; Naht "seam"; Schnur "cord"; Hemd "shirt"; Kittel "smock"; Geldgürtel "money belt"; Amtskleid "official robe"; Scharlach "scarlet". Kunststickerei is "artistic embroidery" everywhere.
- Cooking (§§ 71–72): Kochen "boiling" (in general "cooking"); schmoren "braise"; צמק "shrink"; קדח "burn"; טמן "put away under a covering"; מעשה קדרה "pot dish"; תבשיל "dish"; קדרה "pot"; אילפס "stewpan"; יורה "cauldron"; כסוי "lid"; כף "spoon"; תרווד, זומליסטרון "ladle"; קערה "bowl"; תמחוי "dish"; Weinhülsen "grape skins"; Flachswerg "flax tow"; טבח "cook"; פונדקית "woman innkeeper". Yerushalmi Avodah Zarah 42a = 2:8.
- Making of cloth (§ 77). Dyeing: Waid "woad"; Krapp "madder"; Lack "lac"; Kermeswurm "kermes insect"; Purpurschnecke "purple snail"; ḥillazon; Hyazintpurpur "hyacinth purple"; schillernd "shot"; Abzeichen "badge"; Kleie "bran". Spinning: Wocken "distaff"; Spindel "spindle"; Wirtel "whorl"; Knäuel "ball of thread". Weaving: Webstuhl "loom"; Kettenbaum "warp beam"; Kette, Aufzug "warp"; Einschlag, Eintrag "weft"; Spule "bobbin"; Weberblatt "reed"; Kunstweberei "artistic weaving"; Vorhang "curtain"; Teppich "carpet"; golddurchwirkt "interwoven with gold". Fulling: Walkergrube "fulling pit"; rauhen "nap"; Walkerdistel "fuller's teasel"; Schwefeln "sulfuring"; Schere "shears"; Presse "press"; Appretur "finishing"; נתר "nitrum"; בורית borit; Walkererde "fuller's earth"; Seife "soap"; Lauge "lye".
- Dress (§ 79): Tracht "costume"; Anzug "outfit"; Zipfel "corners"; Verbrämung "border"; Trauerkleider "mourning clothes"; Ankleider "dresser"; סרבלא "cloak"; רבב "stain". Mishnah Shabbat 16:5 (all that he can put on) = 16:4.
- Compare spaced type (emphasis) with the scan: the German file misses some. A Yerushalmi link needs Sefaria's segment, not Krauss's halakhah.
- Sewing (§ 78), more: heften "tack"; Heftel, Spange "clasp"; Stich "stitch"; Riß "tear"; Fleck, מטלית "patch"; Einfassung "binding"; Aufschlag "cuff"; מספרת "scissors"; Riemer "strap makers"; חפת "undersleeve". Tosefta Shabbat, Yoma and Pesachim need "(Lieberman)" in the address.
- "unten", "u." after a leaf or page number: "bottom of the page", never "below". ביצה קלה "an easily cooked egg"; מצטמק ויפה לו "it shrinks and this improves it"; מיחם by Krauss's German (kettle, saucepan).
- שומנית "rocambole" (Löw). Krauss's forward § numbers can be one too low: test them. See who speaks in the Bavli parallel before you name the rabbi.
- Outer garments (§ 82), by Krauss's German: Rock "coat"; Mantel "cloak"; Umwurf, Überwurf "wrap"; סודר "cloth"; Schnelläufer "couriers"; Prachtkleid "splendid garment"; Sterbegewand "burial garment"; paenula, sagum, birrus, colobium, stola, abolla in italics; "dalmatic", "himation", "chlamys", "peplum". רדיד "a wide outer garment for women". "selten" is "rarely", not "occasionally". Moed Katan 23a [print: 23b].
- Before you restore a note call, look for its note on the notes page.
- When Krauss lists examples from the Tosefta, read the whole sentence there. The digital text adds vowel points that the print does not have.
- The list of 18 garments (§ 81; "Grundstelle" = "the basic passage", Shabbat 120a / Yerushalmi 16:5:2): אונקלי "smock"; צלצל "band"; פונדא "money belt"; פיליון "felt cap"; מעפורת "shawl"; אברקין, מכנסים "breeches"; סודר "kerchief" (as Schweißtuch "sweat cloth"); פרגוד "bordered cloak", "curtain"; פסיקיא "breast sash"; כמתא "cap"; צניפות "turbans"; Handschuhe "gloves"; Schamschurz "loincloth".
- The girdle (§ 83): Gürtel "girdle"; Gurt "belt"; Schurz "loincloth"; Leibbinde (סינר) "body band"; Binde (פסיקיא) "band"; Mieder "bodice"; Schärpe "sash"; Schnallen "buckles"; Fibeln "fibulae"; Geldkatze "money belt"; Karmesin "crimson"; durchbrochen "openwork"; כבלים "belly fetters".
- Headgear (§ 85): Kopfbedeckung "headgear"; Kopfbund "head wrap"; Kopftuch, כפה "headcloth"; Kopfbinde "fillet"; Kranz, עטרה "wreath"; Krone, כלילא "crown"; Kapuze "hood"; Stirnblech, ציץ "forehead plate"; Stirnband, שביס, טוטפת "forehead band"; Haarnetz, שבכה "hairnet"; Schleier "veil"; Flor "gauze"; Beschläge "mounts".
- Shoes (§ 84): סנדלר "sandal maker"; Leisten, אימום "last"; Sohle "sole"; Absatz "heel"; Oberleder "upper"; Riemen, רצועה "strap"; Bänder, תרסיות "ties"; סנדל "sandal"; מנעל "shoe"; Stiefel "boot"; Pantoffel "slipper"; סנדל המסומר "sandal studded with nails"; ערדלין, אנפיליא "socks"; Beinschienen "greaves"; Handschuh "glove".
- Hair (§ 86): Haarschopf, בלורית "tuft of hair"; Haarzopf, ציצית "pigtail"; Flechte "plait"; Zopf "braid"; Locke "lock"; Perücke "wig"; Lippenbart "mustache"; Rasiermesser "razor"; Schermesser (מספריים, forfex) "shears"; Pinzette "tweezers"; Nitron "nitrum"; Kušäer "Cushites".
- Letters: ḥet has a long left leg, he a short one; bet has a heel at the lower right, kaf has none. Two Hebrew quotations joined by "u." may be reversed in the digital text. Test each page mark [p. N] on the scan: the digital mark can be some words too early.
- The garments (§ 82): Beinkleider "breeches"; Unterhosen "drawers"; Hosen "trousers"; Überwurf, Umwurf "wrap"; Mantel, סרבל, גולתא "cloak"; Rock "coat"; סדין "linen garment"; מטפחת "wrapping cloth"; Gebetmantel "prayer cloak"; Zipfel "corners"; Schaufäden "ritual fringes"; Zeug "cloth"; Stoff "material"; שק "haircloth"; *cilicium* "goat's-hair cloth"; Prachtkleid "splendid garment"; Leichengewand "garment for the dead". Italic: *paenula, sagum, birrus, stola, abolla*; roman type: toga, himation, chlamys, tallit.
- § 88: der volle Staat einer Frau (24 Stücke, also § 87) "a woman's full finery"; Schmuck "adornment", Schmuckstücke "jewelry"; Gelehrtenstand "class of scholars"; Körperpflege "care of the body".
- § 81 (settled by Krauss's own explanations in § 82): פמלנייה "short breeches"; אפרקסין "undershirt"; מקטורין "breast band" or "outer coat" (Oberrock); שני אבריקין "two breeches"; Schnelläufer "couriers". For a rare garment look for Krauss's own definition in § 82. References: trust the leaf over the halakhah number ("jChag 2,1, 78d" is 3:1).
- Washing (§ 89): Waschungen "washing"; עריבת הרגלים "foot trough"; מיחם "saucepan"; יורה "cauldron"; קומקמוס "pot"; דודי "kettles"; Natron "nitrum"; Kleie "bran"; Trester, כוספא "pomace"; Spezereien "spices"; laues Wasser "lukewarm water"; סמרטוט "rag"; ספוג "sponge"; גמי "bast"; Augensalbe "eye salve"; מלוגמא "emollient"; מים מגולין "water left uncovered"; Heiden "pagans". In chapter IV the notes start again at 1.
- Jewelry (§ 87): Putzsachen "toilet articles"; עיר של זהב "golden city"; Siegelring "signet ring"; Spange "clasp"; Halskette "necklace"; חבק "looped band"; Ohrgehänge "ear pendant"; Armband "bracelet"; Armspange "bangle"; Fußband "anklet"; Fußschelle "ankle ring"; Kapsel "capsule"; טבלה "tablet"; קלמרין "writing case"; Abzeichen "badge"; Öse "eyelet"; זוג "bell"; Knopf (חליות) "bead".
- Baths (§ 90): Vollbad "full bath"; Tauchbad, טבילה "immersion (bath)"; מקוה "ritual bath"; Badevorrichtung "bathing facility"; Bäderanlage "bathing establishment"; Hausbad "domestic bath"; מעיין "spring"; זוחלין "flowing water"; נוטפין "dripping water"; שאובין "drawn water"; בור "cistern"; שיח "pit"; מערה "cave"; באר "well"; ברכה "pool"; תלם "channel"; סכר "dam"; אשלג "soap"; טובלי שחרית "morning bathers"; Krauss's book *Badewesen* keeps its title.
- § 83: "שבים" beside שבכה is שביס. Test the § numbers of cross-references. Bold in the digital text need not be spaced in print.
- § 87 notes: נזמים alone "earrings", but נזמים in Mishnah Shabbat 6:1 "nose rings"; Schminke "paint"; Pomade "pomade"; Perlencollier "pearl necklace"; צמיד "bracelet"; שירין "arm chains"; Mauerkrone "mural crown"; Siegelstein "seal stone"; אבן טובה "precious stone"; מרגלית "pearl"; כסיתא "coral"; אלמוג "sandalwood"; Kassette "box"; Kästchen "casket"; Futteral "case"; קמיע "amulet"; רוכלין "spice peddlers". Yerushalmi Shabbat 6, 8b in Sefaria: line 35 = 6:3:3; 49-53 = 6:4:3; 57-62 = 6:4:4; 73 = 6:5:2.
- Springs (§ 91): Heilquelle "medicinal spring"; Therme "hot spring"; warme Quelle "warm spring"; Warmbad "warm bath"; Badeort "bathing resort"; Becken, אמבטי "basin" ("pool" is ברכה); Spalte, בלועה "cleft"; Jordanspalte "Jordan rift"; Hautausschlag, חטטין "skin eruption"; מי דקלין "tree water"; Mirjams-Brunnen "Miriam's well". Names: Callirrhoe, Baaras, Ammathus, Paneas, al-Idrisi. The printed "jSabb" can stand for Yerushalmi Berakhot.
- § 84 notes: סולייס *solea*; עקלגסים *caligae*; חוטם "nose"; אזנים "eyelets"; חבט "loop"; שנץ "lace"; טס "plate"; שעם "cork"; סיב "fibers"; Professionist "craftsman". The note numbers 670-695 stand twice in the print: "A. 670-695" can mean either note. Sefaria: "Tosefta Kelim Batra", not "Kelim Bava Batra".
- The bathhouse (§ 93): Warmbad, מרחץ "warm bath"; Badehaus "bathhouse"; דימוסיות "public baths"; פריבטאות "private baths"; Bademeister, בלן "bathhouse keeper"; Badediener "attendant"; Badegast "bather"; *olearius*; Heizer "stoker"; ספג "dryer"; Pächter "lessee"; Badegeld "bath fee"; אסימון "token"; Badewäsche "bath linen"; Marmorwanne "marble tub"; קנקילן "lattice"; Zusammenbaden "mixed bathing"; בית המים "urinal". Yerushalmi Bava Batra 14c (sale of a bath) = 4:6:2 in Sefaria; Berakhot 4c 45-49 = 2:3:10.
- He or ḥet: enlarge about 7 times; the left leg of ḥet touches the bar. Pointed Hebrew in the digital text can have wrong vowels.
- Before you write that a word is not on a cited page, read the whole page and search single words: a phrase can be split (Shabbat 95a). "zunächst" is often "in the first place", not "at first".
- Look for a missing [p. N] where a page begins with a new note. The digital text confuses kaf and bet, dalet and resh: compare *Lehnwörter*. Books of the Bible with an Arabic number: "1 Kings", "2 Samuel".
- "Avot DeRabbi Natan, Recension B" is on disk. When Krauss names a Midrash without a verse, search the whole book.
- נִגָּרִין "water channels"; Baderaum "bathing area". In the translator's notes write a reference in words, without a tag <a r>. For a link to the Tosefta find the page and line in Zuckermandel first.
- § 86 notes: גודלת "woman hair-plaiter"; פאה נכרית "false hair", "wig"; קווצות "locks"; פרע, סתר of the hair "undo", not "uncover"; גרע "bloodletter"; מעפורת "barber's cape"; לונטית "linen cloth"; מנוול "unkempt"; קרח "baldhead"; זלדקן "thin-bearded"; שק "haircloth"; אליתוע "spurge".
- The warm bath (§ 92): äußerer Raum "outer room"; Heizraum "furnace room"; Schwitzraum "sweating room"; Wölbung, כיפה "vault"; Säulenhalle "colonnade"; Torhüter, אבולאי "gatekeepers"; Badewanne, אמבטי "bathtub"; Wanne "tub"; *embate*; Sammelbecken "collecting basin"; סילון "pipe"; צנור *tzinor*; Leitung "conduit"; השקה "bring into contact"; קמין "furnace"; Hypokausis "hypocaust"; נסרים "boards"; ספסלין "benches"; וילאות "curtains"; Latin names of the rooms in italics (*tepidarium*).
- Krauss corrects volume I in places of volumes II and III: search there for a hard word (ארגניטין "mountebank", vol. III § 251).
- Check cross-references ("s. A. …") by their subject: damaged digits mislead. "ib." may point to the source before last. Compare the order of Hebrew "A = B" with the scan.
- Bathing customs (§§ 94-95): פרכיטא "pourer"; מגרדת "scraper"; סכניתא "bathing hood"; אלונטית "towel"; ἐπικάρσιον "undershirt"; Sänfte "litter"; Badmarke "bath token"; Abtritt "privy"; חפיפה "cleaning of the head"; פספס "thin out"; Öl mit Wein "oil wine". Sefaria: Yerushalmi Shabbat 6a = 3:3:7-11; Sheviit 38a = 8:2:5; Derekh Eretz Rabbah 10 is divided into 10:1-5.
- Gloss a quoted phrase from its passage: who speaks, who acts. No Hebrew word inside an English gloss. Test the third number of each Yerushalmi link. Compare a word that Krauss quotes in two notes with both places on the scan.
- Ointments and spices (§§ 96-100): Salbe "ointment"; Salben "anointing"; Salböl "anointing oil"; Arome "aromatics"; Parfüm "perfume"; שמן ערב "perfumed oil"; Enthaarungsmittel "depilatories"; Balsamstrauch "balsam shrub"; אפרסמון "balsam oil"; אפובלסמון "opobalsamum"; קטף *kataf*; צרי *tsori*; מור "myrrh"; Moschus "musk"; בדלח *bdellium*; נרד "nard"; פולייטון *foliatum*; כופר "henna"; לוטם *ladanum* (with mem); Räucherwerk "incense"; Spezereien "spices"; רוכל "spice peddler"; Gewürzhändler "spice dealer"; Augenschminke "eye paint"; Zahnpulver "tooth powder"; מכחול "paint stick"; אספלנית "plaster".
- Paints and incense (§§ 97-98): *koḥl*, "galena", "stibium", "red lead", *syricum*, "white lead"; פרכס "touch up"; מוגמרות "substances for burning"; "censer", "onycha", "storax gum", "galbanum", "costus". סרק, פיקס, פרכס stay in Hebrew where Krauss discusses the word.
- ח/ה and ם/ס can hardly be told apart in the note type: decide by the source text. Put the link address (<a r>) also on the English reference when the German one has an address: a plain Tosefta or Yerushalmi leaf number often gets no link.
- Before a fix, see on the scan which of two words is wrong. Name the person when "he" is unclear.
- Remedies (§§ 104-106): Heilstoffe "remedies"; Arzneimittel "medicines"; סם "drug"; Theriak "theriac"; Latwerge "electuary"; Dreckapotheke "filth pharmacy"; מלוגמא "poultice"; רטיה "dressing"; אספלנית "plaster"; אומן "barber-surgeon"; קילור "eye salve" / "collyrium"; Heißhunger "ravenous hunger"; Bräune "diphtheria"; Gelbsucht "jaundice"; Bleichsucht "chlorosis"; Auszehrung "consumption"; Hautausschlag "skin eruption"; יברוחא "mandrake"; כשותא "dodder"; גילויא "water left uncovered".
- Read on past a quoted phrase: the next clause can reverse the sense that Krauss gives it. The third number of a Yerushalmi address in the digital text is often one or two segments off.
- Before a note says that Krauss misreads the Tosefta, check Zuckermandel's text (Sefaria has often Lieberman's). Test every forward § number by its subject. Look for the quoted words in neighbouring Yerushalmi segments.
- Compare a doubtful final letter with a sure samekh nearby, at 10x. A Mishnah passage cited by its Bavli leaf can be missing from Sefaria's Bavli: link the Mishnah.
- "II A. 132" means chapter II, note 132 (of volume I), not volume II. Test forward § numbers by their subject, also into volume II.
- Classical authors take points (Pliny 12.54). "A." before a surname can be an initial. פטם "spice blender"; Umschlag "poultice"; Mutter-Zimmet "cassia".
- Illnesses (§ 104): Star "cataract"; Rotlauf "erysipelas"; Schnupfen "head cold"; Seitenstechen "stitch in the side"; Gicht "gout"; Scharbock "scurvy"; בולמוס "ravenous hunger"; Wassersucht "dropsy"; Krätze "itch"; Grind "scab"; Aussatz "leprosy"; חזזית "lichen"; ראתן *raatan*; Schiene "splint"; Sympathiekuren "sympathetic cures". Sefaria: Yerushalmi Shabbat 14d = 14:4:5-6, leaf 8c = 6:5:3 to 6:9:8; Tosefta Terumot 9:12, 9:14 = 9:11.
- Physicians and cures (§§ 106-108): Verband (רטיה, אגד) "dressing"; Dekokt "decoction"; Aufguß "infusion"; Pelotte "truss pad"; כתיתין "breadcrumbs"; ליחה "pus"; גלד "scab"; נרתיק "box"; אזמל "knife"; כלבה "forceps"; עדק "syringe"; אומן "barber-surgeon"; Zunft "guild". Sefaria: Tosefta Oholot 2:6 = 2:4; Kelim Metzia 2:9 = 2:4.
- Read the whole passage before writing "tells of" (it can be a supposed case). Test the leaf before and after a printed one. Put [print: ...] directly after the corrected word, before the gloss.
- **§ 109 begins volume II** (scans v2-p...). In volume II a bare "S. 245" is volume II; volume I is always named. A bare "Preuss" in chapter V A is his *Schwangerschaft* (note 1 of § 109). Family (§ 109): Fehlgeburt "miscarriage"; Frühgeburt "premature birth"; בן קיימא "viable child"; עובר "embryo"; שליא "afterbirth"; Gelüste "cravings"; Klapperstein "eaglestone"; Wochenbett "confinement". Sefaria: Tosefta Niddah 1:7 = 1:4, 2:6 = 2:4; Oholot 16:13 = 16:6; Yerushalmi Niddah 49b = 1:3:7.
- Birth and infancy (§§ 110-112): Windeln "swaddling bands"; Wickelkleider "swaddling clothes"; Wiege "cradle"; Kinderbett "crib"; Amme "wet nurse"; Hebamme "midwife"; Findling "foundling"; כוס של עיקרין "cup of roots"; Lamentations Rabbah 1:16 = 1:51 in Sefaria.
- Nursing and circumcision (§§ 112-113): Säugen "nursing"; Säugling "infant"; Entwöhnen "weaning"; Beschneidung "circumcision"; מוהל "circumciser"; סנדיקוס "godfather"; שבוע הבן "the week of the son"; פדיון הבן "redemption of the firstborn son"; Pädagog "tutor". Sefaria: Tosefta Niddah 2:2 = 2:1, 2:4-5 = 2:3, 2:7 = 2:5.
- Parents and children (§§ 114-115): Kindererziehung "bringing up children"; Rute, Stock (שבט) "stick"; Riemen (רצועה) "strap"; Pantoffel "slipper"; תרבות רעה "bad ways"; Bann "ban"; Synode "synod". Spellings: Abaye, Memucan.
- Search the key word on the leaves before and after: Krauss is often one side off. "An zweiter Stelle" can mean "as a second explanation". Bräune = "diphtheria"; Krätze "itch".
- Childbirth (§ 110): Wehen "labor pains"; Kreißende "woman in labor"; Wöchnerin "woman in childbed"; משבר "birthing chair"; Kaiserschnitt "cesarean section"; פתיחת הקבר "the opening of the grave"; Fontanelle "fontanel"; Nabelschnur "navel cord".
- Betrothal and wedding (§§ 119-122): Verlobung (Erusin) "betrothal"; Heimführung "bringing home"; Hochzeitsmahl "wedding feast"; ברכת חתנים "bridegrooms' blessing"; Brautführer "groomsman"; חופה "bridal chamber"; שליח "agent"; Ausstattung "trousseau"; Scheidebrief "bill of divorce"; "ketubah". Sefaria: Yerushalmi Ketubot 24d = 1:1:7; Taanit 69b = 4:6:2.
- Maturity and courtship (§§ 116-118): Lebensalter "ages of life"; בוגרת "mature girl"; minorenn "minor"; Ehewerbung "courtship"; שדכן "matchmaker"; Hagestolz "old bachelor"; מיאון "refusal"; שושבין "groomsman". Sefaria: Tosefta Niddah 1:6 = 1:4, 6:3 = 6:2, 6:4 = 6:3.
- Rank and descent (§ 119): Familienreinheit "purity of family"; Mißheirat "misalliance"; Ehehindernis "impediment to marriage"; צרה "rival wife"; Witwengeld "marriage settlement"; Scheidung "divorce"; Synagogenhaupt "head of a synagogue"; Patriarchenhaus "house of the patriarch". Ruth Rabbah: Krauss cites by verse (3:10 = 6:2, 4:7 = 7:11). *JE* is written *Jewish Encyclopedia*.
- Names (§ 114): Namengebung "naming"; Rufname "personal name"; Koseform "pet form"; חניכה "by-name"; Spottname "nickname of mockery"; פלוני "so-and-so". "Shimon" for sages, "Simeon" for the biblical name, "Simon" for Maccabees and high priests. neuhebräisch "rabbinic Hebrew".
- Krauss repeats his own wrong leaf numbers: a second citation by him is no proof. שפיר is "placenta" in Krauss (§§ 109, 111).
- Einrenken "setting of the limbs"; "denarius", not "denar". No Hebrew inside an English gloss, also when you explain an abbreviation.
- For the Tosefta of Nashim and the Bavot try "(Lieberman)" with Krauss's own number first. Before "[print: ...]", read the printed passage for each part of the statement: it can be right. גער "rebuke"; "Joshua b. Korḥah".
- פסק ליתן means "to agree to give", not "to stop". Open the note that a cross-reference names before you call it a misprint; look for Krauss's own explanation of a loanword in volume I before you write a note.
- A bare "III A. N" in volume II means chapter III, note N, in volume I.
- Wedding (§ 121): אפיריון "litter"; עטרה "wreath"; Hochzeitszug "wedding procession"; סבלונות "presents"; קליות "parched ears"; בית חתנות "wedding house"; אירוס "metal bell"; טבלא "drum". Mishnah Sotah 9:17 = 9:14 in Sefaria.
- If a cited page lacks the name, try a tractate with a similar abbreviation (Berakh / Bekhor). דרכי האמורי "ways of the Amorites".
- Marriage deed (§§ 122-125): Mitgift "dowry"; Heiratsgut "marriage settlement"; Heiratsurkunde "marriage deed"; מלוג "of usufruct"; צאן ברזל "iron flock"; Rechtsbuch "Syro-Roman lawbook"; גננא "bridal bower"; צניעות "modesty"; Chaberim *ḥaverim*. עדים in Niddah are examination cloths.
- Search an Aramaic phrase also by single words and in other spellings. If a halakhah number is wrong, test the leaf too.
- "Sifre Deuteronomy § N", not "Sifrei". Read on past a quoted parable: its application can reverse the sense. Descent: ממזרים "bastards [*mamzerim*]"; חללים "profaned [*ḥalalim*]"; שתוקי "silenced ones"; "Beram".
- `<a r="plain:...">` gives a reference without a link (for a passage that Sefaria does not have). Test "o. S." in volume II: the page can come later.
- "RN" = Nathan of Rome. "A = B" between two Hebrew words: check the order on the scan (the digital text often reverses it).
- Divorce (§§ 124-125): "bill of divorce (*get*)"; גרש "drive out"; עריות "forbidden unions"; *sotah* "suspected wife"; אפיטרופוס "guardian". "ib." after a wrong tractate name repeats the error.
- Tosefta Ketubot 5:9 and chapters 12-13 fit only "Tosefta Ketubot (Lieberman)". "L 35" beside the Syro-Roman lawbook is a manuscript, not Levy.
- "§ N" can be a slip for "S. N": test the page too. Volume III sometimes revises volume II (music: § 249). Journals: *ZDPV*, *MGWJ*, not the full titles.
- Burial (§§ 126-133): Agonie "death throes"; תכריכין "burial garments"; נוול "disfigurement"; Bahre "bier"; Sarg "coffin"; Totenklage "lament for the dead"; צרדא "coarse garment"; זוודתא "provisions for the journey".
- גלוסקום / דלוסקום (γλωσσόκομον) end in a true final mem. כליבה "frame"; *dargesh*; מת מצוה "unattended corpse"; שריפה for kings "burning", not cremation; פנקס "account book"; "exilarch".
- Slaves (§§ 134-138): "Hebrew slave", "slave woman", "maidservant", "hired workers" (Lohnarbeiter), "deed of sale", אונאה "overreaching", סמפון "defect that annuls a sale", "ransom"; ציון "marker", נפש "monument".
- Funeral (§§ 130-132): "funeral procession", אונן/אבל "mourner", "wailing women", קלוס "praise", "dirge", "funeral oration/orator", "bier-bearers", "burial society", "rending", "double line", "mourners' blessing", "funeral feast".
- Tombs (§§ 131-133): כוך "niche (*kukh*)"; גולל "stone block (*golel*)"; דופק "supporting stone (*dofek*)"; בית הפרס "field of bones"; "family tomb", "shaft / sunken / bench / trough grave", "gathering of the bones", "overturning of the beds". Tosefta Oholot 15-17: other numbers in Sefaria.
- לבו גס ב־ "be (too) familiar with". For the Tosefta search Zuckermandel in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\openseforim-scans\scans\loew-references\zuckermandel-tosefta-1_djvu.txt` (also -2, -3).
- Animals (§§ 141-157): Kleinvieh "small cattle"; Rind "cattle / ox / cow" by context; צמד "team"; Kolone "tenant farmer"; סנטר "field guard". Mishnah Bekhorot 4: Krauss counts one more than Sefaria.
- Labor (§§ 136-140): Wirt "farmer" (§ 138: the landowner who works his land), Gutsherr "landowner", Großbauer "large farmer", Hausherr "householder", Kleinpächter "small tenant", Kolone "tenant farmer", קבלן "contractor", Tagelöhner "day laborer", Lohnarbeiter "hired worker", Freibrief "deed of manumission". "bh." = biblical Hebrew.
- Morgengabe "morning gift"; biblical מהר "bride price"; סבלונות "presents"; Rivalin "rival wife". Look for number ranges in the notes ("351-5") before you report missing notes.
- "L. LÖW" is Leopold Löw, not Levy (L). An impossible Yerushalmi leaf may be repeated from the neighboring reference.
- "sehr zahlreich" is no superlative ("in very large numbers"). Read Zuckermandel before a note names only Lieberman.
- The digital text confuses final pe and qof, and vowel points: check names on the scan.
- Sefaria's Genesis Rabbah can join sections: read the section before too. If a page seems not to fit, open Rashi and the *Arukh* entry that Krauss cites. "Shekhantziv", "Harpanya".
- Sklavin "slave woman"; "male and female slaves" only for the pair. Read the passage before you gloss a Hebrew fragment.
- "corr." before a Hebrew form can mean "corrupted". `corpora\pesikta-buber\buber_page_map.csv` turns Pesikta leaves into sections; test Tosefta words in Zuckermandel at the printed page and line.
- "16,1" or "17,1" can have lost its last digit: check Zuckermandel's page and line (the PDF shows halakhah numbers that its text file garbles). A page number that does not fit may lack "vol. I": search by subject.
- Harness (§ 150): קטרב "carriage bar"; אפסר "halter"; טרסקל "nosebag"; מרדעת "coarse blanket"; חבק "girth"; אוכף "packsaddle/saddle"; זוג "bell"; לוגדקוס (λυκαονικός, final samekh).
- Hebrew items separated by a stop in a German line are read left to right, item by item. Check an unknown כפר as a place name.
- "Reibwunde" is a chafing sore. ח/ה: check חתול/התול on the scan. A gematria or gloss "in the Talmud" may be in Tosafot.
- Hunting (§§ 154-157): מדף "drop board"; ביברין "enclosure"; Reuse "fish trap"; Schlagnetz "clap net"; Leimrute "limed twig"; Lockvogel "decoy bird"; "Sea of Tiberias"; "Acre".
- Stables, dairy, bees (§§ 152-153): רפת "cattle shed"; דיר "fold"; סהר "enclosure"; רבקה "fattening stall"; אבוס "manger" (final samekh); מסו "rennet"; קים "whey"; כוורת "beehive"; נחיל "swarm".
- Herds, poultry (§§ 154-155): Hirt "herdsman" ("shepherd" with sheep), Leithammel "bellwether", Trift "open pasture", Taubenschlag "dovecote", Hühnersteige "poultry roost", Brieftauben "carrier pigeons", Marder "marten".
- סימלונין "yoke bars" (Jochstangen). Test whose words a Hebrew phrase after "s. Bert." is. Lamentations Rabbah links have two levels (1:14).
- Fields (§§ 162-167): חריץ "trench"; נעיצין "ditches"; תל "mound"; מדרגות "terraces"; נקעים "fissures"; סקל "clear away stones"; קוץ "clear of thorns"; Humus "humus". Yerushalmi Shabbat 9d-10a (labors under "plowing") = 7:2:19.
- Festivals: Wochenfest, Pfingsten "Shavuot"; Laubhüttenfest "Sukkot"; Passah "Passover". Rain: רביעה / Erguß "soaking rain" (first, second, third soaking rain), Berieselung "watering", שטף "rain that rushes over the earth", Frühregen "early rain". A Bavli "parallel" to the Tosefta may lack the quoted term: open it.
- Land (§§ 158-164): הר "hill country"; שפלה "low hills"; בקעה "valley plain"; טרשים "stony fields"; עידית/בינונית/זיבורית "excellent/medium/poor"; אנטליא "pumping machine"; קילון "well sweep"; "rain-fed field", "irrigated field", "water channel".
- A bare Hebrew word may be a verb: search its inflected forms before you gloss it. Before a note against Krauss, read the Yerushalmi parallel. Tosefta Demai: match the words, not the number.
- Manure (§ 165): Dünger "manure"; Mist, Dung "dung"; אשפתות "dung heaps"; Mergel "marl"; Ölschaum "scum of oil"; Häcksel "chaff"; tools after the German: Karst "hoe", Hacke "mattock", Schaufel "shovel", Spaten "spade". Tosefta Avodah Zarah 6 = 7 in Sefaria.
- Yerushalmi Berakhot 14a (rain) = 9:2:20-24 in Sefaria.
- Test that a corrected link address exists in the text on disk. "Esth R" can be cited by verse or by section.
- Before you guess at an impossible leaf, search the other places where Krauss cites it ("bNedar 96b" stands in § 162 and § 182). Vowel points in the digital text can turn a noun into a verb: compare them with the scan.
- When Sefaria lacks a Tosefta word, search the text of Zuckermandel. חיה beside בהמה is "wild animals".
- A bare "II A. 59" is "chapter II, note 59".
- שק as cloth is "haircloth".
- Test a page mark also where a page begins with a new paragraph. Hebrew pairs joined by "=": read them on the scan, left to right.
- Sowing (§ 167): "broadcast sowing", "seed drill", משר "strip", גובל "boundary bank", "darnel", "squill" (חצוב in note 20). "Agg." are the older editions: test also the Tosefta file without "(Lieberman)". Vogelstein, from whom Krauss takes many references, is on disk: D:\Claude\judaica\openseforim-scans\scans\loew-references\vogelstein-landwirtschaft-1894_djvu.txt. Rost in the fields is "rust". "Yoke" is a measure of land.
- Crops (§ 168): "emmer", "foxtail millet", "woad", ניר "broken-up land", שלף "stubble land", בור "fallow land", קרחת "bald patch", "two-field system", "crop rotation". Tosefta Avodah Zarah 6:1 = Sefaria 7:1.
- Plow and tools (§ 166): Sterze "plow handle", Grindel "plow beam", Schar "plowshare", Kolter "coulter", Streichbrett "moldboard", Ochsenstachel "ox goad", Karst (מעדר) "hoe", קרדום "mattock", מרא "spade", דקר "pick", מארופה "shovel", Egge "harrow", Furche "furrow", מענה "plowing strip".
- "allein" can belong to the object, not to the subject. Read the cited passage before you accept a place name (Naveh, not Nineveh).
- Harvest, threshing (§§ 170-171): גדיש "stack"; "threshing floor, board, sledge, roller, wagon"; Flegel "flail"; רחת "winnowing shovel"; כברה "riddle"; נפה "sieve"; מוץ "chaff"; תבן "chopped straw"; קש "stubble"; גבבה "raked stubble"; כרי, ערמה "heap"; Rechen "rake".
- "A = B" pairs of the finished sections up to § 157 were all compared with the scan on 27-Dec-2026 (17 of 226 were reversed).
- For a hard Mishnah phrase open the code of Maimonides too. An odd "1." can be "l." (read). Test classical references in Vogelstein.
- Vegetables (§ 173): "bed", Damm "ridge", קנב "trim", "chard", "rocket", "snake cucumber", "safflower", "pulses", "garden seeds". Tosefta Makhshirin 3:8 = 3:4, 3:9-10 = 3:5 in Sefaria.
- Storage (§ 172): אוצר "storehouse", מגורה "compartment", חדות "grain pit", אפותיקי "depot", יציע "annex", עליה "upper room", מוקצה "storage yard". Chapter VI has a note 275a. "Agg." = editions.
- Harvest (§ 170): Garbe "sheaf", Schwaden "swath", Garbenbinder "sheaf binder", אומן "strip", שחת "green fodder", חרמש and מגל "sickle".
- Krauss: שבולת שועל "foxtail millet" (Kolbenhirse) and שיפון "oats" (Hafer) in §§ 167-168; always follow his German. A link must point to the segment with the cited words.
- Trees and reeds (§§ 174-175): Schilf "reeds", Röhricht "reed bed", Binsen "rushes", Riedgras "sedge", Baumfeld "tree field", Weinfeld "vine field", Baumgarten "tree garden", פרדס "park" (text), Setzling "seedling", Pächter "tenant".
- A reference that Krauss repeats from an earlier note can repeat its error: test it again.
- Care of trees (§ 176): Pfropfreis "scion", Ableger "layer", Baumschule "nursery", עוגה "watering basin", Laube "arbor", החליק "thin out", קטם "cut back", פגין "young fruit", בוסר "unripe grapes".
- Garbenhaufen "shocks" (§§ 170-171). Read the whole Talmud passage before you gloss a shortened quotation.
- Read the addenda of Fleischer in Levy before you call a form a slip. אפונים הגמלונים "large chickpeas"; שיפה "cattail". A gloss of a quotation with an ellipsis must keep the sense of the words left out.
- Compare Hebrew pairs that a comma separates with the scan too (they can be reversed). Check page marks to the word. For a missing leaf letter, search the other places where Krauss cites the same leaf.
- When a Talmud word is "not found", look in Levy: Krauss may cite a variant of the Arukh. Gloss a legal term from the parallel passage, not word for word.
- Remarks of Löw in brackets are written "[?? Löw]".
- Vessels (all sections): Faß / חבית "jar" (large clay jar; "large jar" beside Krug), Krug / כד, קנקן "jug", Zuber / חצב "vat", Kübel "tub", Schlauch "wineskin", Spund / מגופה "stopper", Kelter "winepress", verpicht "coated with pitch", Heber "siphon"; "cask" or "barrel" only for wood. Tosefta Avodah Zarah 7:13 = 8:5, 4:10 = 5:4; Kelim Kamma 7:7-8 = 7:6, 7:11 = 7:7 in Sefaria.
- Winepress (§§ 183-184): "upper vat, lower vat", Preßbalken "press beam", עביט "trough", Hefe "lees", Nachlese "gleanings", פרט "fallen grapes", Kelterer "treaders", Winzer "vintager".
- Kinds of wine (§ 186): Trester "pomace", Nachwein (תמד) "infusion of pomace", Glühwein "mulled wine", Konditwein "spiced wine", Rosinenwein "raisin wine", Wermutwein "wormwood wine", "oenanthe".
- Oil press (§§ 177-182): Preßbalken "press beam", קוטבי "weight stone", Haspel "windlass", בדידה "small vat", עקל "wicker enclosure", "bed stone", "rider stone", מעטן "heap", "press house". Yerushalmi Sheviit 8:5 = 8:6 in Sefaria.
- Beer, honey, figs (§§ 187-188): "mash", "brewery", "zythos", "Median beer", גרוגרות "dried figs", דבלה "fig cake", "date honey", "must", Bottich "vat". The print has "ZDPN" for ZDPV.
- Vine (§ 182): עריס "trellis", "arbor", "two-pronged fork", "vine trailing on the ground", קרחת הכרם "bald patch", עבודת הכרם "surrounding space", זנב "tail", "watchman's hut". Mishnah Menachot 8:11 and 8:2 in Krauss = 8:6.
- Crafts (§§ 189-208): Zunft "guild", Innung "corporation", Geselle "journeyman", Lehrling "apprentice", Garkoch "cookshop keeper", Walker "fuller", Leisten "last", Schiffchen "shuttle", Tarsier "Tarsian weavers", בדד "presser". "das." with a page in the next row: "ibid.," then "p. N".
- "nh." is "rabbinic Hebrew". Dalet has a stub at the upper right, resh has none.
- גִּפֵּם "vergipsen" is גִּפֵּס (samekh), "coat with gypsum".
- Pottery (§§ 198-200): Brennofen "kiln", Töpferton "potter's clay", סדן "block", Glasur "glaze", רמץ "glowing ash". Sefaria: Tosefta Kelim Kamma 3:8 = 3:4, 3:13 = 3:6, 3:14 = 3:7; Bava Metzia 8:27 = 8:10, 6:3 = 6:2.
- Leather (§§ 192-194): Pergament "parchment", גויל <i>gevil</i>, קלף <i>kelaf</i>, סקורטיא "leather apron", קטבוליא "underlay", תכריך "wrapper", תיק "case", חמת "skin", Riemer "strap maker", "hair side / flesh side".
- Trades (§§ 189-191): Akkord "by the job", Bader "barber-surgeon", "bath attendant", "wool carder", קרר "carter", "cooper", "groats maker".
- A wrong number of the print stays in the German; only the link address is corrected. "Sifre Deuteronomy § N", never "Sifrei". Two numbers on one note: the second is taken out of the note text.
- Tanning (§ 192): Gerber "tanner", Lohe "bark", Beize "bate / steep", Weißgerberei "tawing", Sämischgerberei "chamois (oil) tanning", Abdecker "knacker", Haut and Fell "hide", Saffian "morocco", Korduan "cordovan".
- When Krauss rejects a reading ("nicht ..."), check dalet and resh at high zoom. "vorher" can be "beforehand".
- A bare name with "S. N" can be a person named earlier in the same volume. A final nun goes below the line, a vav does not. Open Levy at the cited page before a rare word is glossed.
- Carpentry (§§ 195-197): גולמין "blank", נסר "board / lath", חמור "trestle", Zapfen "tenon", Dübel "dowel", Hobel "plane", נסורת "carpenters' waste", Reifen "hoop", Bast "bast".
- Final mem has a square lower right corner, samekh a rounded one. Where Krauss cites a Mishnah and "j" together, "j" goes to the gemara, not to its Mishnah segment.
- In a German line, Hebrew items separated by commas are read from left to right. Before a translator's note says "the passages do not mention", read every cited passage.
- Glass (§§ 201-202): Glaser "glassmaker", Glashändler "glass dealer", Prunkglas "showpiece glass", diatreta "openwork", Zange "tongs", קיתון "pitcher", תמחוי "large bowl", Tintenfaß "inkwell". Sefaria: Tosefta Kelim Batra 7:7-8 = 7:3, 7:9-11 = 7:4; Yerushalmi Shabbat 10d, line 22 = 7:2:59.
- Parts of vessels (§ 199): קרקרת "bottom", אוגן "rim", אוזן "handle", בית קבול "receptacle", גסטרא "half vessel", צרצור "wine flask", קלמרין "inkwell". Sefaria: Tosefta Mikvaot 6:15-24 = 7:2-7:5.
- Materials (§ 200): חרס "earthenware / potsherd", כלי גללים "dung utensils", כלי אבנים "stone utensils", Rötel "ruddle", צריף "alum", זרניך "arsenic", Bleiglanz "galena", Lack "lacquer", קולן / Leim "glue".
- "E." in a note can be "Erklärung" (of the Arukh): open the Arukh before the sentence is divided. gebeizt (hides) "steeped".
- A guessed source is never offered in a translator's note.
- "u." after a leaf can be "und" (and), not "unten". Yerushalmi "6,8c" is chapter 6, leaf 8c.
- Images (§ 204): Bildsäule, אנדרטין "statue", איקונין "image", פרוטומי "bust", דיוקנא "portrait", Tafelbild "panel picture", סממנים "pigment", כַּסָּף "silversmith". Sefaria: Tosefta Avodah Zarah 5(6):2 = 6:1.
- Metal (§§ 205-207): צורף "refiner", Tiegel "crucible", Schlacke "slag", läutern "refine", טס "plate", Goldblech "sheet gold", Haue "hoe", Hacke "mattock".
- Roads (§§ 209-213): Landstraße "road", in towns "street", אטליז "hostelry", Herberge "inn", בורגנין "forts", Eilboten "couriers", "public domain / private domain", "Ladder of Tyre". Tiberias, Acre, Ecdippa.
- תמחוי המזנון "large dish with compartments"; Metzen beside סאה "seah measure"; אוגן "rim", Ringwall "ring wall".
- Lines of Zuckermandel are counted from the margin numerals before a line number is corrected. רעפים "tiles", לבנים "bricks". A word is not left untranslated before Levy and R. Samson of Sens are opened.
- When a Tosefta reference has page and line, these count more than the halakhah number. A midrash is read to its conclusion.
- Vessels (§ 203): גיגית "round tub", קדרה "cooking pot", יורה "cauldron", לפס "stewpan", דודא "kettle", קערה "bowl", ספל "basin", לגין and צלוחית "flask", עביט "trough / wine vat".
- Smith (§ 205): Amboß "anvil", Blasebalg "bellows", Zange "tongs", Schlacke "slag", Luppe "iron bloom", löten "solder", schweißen "weld", Dreifuß "trivet".
- Bridges and litters (§§ 211-212): Furt "ford", Fähre "ferry", Steg "plank", Sänfte "litter", Tragstuhl "carrying chair", Lehnstuhl "armchair". Yoma 72b in Krauss = 77b, 87b = 87a. Sefaria: Tosefta Parah 9:9 = 9:6; Kelim Metzia 8:3 = 8:1.
- Tools and weapons (§ 208): Meißel "chisel", Beil "hatchet / ax", Säge "saw", Hobel "plane", צבת "tongs", חולץ "pincers", Streitaxt "battle-ax", Beinschienen "greaves", Panzer "coat of mail". Mishnah Kelim 13:17, 29:14, 29:8 in Krauss = 13:7, 29:7, 29:5; Tosefta Kelim Metzia 3:8, 3:9, 3:12 = 3:6.
- Travel (§ 209): שיירה "caravan", גייס "raiding band", תרמיל "knapsack", קפנדריא "shortcut / most direct route", דרך רחוקה "distant way". Mishnah Berakhot 9:4 in Krauss = 9:5; Pesachim 9:10 = 9:2.
- Krauss copies wrong leaves from Levy: open Levy at the cited page. צורף is "refiner" only for "Läuterer", else "goldsmith".
- Riding and wagons (§§ 213-215): Lasttier "pack animal", Eseltreiber "donkey driver", Warenführer "carrier", Achse "axle", Deichsel "pole", Nabe "hub", Radreifen "tire", Kasten "body", Steigbügel "stirrup". Mishnah Avodah Zarah 5:2 (jug) = 5:1; Tosefta Kelim Batra 1:13 = 1:4.
- Our own remarks go in square brackets, never in round ones. Levy is opened before a note says that Krauss misreads a midrash. Rashi is named only at the passage where he says it.
- A leaf that is impossible for its chapter is a slip of the print: test it (Levy often has the right leaf). Krauss can count Esther Rabbah by the verse: keep his number, link to Sefaria's. מקור "borer", קורנס "hammer".
- Trade (§§ 217-223): Messe, יריד "fair", Hausierer "peddler", Händler "trader", Agoranom "agoranomos", Königsgebirge "King's Mountain", Stand "stand", Styrax "storax", Harzpech "resin pitch". אוכלוס, אלסוס: samekh. Tosefta Avodah Zarah 1:5-8 = 1:3 in Sefaria.
- A missing page mark often stands where a page begins with a new note. A page mark inside an abbr: divide the tag. קפיצת הדרך "shortening of the way", כלי גולה "baggage".
- Großhändler "wholesaler", סוחר "small trader", חנווני "shopkeeper", Makler "broker", Tauschhandel "barter", Wucherer "usurer". Merchants of Lydda (always "Lydda", not "Lod"): Mishnah Bava Metzia 4:3.
- מיחם "water heater"; "[print: ...]" also for a wrong tractate; Konjunktiv = reported speech.
- Ships (§ 216): Schiffer, ספן "boatman", Ruderer, מלח "oarsman", Rahe "yard", Mast "mast", Einbaum, עריבה "dugout", Floß "raft", Schleuse, סכר "sluice", Werft "shipyard". Joppe "Joppa". Tosefta Shabbat numbers in Krauss mostly follow "(Lieberman)" in Sefaria.
- Places of business (§ 220): Laden "shop", Garkoch "cookshop keeper", Markthalle "market hall", Ladentisch "counter", תריס, אוכלוס, אנטיפטריס: samekh. When a cited paragraph does not exist, try a similar abbreviation (MSabb / MSebiith).
- "Furcht vor X" is fear of X. A damaged digit is read on the scan before "[print: ...]" is written. Weihrauch "frankincense".
- Before "not found on this leaf": search spelling variants and the first line of the leaf. "2 Samuel" and <i>Jewish Encyclopedia</i> in full. [p. N] stands at the exact word, also inside a divided word.
- Taxes (§ 222): Zoll "toll", Zollhaus "toll house", Zöllner "tax collector / toll collector", Steuerpächter "tax farmer", Kopfsteuer "poll tax", Grundsteuer "land tax", אנגריא "haulage service".
- Goods and prices (§ 223): מחרוזת "string", Strähne (silk) "skein", Taglohn "day wage", <i>pundion</i>, <i>perutah</i>, <i>folles</i>, <i>as</i>. "TMš" can be misprinted "MMš". Tosefta Avodah Zarah 4 = 5 in Sefaria.
- A leaf is read to its end before "[print: ...]" is written.
- Measures (§ 224): Hohlmaß "measure of capacity", Längenmaß "measure of length", Flächenmaß "measure of area", <i>seah</i>, <i>kav</i>, <i>hin</i>, רובע "quarter", שנתות "notches", Feldmesser "surveyor". "Zm" = Zuckermann, <i>Das j. Maßsystem</i> (1867; Krauss, § 209); in the coin sections also <i>Münzen</i> (1862). A Mishnah number that does not fit can be the count of the Yerushalmi. Two references joined by "s." can be interchanged.
- Cubits (§§ 224-226): משה-Elle "cubit of Moses" (not "Moses cubit"), "standard cubits", "measuring line", Klafter "fathom", <i>ris</i>, <i>mil</i>, <i>garmida</i>, <i>sit</i>. Übervorteilung, אונאה "overreaching"; תגר by Krauss's German word in each place (Wiederverkäufer "reseller", Geschäftsmann "businessman", Kaufmann "merchant"). Pointed Hebrew: look at the vowels on the scan. Loanwords: look in Krauss's Lehnwörter before a gloss.
- שוק: "shuk" only where Krauss writes <i>šuḳ</i>, else "market"; Gasse "street". קפילא "cook", נחתום as cookshop "cookshop keeper", שפאי "taverner". <i>kaviz</i> (also in § 203). Capacity (§ 227): gestrichen/gehäuft "struck / heaped", Abstreichholz, מחוק "strickle", ליטרא "pound", <i>log</i>, <i>kor</i>, <i>ḥomer</i>, <i>lethekh</i>, <i>bath</i>, ephah, artaba, <i>xestes</i>.
- If quoted words are not at the cited place, try the same number in a sister work (M / T, Bava Kamma / Metzia / Batra, Sabb / Zab). When a page begins with a new note or paragraph, its page mark may be missing. "Tanch" can mean the edition of Buber.
- Coins (§ 229): denarius, <i>zuz</i>, <i>sela</i>, shekel, <i>ma'ah</i>, obol, <i>as/asses</i>, <i>dupondius</i>, <i>pundion</i>, <i>perutah/perutot</i>, stater, tetradrachm, Zentner "hundredweight", Münzfuß "standard", Prägung "stamp", landläufig "current". "Zm." is Zuckermann on measures or on coins: decide by the page.
- Joch (area) "yoke", not "acre". A classical reference is never corrected from memory. Test Tosefta wording in Zuckermandel before you doubt Krauss.
- Time (§§ 233-234): Dämmerung "twilight", Sonnenuhr "sundial", Wasseruhr "clepsydra", "temporal hours", "regnal years", "Sabbath eve", "the Seleucid era". Money (§§ 230-232): Wechsler "money changer", Kleingeld "small change", כיס "purse", צרור "bundle", גלוסקום "coffer" (final mem is right: γλωσσόκομον), קופסא "casket". "j" with a leaf below 2a is a misprint. Double notes ("754 755") can lose the second call.
- Chapter IX: Anstand "decorum", דרך ארץ "good manners" (lit. way of the earth), Schenke "tavern". Links: Tractate Derekh Eretz Zuta 5:1 / Rabbah 5:1. Scans of volume III: D:\Claude\judaica\krauss-arch-img\v3-pNNN.jpg (printed page); notes from p. 240.
- מנה / μνᾶ "mina"; "shekels" without italics; צבת, Kloben (scales) "forked holder". Friedmann's Mekhilta is on disk: test its leaf numbers there. Look for lost sin points on the scan.
- Greeting, gifts, guests (§§ 237-240): Geselligkeit "sociability", חבר "companion", מכר "acquaintance", Brautgeschenke "bridegroom's presents", Hebe "heave offering", תרמל "bag", אריס "small tenant". Yerushalmi links often need the third number.
- "[print: ...]" only for a PROVED slip; for another numbering change only the link; for a probable slip "[perhaps a slip for ...]".
- Meals (§ 241): Morgenbrot / Abendbrot "morning bread" / "evening bread", אסתניס "delicate person" (samekh), Zukost "relish", <i>ariston</i>, <i>prandium</i>, <i>cena</i> stay.
- "b" after a Yerushalmi reference can mean another tractate (Bava Batra). Printed numbers stay in the German. Search defective spellings before "not found".
- Music (§§ 247-249): הכה "strike up", Intonieren "give the opening note", <i>abbub</i>, <i>shofar</i>, Schalmeien "shepherds' pipes", Schlaginstrumente "percussion instruments", Luftlöcher "finger holes", Klageweiber "wailing women", Thorakantillation "cantillation of the Torah".
- Charity (§§ 244-246): Armenwesen "care of the poor", Armenpflege "poor relief", Wohltätigkeit "charity", Almosen "alms", Armenzehent "poor man's tithe", Feldecke "corner of the field", Nikodemos "Nakdimon", עניי כותים "the Cuthean (Samaritan) poor".
- Tosefta passage missing at the address: try the "(Lieberman)" text. Krauss's sense against the printed Talmud: look in Levy for the reading of the <i>Arukh</i>.
- Open the source also for a short statement ("a friendly gesture"). Test a page mark also where it stands at the start of a sentence.
- "nicht etwa" = "not, as one might expect". "Sukkot", not "Feast of Booths". "Berliner" with a page near 440 is his <i>Raschi</i>. Tosefta Maasrot: test first without "(Lieberman)". Each changed link goes into the doubts too.
- Order of the meal (§ 242): Vorkost "appetizer", Nachtisch "dessert", Gang "course", Tunke "dip", Gastmahl "banquet", Tischgesellschaft "company at table", Bediener "attendant", Tischgebet "grace", Sangen "parched ears". "j. Agg." = editions of the Yerushalmi. Tosefta Pesachim 10 needs "(Lieberman)".
- A rule without a source: search its Aramaic key words, also in spelling variants. In a Hebrew line with brackets check the order on the scan.
- ברשות with an owner or heir "with the permission of". Brotneid "rivalry over bread". "Gentile" beside גוי in the same passage, else "pagan".
- Song (§ 247): Vorbeter "prayer leader", Vorsänger "precentor", Responsorium "responsory", Antiphonem "antiphony", Diskant "treble", Harfe, Zither "harp, lyre", Reigentanz "round dance", Herold "herald". Euagrios = Hygros, Gabinius = Gevini (one gloss).
- Relief (§§ 245-246): פרנס "provider", קופה "box", תמחוי "dish", Armenkasse "poor fund", לשכת חשאין "chamber of secrecy". Yerushalmi Peah 21a = 8:6:2-8:7:5.
- Syriac (Serto) in the notes: beth is a tall hook, nun a small tooth.
- "Gamliel" everywhere (R. Gamliel, Rabban Gamliel), not "Gamaliel".
- Dance (§ 250): Vortänzer "leading dancer", Springhase "jerboa", Mimus "mime", Possenreißer "buffoon", Springstelle "leaping place", necken, סנט "tease", קפז "leap". Samekh: ארכיסטיס, מימוס, הדס.
- Instruments (§ 249): חליל "flute", עוגב "bagpipe", משרוקיתא "panpipe", <i>magrefah</i>, Windlade "wind chest", hydraulis "water organ", <i>tabla</i>, Pauke "kettledrum", אירוס "bell", קרקש "rattle", צלצל "cymbal", חצוצרה "trumpet", תקע / הריע "plain / quavering blast".
- Jests (§§ 251-252): Späße "jests", Schwänke "pranks", Spaßmacher "jester", Spötter "scoffers", Gaukler "conjurer", אחיזת עינים "deception of the eyes", Taschenspielerstreiche "sleight of hand", Ketzer "heretic".
- Krauss cites Mishnah Berakhot 6,4 throughout volume III (another numbering: only the link is 6:5 or 6:6). The number of a printed note is not the count of the row. Before "[print: ...]" look how Krauss cites the place elsewhere.
- Before "[print: ...]" for a leaf read the next leaf too: a discussion can run over. Zither "lyre", Lyra <i>lyra</i>, Kithara "kithara", Harfe "harp" (§§ 247-249), <i>epikomon</i> in italics.
- Games (§§ 253-254): Kreisel "top", Steckenpferd "hobbyhorse", Knöchel "knucklebones", Würfelspiel "game of dice", Mühlespiel "game of merels", Taubenflieger "pigeon flyers", פיתקין "slips", <i>nardshir</i>. En Te'enah story: Ecclesiastes Rabbah 3:2.
- Persian festivals (§ 259): "Guebers [Zoroastrians]", "Sasanian Persian", "fire worshipers", "house of fire", "Rava", "Hai Gaon", "festival of the water-drawing". KOHUT S. 257 ff. = his article in REJ 24.
- Athletic games and shows (§§ 255-256): אגון "contest", קמפון "playing field", Rennbahn "racecourse", Tierhetze "beast hunt", Pantomime "pantomime dancer", מושב לצים "seat of scoffers". Yerushalmi Avodah Zarah 40a, lines 32-40 = 1:7:2.
- Festivals (§§ 257-258): "accession", "Secular Games", "Kratesis", "Maiuma". Yerushalmi Avodah Zarah 39c = 1:2:3-1:3:2; Tosefta Avodah Zarah (Zuckermandel) 1:4 = Sefaria 1:2, 2:6 = 2:2.
- "Sonst" can mean "as a rule", not "otherwise". Compare who acts in Krauss's anecdotes with the source.
- Script (§ 261): Quadratschrift "square script", althebräisch "Old Hebrew", כתב ליבונאה "brick script", <i>notarikon</i> script, "Cutheans", "phylacteries", "ritual fringes". Tosefta Sanhedrin 4:7 = Sefaria 4:5; Yerushalmi Megillah 1:11 = 1:9:4.
- Avot 1:13 and 3:9 in Krauss = 1:15 and 3:12. Test Tosefta numbers by the page and line of Zuckermandel.
- The art of writing (§ 260): "final letters", "little horn" (κεραία), "little thorn" (קוצה), "little crown" (תגא), "calligrapher", "professional scribe", "hired scribe", "court scribe", "stylus" (מכתב); letter names in italics (<i>yod</i>, <i>vav</i>, <i>tsadi</i>). The Ḥagira family.
- When Krauss translates a source, open it: it can prove a slip.
- Levy's dictionary of the Targums (corpora\levy-itkin\levy-targumim.dsl) also explains words of the Midrash. Read the end of the leaf before, too, before you call a leaf a slip.
- פיס and פייס: check on the scan which one the print has.
- A doubtful citation: look in the Lehnwörter, Krauss often repeats it there correctly. Samekh or final mem: the source decides, not the shape.
- Ink (§ 263): Tusche "India ink", Tinte "ink", Schreibmittel "writing medium", Schreibstoff "writing material", Kommi "gum", Galläpfel "gall", Kupfervitriol "copper vitriol", Operment "orpiment", Mennig "red lead", Rötel "ruddle".
- Writing materials (§ 262): Schreibtafel "writing tablet", פינקס "wax tablet", דף "board, leaf", <i>neyar</i>, <i>charta</i>, <i>diphthera</i>, סירוגין "abbreviated text", כתב מפרש "distinct writing", Stirnblech "forehead plate". Avot 4:27 = 4:20.
- Writing tools (§§ 264-265): "stylus", "reed pen", <i>calamus</i>, "inkwell", אולר "penknife", אטבא "clamp", כנה "ruler", פרגול "compasses", Siegelerde "sealing clay".
- "oben" in a note can mean the main text (the notes stand at the end of the volume): no slip. Compare זיון and זיין on the scan.
- Shorthand, secret writing (§§ 268-270): Kurzschrift "shorthand", <i>libellarius</i>, <i>sofer</i>, <i>notarikon</i>, <i>gematria</i>, "sigla", "obelus". Yerushalmi Sotah 21d, line 40 = 7:5:2; Megillah 74a, line 50 = 3:2:6.
- The book (§ 271): Rolle "scroll", Kolumne "column", יריעה "skin", Rand "margin", Leim "glue". Yerushalmi Megillah 71d, line 11 = 1:9:11, line 27 = 1:9:12; Tosefta Eruvin 11 = (Lieberman) 8.
- Hired scribes (§§ 267-268): Lohnschreiber "hired scribe", סופרים "scholars of Scripture" or <i>soferim</i>, "correctors", "model codex", "scroll of the Temple court", "receipt", "bond of debt".
- The writing (§ 266): Handzeichen "personal mark", Vorlage "exemplar", תלה "hang above the line", Auspunktierung "deletion by dots", תקון סופרים "correction of the scribes", Schuldschein "promissory note". He and ḥet are nearly alike in this type; Krauss often transposes the digits of a leaf.
- Deeds (§§ 275-276): "promissory note", "receipt", "deed of sale", "deed of gift", "mortgage deed", "power of attorney", <i>prosbol</i>, קיום "validation", תורף "the blank", "guarantor". Mishnah Bava Batra 10:7 in Krauss = 10:4, 10:9 = 10:6.
- Sefaria's verse count in 1-2 Maccabees differs from the usual one: read the verse before linking.
- "Rav" (not "Rab") for the Amora. "Men of the Great Assembly" (not "Great Synagogue").
- Schools (§§ 282 ff.): סופר, ספרא "schoolteacher", Kinderlehrer "teachers of children", Landgemeinde "rural community", Ortschaft "locality", Gemeindeschule "community school". Offices (§ 274): "crier", "herald", "decree".
- School (§§ 285-287): Lehrhaus "house of study", ריש דוכנא "head of the bench", Katheder Moses "cathedra of Moses", Obergemach "upper room", ספר מוגה "corrected book". Tosefta Yadayim 2:11 = 2:4.
- Seals, containers, archives (§§ 277-281): תכריך "wrapper", אגודה "bundle", תיק "case", תיבה "box", נרתיק "casket", קמטרא "chest", גנז "hide away", "folded / plain get". Yerushalmi Berakhot 6d, lines 36-47 = 3:5:12-15; Tosefta Yadayim 2:12 = 2:5.
- לשד "rich cake", סם "pigment", Schnellschreiber "swift writer". Friedmann's appendix p. 9 = Pirkei Derekh Eretz. Test a "slip" against the other places where Krauss cites the same page.
- Test a leaf of the Bavli for a parallel in the Yerushalmi. Read a passage to its end: Krauss can omit a prohibition. A gap in a Hebrew word can be a lost letter.
- סימפון <i>symphon</i> (gloss "agreement", for a supplement to a deed "a supplement to a deed"), קיום "validation". Check the order of Hebrew terms separated by commas or "=" on the scan. A legal term is glossed once, in a few words.
- "unten" after a leaf is "bottom of the page", never "below". The gloss of a loanword: Lehnwörter, vol. II. Teachers (§§ 288-290): <i>ḥazzan</i>, "compensation for loss of time", "division of the verses", "communal burdens". Yalkut Isaiah § 355 = Yalkut Shimoni on Nach 495:4.
- Rod of a scroll (עמוד) "roller". מחי ליה על מוחא "refuted it". A page mark goes before the first word of the page.
- קנאת סופרים "the rivalry of teachers" (§ 282), of scholars § 191 (Schriftgelehrte). Look for a missing [p. N] where a page of notes begins with a new note.
- Teaching (§§ 291-293): Schulbesuch "school attendance", Ferien "holidays", Zuchtriemen "strap", מנודה "cast out", מוחרם "under the full ban", Vielwisser "man of wide knowledge". RN = Nathan of Rome.
- Look up the back-references of Krauss ("Bd. I, S. 186") for the settled term. כפה של זקנה "old woman's headcloth".
- For a rare Aramaic phrase, open Levy before you write the gloss.
- קפדן "irascible man", ערקתא / רצועה "strap", Synode von Uscha "synod of Usha". Asheri = Rosh.
- Berurja "Beruriah", REl. Wilna "R. Elijah of Vilna", Oinomaos "Oenomaus of Gadara". Yerushalmi Horayot 3:8, 48b = 3:4:10. Pesikta 121a = Pesikta DeRav Kahana 15:5; 90a = 11:16.
- One note can have איינים and אייניס (note 96): compare each occurrence on the scan; no "all": true for final mem / samekh.
- Education (§§ 299-300): תלמיד הגון "worthy pupil", חבר "companion", Armenvater "charity collector", Hagiographen "Writings", עם הארץ "people of the land" / <i>am ha-arets</i>. Avot 6:5 (the 48 things) = Sefaria 6:6.
- "Pedagogue" for Pädagog (פידגוגו). In a translator's note name the edition (the printed Talmud), never "the text that was compared"; a number alone goes in brackets, not in a note.
- Asheri (Rosh): the § may be counted through the whole tractate (add up the chapters). Abaye's Mutter "mother". Never "perhaps he meant ..." in a translator's note.
- Before ספרא a strange word can be the name of a teacher (מינקי). Test page references inside volume III too.
- A worn ת looks like ה: 10x before "[print: ...]". Midrash Zuta: corpora\wikisource (Ecclesiastes 7-9 missing).
- A kaf, bet or pe in an odd word can be a broken samekh.
