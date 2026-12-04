# Alignment Principles — Gujarati (guj), Old Testament

Guidelines for aligning the Indian Revised Version Gujarati (IRVGuj) against the Hebrew
and Aramaic Old Testament (WLCM).

Sections marked **[guj]** contain Gujarati-specific rules. Rules shared with the New
Testament are in `alignment-principles-nt.guj.md`. Everything else follows the base OT
guidelines (`alignment-principles-ot.md`).

- **Rules** come first, in roughly the base guide's order.
- **Evidence** (method, counts, limits) is in the appendices.
- **Judgement calls** for a future reviewer are in `alignment-judgement-calls.guj.md`.

**Draft status:** not reviewed by a native Gujarati speaker, and none is currently
available. The prompt config is `prompt/ot/guj.py`; it has not yet been tested on real
alignment output. Verse references
follow Hebrew numbering.

---

## ALIGNMENT DIRECTION AND PHILOSOPHY

Alignments map translation → source. Be generous: words that Hebrew morphology or Gujarati
grammar requires are secondary, not NEQ. Prefer one record per source word part **where
the target words can be split**.

---

## TOKEN ROLES **[guj]**

- **primary** — direct lexical or semantic connection to the Hebrew part
- **secondary** — required by Hebrew morphology or Gujarati grammar, with no separate
  Hebrew part behind it

Every record needs at least one primary per populated side.

The following are shared with the New Testament:

- **Periphrastic verb** (participle + copula: લખેલું છે, કરે છે, કહેતો હતો): lexical word
  primary; copula secondary.
- **Light verb** (noun/adjective + કર-/થ-/આપ-/પામ-/રાખ-): both primary, N:1 against the
  Hebrew verb. If Hebrew has its own noun for the noun half, split into two records.
- **Vector verb** (V-ઈ + જ-, નાખ-, દે-, લે-, પડ-): first verb primary, vector secondary.
- **Modal or phasal second verb** (શક-, લાગ-, ચૂક-, ચાહ-): primary to its own Hebrew word
  in a separate record; secondary when Hebrew has no such word.
- **Subject pronoun:** secondary to the verb when Hebrew marks the person only in the verb;
  primary in its own record when Hebrew has the pronoun.
- **Honorific plural** (તમે, તેમણે for God; આપ to a king: આપ નમ્ર થયા નથી, Dan 5:22):
  normal agreement.

---

## FUSED WORDS AND WORD PARTS **[guj]**

WLCM splits prefixes and suffixes into separate word parts. Gujarati usually writes the
corresponding material as endings on one word. A target token may belong to only one
record, so make **one N:1 record**, with every Hebrew part that has its own morpheme or
meaning in the word **primary**.

| Hebrew | Gujarati | Record |
|---|---|---|
| בְּ + רֵאשִׁית | પ્રારંભે | both primary |
| מִן + noun | noun-માંથી / -થી | both primary |
| בְּ + הַ + noun | noun-માં | preposition and noun primary; article secondary |
| construct noun's partner (possessor) | noun-ના/-ની/-નો/-નું | noun primary; ending needs no record |
| אֹת + suffix | તેને, મને | both primary |

### Directional and paragogic endings

WLCM splits these off like pronominal suffixes. They are not pronouns.

- **Directional ה:**
  - case ending or postposition (મિસરમાં, Gen 12:10; પશ્ચિમ સુધીનો, Ezek 48:2; શેઓલમાં,
    Ps 9:18): fused ending N:1 with the noun, both primary; separate postposition primary
    to the ה;
  - covered by an adverb (ઉપર "upward", Eccl 3:21; તેથી વધારે "and upward", 1 Chr 23:27;
    ત્યાં "thither", Isa 7:24): N:1 with the host, both primary;
  - nothing expresses direction (bare name or noun): secondary in the host's record.
- **Paragogic ה and ן:** no separate Gujarati element. Secondary in the verb's record. A
  few tokens tagged this way are really directional (אַרְצָה "to the ground"): treat those
  as directional.

---

## ARTICLES AND DEMONSTRATIVES **[guj]**

- **Hebrew article:** Gujarati has none. Secondary in the noun's record; never NEQ.
- **Article + demonstrative** (הַדְּבָרִים הָאֵלֶּה, בַּיּוֹם הַהוּא): the Hebrew
  demonstrative gets the Gujarati એ / તે / આ as primary; typically તે for the far one
  (તે જ દિવસે, Deut 31:22; 32:48) and આ for the near one (આ આજ્ઞા, Mal 2:1; આ હાડકાંઓને,
  Ezek 37:4). Both articles stay secondary.
- **Demonstrative with no Hebrew demonstrative:** it renders the article: article primary.
- **Article + participle** → જે …: article primary with જે (see PARTICIPLES).
- **Vocative article** with હે / ઓ: article primary to the particle.

---

## PREPOSITIONS **[guj]**

Fused ending → N:1 with the noun, both primary. Separate postposition → its own record,
primary to the preposition. No Hebrew preposition → postposition secondary to the noun.

| Hebrew | Usual Gujarati |
|---|---|
| בְּ | -માં; no ending; પર |
| לְ | no ending; -ને; genitive endings; માટે |
| מִן | -માંથી, -થી; બહાર |
| כְּ | no ending; પ્રમાણે, જેમ, જેવો/જેવી/જેવા |
| עַל | પર / ઉપર; -માં; -ને |
| אֶל | -ને; -માં; પાસે |
| עִם | (-ની) સાથે |
| עַד | સુધી |
| אַחֲרֵי | -ની / -નો પાછળ or પાસે |
| תַּחַת | નીચે; varied for "instead of" |

### Compound prepositions

מִפְּנֵי, לִפְנֵי, עַל־פְּנֵי, מִתּוֹךְ, בְּתוֹךְ and the like.

- **Postposition** (લીધે, આગળ, સમક્ષ, વચ્ચે, વચ્ચેથી, મધ્યેથી, તરફ, પર): all the Hebrew parts primary
  to it, in one record (પાણી પર "upon the face of the waters", Gen 1:2; જમાત મધ્યેથી,
  Num 16:21).
- **Case ending only** (ખેતરોમાં): all the parts in the noun's record. The preposition
  primary; פָּנִים / תָּוֶךְ also primary.
- **"Before me / him"** as pronoun + નજર સમક્ષ (મારી નજર સમક્ષ, Exod 29:42): פָּנִים and the
  preposition primary to નજર and સમક્ષ; suffix to મારી.

---

## PRONOMINAL SUFFIXES **[guj]**

Hebrew suffixes are separate word parts. They are **primary** to their Gujarati word.

| Host | Gujarati | Record |
|---|---|---|
| noun | મારા, તારા, તેના, તેઓના, or પોતાના (તારા પિતાને, Gen 50:6) | suffix → pronoun |
| preposition | one fused word (તને, તમને, તેને, તારામાં), pronoun + postposition (તેઓની સાથે, 1 Chr 23:22; અમારા પર), or possessive (તારું "to you") | preposition and suffix primary |
| verb (object) | free pronoun (તને સમ આપ્યાં છે, Gen 50:6) | suffix → pronoun; verb separate |
| infinitive construct (subject) | pronoun of a finite clause (જ્યારે હું … શીખીશ, Ps 119:7) | suffix → pronoun; primary |

- An object suffix may come out as a possessive when the verb becomes noun + કરવું /
  ગાવું (તમારો મહિમા ગાશે "glorify you", Isa 25:3): suffix primary to the possessive.
- It may become the subject of a restructured clause (હું ભયભીત થયો "terrified me",
  Dan 7:15): suffix primary to હું.
- **પોતાના** often replaces a third-person possessive co-referent with the subject: primary
  to the suffix. Not NEQ.
- **Name or noun instead of preposition + suffix** (ઈશ્વરે મૂસાને કહ્યું "God said to him",
  Exod 6:2): preposition and suffix primary to it.
- **Suffix not expressed** (often kinship or body parts, or already clear): secondary in the
  host's record. Not NEQ.
- **Resumptive suffix** after אֲשֶׁר with nothing of its own: secondary to אֲשֶׁר's record or
  the host.

---

## CONJUNCTION WAW AND NARRATIVE SEQUENCE **[guj]**

At the start of a verse, a narrative waw is more often unexpressed than expressed. Inside a
verse it is usually expressed: look for a word first.

- **Rendered** (ત્યારે, પછી, તેથી, વળી, અને, જેથી, પણ, કે): primary to waw.
- **-ઈને / -તાં** carrying the sequence (દોરીને ચલાવ્યો, Lam 3:2): the participle form is
  primary to its verb; waw NEQ unless a word renders it.
- **જયારે … ત્યારે** restructuring: supplied words secondary to the verb (or to the
  preposition if Hebrew has one).
- **Unrendered:** NEQ source.

### Waw between nouns

- અને / તથા / તો: primary to waw (હનાન્યા મીશાએલ તથા અઝાર્યા, Dan 2:17).
- Unrendered in a list (મૂસા એલાઝાર યાજક …, Num 31:13): NEQ.
- Merged into a compound (માતાપિતા, Deut 22:15): one record, nouns primary, waw secondary.

### וַיְהִי

- **Real verb** ("the word of the LORD came", "his name was"): ordinary הָיָה.
- **એમ થયું કે:** વ primary only if a separate word renders it; એમ થયું to יְהִי; કે
  secondary.
- **Reduced to ત્યારે / પછી:** one record with waw and יְהִי, both primary.
- **જયારે … ત્યારે:** as under restructuring above.
- **Dropped** (a time phrase alone: એક દિવસ, Job 1:6): NEQ.

---

## CONSTRUCT CHAINS **[guj]**

The Gujarati genitive ending sits on the **possessor** (the Hebrew absolute noun) and
agrees with the possessed noun. Hebrew has no token for it, so it needs no record.

- **Genitive ending:** part of the possessor's token.
- **Separately written genitive or relator** (તરફથી, વિષે, સંબંધી): secondary to the
  possessor noun.
- **Geographic apposition:** no genitive. אֶרֶץ + name → name + દેશ (મિસર દેશ, કનાન દેશ);
  הַר + name is either bare (સિનાઈ પર્વત) or -ના. Align head and name separately.
- **מֶלֶךְ + name** takes the genitive (બાબિલના રાજા).
- **בְּנֵי יִשְׂרָאֵל:** two words (ઇઝરાયલી લોકો, ઇઝરાયલના લોકો): בְּנֵי to લોકો/પુત્રો,
  יִשְׂרָאֵל to the name. One word (ઇઝરાયલીઓ, ઇઝરાયલપુત્રો): N:1, both primary.
- **Attributive construct:** the Hebrew absolute noun becomes an adjective (સાચો એફાહ
  "ephah of justice", Ezek 45:10): noun → adjective.
- **Compound word** (કરારકોશ "ark of the covenant", 2 Chr 5:7): N:1, both primary.

### Genealogies

"X fathered Y" is often recast as "Y, son of X" (Xનો દીકરો Y, 1 Chr 5:37). הוֹלִיד →
દીકરો primary; אֵת NEQ; names to names.

---

## COPULA, EXISTENCE, POSSESSION **[guj]**

- הָיָה → છે, હતો, હશે, થયો, થશે, થાઓ: primary.
- Verbless clause with supplied copula: NEQ target (base guidelines).
- **יֵשׁ** → છે: primary.
- **Possession** (לְ + noun/suffix, with or without הָיָה / יֵשׁ):
  - possessor + -ને + છે/હતા (તેને સાત દીકરાઓ … હતી, Job 42:13): לְ and possessor in one
    record; copula to הָיָה / יֵשׁ, or NEQ if Hebrew has none.
  - પાસે (તેની પાસે ઘણાં ઘેટાં …, Gen 26:14): પાસે primary to לְ.
- **"Became X to Y"** (לְ + suffix + לְ + noun): usually a genitive (તે તેની પત્ની થઈ,
  Ruth 4:13): preposition and suffix → તેની, preposition and noun → પત્ની, all primary.

---

## VERBS AND STEMS **[guj]**

Stem, aspect and mood differences never block alignment.

### Causative (hiphil)

Often a noun or adjective + light verb (પ્રકાશિત કરશે, 2 Sam 22:29), "bring / take"
(લાવ-, લઈ જા), or an ordinary transitive verb; a morphological causative -આવ / -આડ / -વ
(બેસાડ્યાં, Gen 24:11) is a minority. A light-verb or two-verb causative
(ખબર પડવા દીધી, Esth 2:10): all words primary.

### Passive (niphal, pual, hophal)

No strategy dominates. Check which one the verse uses.

| Strategy | Example |
|---|---|
| other intransitive verb | |
| active or restructured clause | તામારને ખબર મળી, Gen 38:13 |
| adjective or noun | સ્તુતિપાત્ર, 1 Chr 16:25 |
| noun / adjective + થ- | વેરવિખેર થઈ ગયાં, Jer 10:21 |
| -વામાં આવ- | દફનાવવામાં આવ્યો, 2 Chr 21:1 |
| -આ- derived stem | બંધાયું, Num 13:22; માર્યો જશે, Gen 26:11 |
| પામ- | નાશ પામ્યા, Ps 9:7 |
| -એલું + copula | |

- **-વામાં આવ-, noun / adjective + થ-, પામ-:** all words primary, as in the New Testament.
  (This departs from base §12.4, which makes a passive auxiliary secondary.)
- **-એલું + copula:** participle primary; copula secondary.
- **A supplied subject:** secondary to the verb.
- Many niphal forms are not passive in sense (fight, prophesy): align on meaning.

### Imperatives, jussives, cohortatives

Plain imperative forms, -ઈએ (કરાર કરીએ, Gen 31:44), દે "let" (જવા દે, Deut 2:27), -વી of
obligation (શોધ કરવી, Esth 2:2), future forms. All primary to the Hebrew verb; a supplied
subject pronoun is secondary.

---

## INFINITIVES **[guj]**

### Infinitive construct with לְ

- **-વા, -વાને, -વાનું, -વાની:** לְ and infinitive N:1, both primary.
- **-વા માટે / સારુ:** માટે / સારુ primary to לְ; verb word to the infinitive.
- **Finite verb or -ઈને:** לְ secondary in the verb's record.
- **Complement of a modal or phasal verb** (શક- "can", લાગ- "begin", ચાહ- "want"): לְ
  secondary in the infinitive's record.
- **Obligation** (પાળવાનો છે, Exod 31:16): copula secondary.

### לֵאמֹר

Often unexpressed.

- કે, આ પ્રમાણે … કે, એમ કહીને, or a repeated or added speech verb (કહ્યું, એમ કહેતાં):
  primary, one record with לְ.
- Nothing: לֵאמֹר NEQ.
- **Supplied કે** after a speech verb, with no כִּי or לֵאמֹר: secondary to the speech
  verb.

### Temporal בְּ / כְּ + infinitive

- જ્યારે, ત્યારે, સમયે, વખતે, પછી: primary to the preposition; verb to the infinitive;
  subject suffix to the pronoun.
- -તાં / -ઈને alone: preposition and infinitive N:1, both primary.

### Infinitive absolute with cognate verb (מוֹת תָּמוּת)

- **Adverb present** (નિશ્ચે, ચોક્કસ, ધ્યાનથી, ખુશીથી, તદ્દન, અધિકાધિક …; not a fixed list):
  adverb primary to the infinitive absolute; verb to the finite verb (નિશ્ચે માર્યો જશે,
  Gen 26:11).
- **No adverb:** both Hebrew verbs to the one Gujarati verb, both primary. Not NEQ.

---

## PARTICIPLES **[guj]**

| Use | Roles |
|---|---|
| જે / જેઓ + verb (જેઓએ તેને જોયો, Num 15:33) | article primary with જે; verb words primary; copula secondary |
| -નાર (ખિજમત કરનારા, Esth 2:2), noun or adjective (રસોઈયા, જાસૂસો), -એલું | one word primary; article secondary |
| finite verb (ઘેટાં કાતરે છે, 1 Sam 25:4) | verb words primary |
| periphrastic predicate (રહેતો હતો, 2 Sam 9:13; ભટકતો હતો, Gen 37:15) | lexical word primary; copula secondary |

With an article, expect જે …, -નાર or a noun. Without one, expect a finite verb, a noun or
adjective, or a periphrastic predicate.

---

## RELATIVE אֲשֶׁר **[guj]**

- **જે-forms or જ્યાં:** primary. Correlative તે: secondary in the same record.
- **-એલું / -નાર** instead of a relative clause: the word to the verb; אֲשֶׁר secondary in
  the same record.
- **-ના on a postposition** (મારી સાથેના "who were with me", Judg 7:18): preposition
  primary; אֲשֶׁר secondary in the same record.
- **Demonstrative** picking up the relative (તે વાદળોમાંથી … વર્ષે છે, Job 36:28): તે
  primary to אֲשֶׁר.
- **Causal, content or comparison words** (કારણ કે, માટે, કે, તે પ્રમાણે): primary.
- **Clause made coordinate or independent** (તમે … બહાર લાવ્યા છો, 1 Kgs 8:51): NEQ.
- **כַּאֲשֶׁר** → તે પ્રમાણે / જેમ: both parts primary.

---

## כִּי AND OTHER PARTICLES **[guj]**

| Hebrew | Gujarati | Rule |
|---|---|---|
| כִּי | કેમ કે / કારણ કે, કે, જો, જ્યારે, એટલે | words primary; કેમ કે one record; often unexpressed → NEQ |
| הִנֵּה | જુઓ, જો; ત્યાં, જોયું તો | primary; unrendered → NEQ |
| נָא | કૃપા કરીને, હવે | primary; often NEQ |
| אִם | જો | primary; correlative તો secondary |
| גַּם | પણ | primary |
| עוֹד | હજી, ફરી, વળી | primary |
| עַתָּה | હવે | primary |
| פֶּן | રખેને, એવું ન | all words primary |
| לְמַעַן | માટે, સારુ, જેથી | all words primary |
| כֹּל | સર્વ, બધા, દરેક, આખ-, કુલ, સમગ્ર, કોઈ | primary; sometimes absorbed (કાયમ માટે નહિ "not all the days", 1 Kgs 11:39) |
| סֶלָה | સેલાહ | primary |

- **જ** (emphatic): primary to a Hebrew word it renders. In a fixed pair (તે જ, એ જ),
  both words go to the Hebrew word the pair renders. Otherwise secondary to the word it
  follows. (Positive oaths: see OATHS.)
- **તો:** secondary to אִם as the second half of a condition; with no such trigger,
  secondary to the preceding word or verb.
- **કેમ કે / કારણ કે** is often absent, including before direct statements and poetic lines.
- **જો is ambiguous:** "if" or "behold". In ઈશ્વરે શમુએલને કહ્યું જો હું … (1 Sam 3:11) it is
  "behold", primary to הִנֵּה.

---

## OBJECT MARKER אֵת **[guj]**

- Definite object: Gujarati has no separate marker. The object has no ending, -ને (part of
  the noun token), a genitive, or a postposition. **אֵת → NEQ source.**
- אֵת + suffix → તેને, મને, તેઓને: both parts primary, one record.
- With a noun + કરવું predicate the object takes the genitive (નિયમોનો અભ્યાસ, Ezra 7:10;
  ઇઝરાયલીઓનો ન્યાય, Judg 12:8): the ending stays in the noun; אֵת still NEQ.
- אֵת meaning "with" is a preposition (સાથે, પાસેથી): align as a preposition.

---

## NEGATION **[guj]**

A Hebrew negator should almost never be NEQ. The one regular exception is אִם לֹא in a
positive oath (see OATHS).

- **לֹא** → ન, નહિ, નથી, ના: primary.
- **אַל** → ન, નહિ, ના: primary. Prohibitive મા is practically absent; મા usually means
  "mother".
- **אֵין** → નથી, નહિ, નહોતું, વગર, વિના (તેને એકપણ દીકરો નહોતો, 1 Chr 23:22; રાજા વગર,
  Hos 3:4): primary. When one word covers "there is not" (નથી, નહોતો), it is primary to
  אֵין; no separate copula record.
- **Negator fused in a compound** (અસંખ્ય, 1 Chr 22:4; અગણિત, Job 5:9; વસ્તીહીન,
  Jer 51:37): N:1, both Hebrew words primary.
- **Negation absorbed** into a verb or adjective (રડવાની શક્તિ ખૂટી ગઈ "no strength in them
  to weep", 1 Sam 30:4): אֵין primary in that word's record.
- **Double negatives** (אֵין … לֹא) and בְּלִי / בִּלְתִּי: all the negating words to the Hebrew
  negators in one record.
- **לֹא … עוֹד** → હવે/ફરી … નહિ: one record if inseparable.

---

## OATHS **[guj]**

| Hebrew | Gujarati | Record |
|---|---|---|
| חַי יהוה "as the LORD lives" | જીવતા ઈશ્વરના સમ (1 Sam 26:10) | જીવતા → חַי; ઈશ્વરના → יהוה; સમ secondary to חַי |
| same, without જીવતા | ઈશ્વરના સોગન | સોગન primary to חַי |
| חַי אָנִי | હું જીવતો છું; મારા જીવના સમ (Ezek 16:48) | pronoun → אָנִי |
| oath אִם "(I swear he will) **not**" | negator (તે માર્યો નહિ જાય, 1 Sam 19:6; ઉઠાડશો નહિ, Song 2:7) | negator primary to אִם |
| oath אִם לֹא "(I swear I **will**)" | positive clause: see below | usually no negator |
| oath כִּי | કે (… સમ ખાઈને કહું છું કે …, Jer 22:5) | primary to כִּי |
| כֹּה … וְכֹה יוֹסִיף | ઈશ્વર મને એવું અને એના કરતાં વધારે દુઃખ પમાડો (2 Sam 19:14) | એવું → כֹּה; વધારે → יוֹסִיף |

### Positive oath אִם לֹא

- **Adverb** (નિશ્ચે, નક્કી, ખાતરી પૂર્વક): אִם and לֹא both primary to it
  (પ્રતિજ્ઞા કરી કે નિશ્ચે …, Josh 14:9; ખાતરી પૂર્વક, Ezek 17:16).
- **Emphatic જ** doing that work (તમે જાસૂસ જ છો, Gen 42:16): જ primary to both.
- **Nothing** (a plain positive clause: મારા જીવના સમ કે …, Ezek 33:27): אִם and לֹא NEQ.
- **Recast as a negative question** (શું … નહિ આપું, Jer 15:11): the negator primary to
  לֹא; શું primary to אִם.
- Never attach a Gujarati negator from elsewhere in the sentence to this לֹא.

**Conditional אִם לֹא "if not" is different:** જો … નહિ / તો, with the negator primary to
לֹא as usual. The oath reading needs an oath formula (חַי, שָׁבַע, נְאֻם) governing the
clause.

---

## QUESTIONS **[guj]**

- **Interrogative הֲ:** શું, standing first, in the middle or last (લખેલાં નથી શું,
  2 Kgs 12:20): primary to הֲ (ઈશ્વરને શું કંઈ અશક્ય છે, Gen 18:14).
- **Negative question:** negator primary to לֹא; શું primary to הֲ.
- **કે નહિ "or not"** (Gen 24:21): કે primary to הֲ.
- **Unrendered:** הֲ NEQ.
- **શું with no interrogative particle or question word:** secondary to the verb; in a
  negative question with לֹא, secondary in the negator's record.
- **מִי** → કોણ-forms; **מָה** → શું, શો, કેવ-, કેમ, શા માટે (કોની સાથે, Isa 40:18; કેવા
  સુંદર "how fair", Num 24:5): primary; શા માટે is one record.

---

## NUMBERS, FRACTIONS, MEASURES **[guj]**

- Hebrew spells compound numbers with several words; Gujarati often has **one word**:
  છસો (Exod 14:7), સત્તાવીસ "seven and twenty" (Gen 23:1), બાવનહજાર (Num 26:34),
  અઢારમા "eighteenth" (Jer 52:29). One N:1 record; the numerals primary; a waw inside the
  number secondary.
- Parts written as separate Gujarati words (ત્રણ હજાર): align separately.
- Ordinal endings are part of the word.

| Hebrew | Gujarati | Record |
|---|---|---|
| חֲצִי "half" | અડધું, અડધા, અર્ધ- | primary |
| "half the tribe" | અર્ધકુળને (Josh 12:6) | N:1, both primary |
| "two cubits and a half" | અઢી હાથ (Exod 25:10) | one record: dual אַמָּתַיִם, waw, חֵצִי → અઢી હાથ (the "two" is inside the dual); waw secondary |
| "a cubit and a half" | દોઢ હાથ (Exod 25:10) | દોઢ: חֲצִי primary, waw secondary; હાથ: אַמָּה |
| third, quarter, tenth | તૃતીયાંશ, ચતુર્થાંશ, પા (પા હિન, Num 15:5), દશાંશ | primary |
| ordinal + "part" | એફાહનો છઠ્ઠો ભાગ (Ezek 45:13) | છઠ્ઠો and ભાગ both primary to the fraction word |
| supplied એક ("a third") | એક તૃતીયાંશ હિન (Num 15:6) | એક secondary |
| supplied unit ("two tenths") | બે દશાંશ એફાહ (Num 28:9) | એફાહ secondary to દશાંશ unless Hebrew has אֵיפָה |
| cubit | હાથ | primary |
| ephah, hin, shekel, talent, omer, bath | એફાહ, હિન, શેકેલ, તાલંત, ઓમેર, બાથ | primary |
| "n times" | બે વાર (Gen 41:32), કેટલી વાર (1 Kgs 22:16) | dual פַּעֲמַיִם: both words primary |
| "as at other times" (idiom) | અગાઉની રીત પ્રમાણે (Judg 20:30) | one record |
| double | બેવડું, બમણો (Zech 9:12) | primary |

Gujarati may use one unit word where Hebrew repeats it; the other occurrences are NEQ.
A homer can appear as ઓમેર (Isa 5:10), the same spelling as omer: align by position, not
by the Gujarati word.

---

## COMPARISON **[guj]**

- **કરતાં / તુલનામાં** (Jer 3:11): primary to מִן (બંને કરતાં ભારે, Prov 27:3).
- **વધારે, વધુ, અધિક, સૌથી** added to the adjective (તેઓ વધારે મીઠાં, Ps 19:11): secondary
  to the adjective, unless Hebrew has its own word for "more" (then primary to it). The
  New Testament makes it primary because the Greek comparative form itself says "more";
  Hebrew has no such form.
- **Recast** comparisons (તેના જેવો બીજો કોઈ ન હતો, Num 12:3): align on meaning.

---

## DIVINE NAMES AND TITLES **[guj]**

| Hebrew | Gujarati | Record |
|---|---|---|
| יְהוָה | યહોવાહ (with fused case: યહોવાહે, યહોવાહની) | primary |
| אֲדֹנָי יְהוִה | પ્રભુ યહોવાહ | one word each |
| יְהוָה צְבָאוֹת | સૈન્યોના યહોવાહ | સૈન્યોના → צְבָאוֹת |
| אֱלֹהִים | ઈશ્વર; દેવ (often other gods) | primary |
| יְהוָה אֱלֹהֶיךָ | યહોવાહ તમારા ઈશ્વર / ઈશ્વર તમારા યહોવાહ | each part separately |
| שַׁדַּי | સર્વશક્તિમાન, સર્વસમર્થ | primary |

IRVGuj sometimes has યહોવાહ or ઈશ્વર where Hebrew has a pronoun or nothing: primary to a
Hebrew pronoun or suffix; otherwise secondary to the verb that implies the subject.

---

## NEQ

NEQ is a positive claim of no correspondence, never a fallback. Typical cases: object
marker אֵת; supplied copula in a verbless clause; unrendered waw, הִנֵּה, נָא or לֵאמֹר;
אִם לֹא in a positive oath with no Gujarati word. Hebrew articles and other negators are not
NEQ cases. Uncertain → leave unrecorded.

---

## IDIOMS

`meta.is_idiom: true` only when no token-level correspondence exists. Prefer light-verb
records (Hebrew "lift the face of" → … પક્ષ ન લેવો "not take the side of", Lev 19:15:
"lift" and "face" → પક્ષ, લેવો; ન has its own record, primary to לֹא).
Function-word-only source records are never idioms.

---

## POETRY

Follow base §15: align each line on its own. Gujarati mostly keeps Hebrew's economy or
uses one final copula.

- When Hebrew has one verb for two lines and Gujarati repeats or supplies a second verb
  (ઓફીરનું સોનું નાળાંના પાણીમાં ફેંકી દે, Job 22:24), the second verb is secondary in the
  first verb's record.
- The same applies to a repeated copula.

---

## ARAMAIC SECTIONS **[guj]**

Daniel, Ezra and a few other verses. Hebrew rules apply unless noted.

- **Postpositive article** (the emphatic ending, split off by WLCM): no Gujarati
  equivalent. Secondary in the noun's record.
- **Object-marking לְ** shown by -ને: in the noun's record, both primary (દાનિયેલને,
  Dan 2:19).
- **"Of" material** takes a genitive (લોખંડના, Dan 2:33).

### דִּי

- Relative or separate relator: primary.
- Only a genitive ending (સિંહોના બિલ, Dan 6:20; સોનાનો હાર, Dan 5:29): דִּי primary in the possessor's record,
  because it is the Aramaic genitive word.
- Unexpressed: NEQ.

### Verbs

| Aramaic | Usual Gujarati | Roles |
|---|---|---|
| passive stems and passive participles | -વામાં આવ- (વાંચી સંભળાવવામાં આવ્યો, Ezra 4:23; more prominent than in Hebrew); active; noun/adjective + થ-; adjective (સ્તુત્ય હો, Dan 2:20); other (માર્યો ગયો, Dan 5:30) | as under Passive above |
| active participle | finite verb; noun; adjective | as in Hebrew |
| participle + הֲוָה (હું જોતો હતો, Dan 7:21) | participle + copula | participle → lexical verb; הֲוָה → હતો, both primary |
| infinitive | -વું / -વાની / -વા માટે; finite verb | as Hebrew infinitive construct |
| causative stems | ordinary or light verbs | as in Hebrew |

**Speech formula** "answered and said" (રાજાને જવાબ આપતાં કહ્યું, Dan 2:27): each verb to its
own word. If one Gujarati verb covers both, one record, both primary.

### Existence, negation, connectives, suffixes

- **אִיתַי** → છે / હોય, or absorbed into a verb phrase. As יֵשׁ / אֵין: primary; לָא אִיתַי →
  નથી, both primary (ઈશ્વર નથી, Dan 3:29).
- **לָא:** negator (or ઇનકાર કર- "refuse"): primary.
- **Waw:** as Hebrew.
- **אֱדַיִן** "then" → ત્યારે (Dan 5:8), પછી (Dan 6:20), તેથી: primary. **כְּעַן** → હવે.
  **אֲלוּ** "behold" may be unexpressed.
- **Suffixes:** as Hebrew.

---

# Appendices

## A. Evidence and method

Built from raw text plus reasoning. **No alignment data was used.** The IRVGuj token TSV
was joined by `source_verse` to WLCM (23,205 verses, 493,648 Gujarati words, 469,379
Hebrew/Aramaic word parts, about 1.05 words per part). Verb stem, verb type and noun state
come from MACULA Hebrew's morphology for the same source tokens; its Greek and Chinese
columns were not used.

**This is weaker evidence than the NT document:**

- There is **only one Gujarati OT**. Nothing here separates general Gujarati from this
  translation's habits. The NT editions and the Hindi OT document only suggested what to
  look for.
- **Percentages are verse-level proxies**: the Gujarati word occurs somewhere in a verse
  containing the Hebrew feature. "Base" is the rate in all verses.
- **Noun-pairing counts** pair about 25 common nouns and names with their Gujarati word in
  verses where each occurs once.
- **"Hand" counts** are random samples, about 1,200 occurrences in all over three rounds,
  read and classified one by one. They were mostly drawn in equal numbers from law,
  history, poetry and prophets and favour shorter verses, so they are not weighted by
  corpus frequency. They were classified once, by an AI reader. Read them as "common /
  occasional / rare", not as precise proportions.

Where a hand count and a verse-level rate disagree, the hand count is the better guide.

## B. Counts by section

### Word parts

- **Directional ה** (1,079 tokens). Hand, about 18 distinct cases: ending or postposition 6;
  adverb 7; nothing 5.
- **Paragogic ה / ן** (about 750 tokens): no separate Gujarati element in any of 20 sampled.

### Articles and demonstratives

- Noun pairing: a demonstrative precedes 12% of articular nouns against 2% of
  non-articular ones, partly because of the demonstrative construction.
- Hand, 19 article + demonstrative: all rendered.

### Prepositions

| Hebrew (paired nouns) | Result |
|---|---|
| בְּ (1,623) | -માં 67%; no ending 16%; પર follows 7% |
| לְ (691) | no ending 33%; -ને 25%; genitive endings about 27%; માટે follows 7% |
| מִן (516) | -માંથી 63%; -થી 13%; બહાર follows 11% |
| כְּ (87) | no ending 70%, then પ્રમાણે 22%, જેમ 15%, જેવી/જેવા/જેવો 10% |
| עַל (469) | પર / ઉપર follows 35%; -માં 10%; -ને 9% |
| אֶל (688) | -ને 39%; -માં 15%; પાસે follows 11% |
| עִם (58) | સાથે follows 43% (usually after -ની) |
| עַד (23) | સુધી follows 30% |
| אַחֲרֵי (11) | -ની / -નો + પાછળ or પાસે |
| תַּחַת (27) | નીચે 15%, otherwise varied |

Hand, 23 compound prepositions: postposition 16; case ending only 5; nothing 2.

### Pronominal suffixes

- Hand, noun suffixes: a possessive was present in 36 of 40, 6 of them પોતા-.
- Hand, verb object suffixes (27): object pronoun 14; possessive 7; nothing 5; subject 1.
- Verse-level, a Gujarati possessive with a possessive suffix: 1st singular 91%, 2nd
  masculine singular 95%, 3rd masculine singular 84%, 3rd plural 77%.
- પોતા- in 33% of verses with a 3ms noun suffix (base 13%).
- Hand, preposition + suffix (28): genitive + postposition 8; one fused pronoun 8;
  possessive 6; name or noun instead 3; merged or nothing 3.

### Waw

| Position (hand) | Rendered with a word | Carried by -ઈને / -તાં | Nothing |
|---|---|---|---|
| verse-initial wayyiqtol (48) | 19 | none for waw itself | 29 |
| inside a two-verb verse (24) | 17 (અને 9; others 8) | 3 | 4 |

- Hand, 34 noun coordinations: અને 10; તથા 11; તો 1; compound 1; nothing 11.
- וַיְהִי, verse-level (609 verses): ત્યારે 29% (base 9%), પછી 21% (base 9%), એમ થયું કે 11%
  (base under 1%; none in poetry).
- וַיְהִי, hand (24): real verb 10; of 14 formulas, no equivalent 8, પછી 3, જયારે … ત્યારે 2,
  એમ થયું કે 1.

### Construct chains

- 3,930 paired nouns following a construct noun: -ના 35%, no ending 27%, -ની 11%, -નાં 5%,
  -ને 5%, -માં 5%, -નો 3%.
- אֶרֶץ + name → name + દેશ in 206 of 248 matched cases (83%). הַר + name bare in 46 of 82.
- מֶלֶךְ + name with genitive: about 99% of 431 matched cases.
- Hand, 32 construct pairs: genitive ending 16; adjective 4; verb or other restructuring 4;
  bare apposition 3; compound word 3; כֹּל as modifier 1; compound
  preposition 1.

### Copula and possession

- יֵשׁ → છે in 90% of verses (base 54%).
- Possession, 357 candidate verses: a -ને pronoun in 180, પાસે in 55.
- Hand, 23 cases of לְ + suffix near הָיָה / יֵשׁ / אֵין: genitive 10; other postposition or
  -માં 6; -ને / -એ 3; માટે 2; પાસે 1; nothing 1.

### Verbs

- Hiphil, hand (24): noun or adjective + light verb 8; લાવ- / લઈ જા 4; ordinary transitive
  4; morphological causative 2; intransitive or "began to" 2; "give ear" idiom 2;
  genealogy recast 2.
- Morphological causatives, verse-level: 27% of hiphil verses (base 16%).

| Passive strategy (4,097 verses) | Hand (60) | Verse rate (base) |
|---|---|---|
| other intransitive verb | 11 | |
| active or restructured clause | 11 | |
| adjective or noun | 9 | |
| noun / adjective + થ- | 9 | 27% (15%) |
| -વામાં આવ- | 6 | 14% (4%) |
| -આ- derived stem | 5 | |
| પામ- | 4 | 6% (4%) |
| -એલું + copula | 3 | 4% (3%) |
| idiom or unexpressed | 2 | |

- Imperatives, jussives, cohortatives, hand (24): plain imperative forms 17.

### Infinitives

- לְ + infinitive (2,849 verses), hand 40: -વા / -વાને / -વા માટે 19; finite verb 8;
  -વાનું / -વાની / -વો 6; -ઈને 3; noun 3; nothing 1.
- לֵאמֹר, hand 21: nothing 10; speech verb 6; કે or આ પ્રમાણે … કે 4; આ પ્રમાણે 1. The
  verse-level કે rate of 55% overstates it.
- Temporal (878 verses), hand 28: જ્યારે / ત્યારે 16; સમયે / વખતે 4; -તાં / -ઈને 3; other
  (પછી, જો, માફક, પર) 4; nothing 1.
- Infinitive absolute (490 verses), hand 20: adverb 10; nothing separate 10. A verse-level
  search for the usual adverbs found only 27% (base 2%).

### Participles

| Rendering (hand) | with article (48) | without article, absolute active (28) |
|---|---|---|
| જે … + finite verb | 17 | – |
| -નાર | 12 | 2 |
| noun or adjective | 9 | 8 |
| finite verb alone | 5 | 9 |
| verb + હતો | – | 5 |
| -એલું | 3 | – |
| -ઈને / -તાં | – | 2 |
| nothing | 2 | 2 |

### Relative and particles

- אֲשֶׁר, hand 38: જે / જ્યાં 17; nothing 8; causal, content or comparison 6; participle or
  agent noun 3; -ના / -ની 2; demonstrative 2.

| Hebrew | Verse rate (base) |
|---|---|
| הִנֵּה → જુઓ / જો | 56% (8%) |
| נָא → કૃપા કરીને; હવે | 37% (1%); 25% (3%) |
| אִם → જો | 60% (15%) |
| גַּם → પણ | 61% (23%) |
| עוֹד → હજી, ફરી, વળી | 45% (5%) |
| עַתָּה → હવે | 67% (4%) |
| פֶּן → રખેને, એવું ન | 50% (1%) |
| לְמַעַן → માટે, સારુ, જેથી | 62% (18%) |
| כֹּל → સર્વ, બધા, દરેક, આખ- | 72% (17%) |
| סֶלָה → સેલાહ | 79% |

- כִּי, hand 32: કેમ કે / કારણ કે 12; nothing 10; કે 5; જો / જ્યારે 4; એટલે 1.
- הִנֵּה, hand 21: જુઓ 12; જો 5; ત્યાં 1; nothing 3.
- כֹּל, hand 28: rendered 23 (સર્વ 12; દરેક 3; બધ- 3; આખ- 2; કુલ, સમગ્ર, કોઈ 3); absorbed or
  recast 5.
- אֵת, hand 28 objects: no ending 16; -ને 5; genitive 5; postposition 2. None had a separate
  word for אֵת. In paired nouns after אֵת, 43% have no ending and 37% -ને.

### Negation, oaths, questions

- Verse-level: לֹא with a negator 93% (base 22%); אַל 97%; אֵין → નથી 49%, નહિ / નહોતું 45%,
  વગર / વિના 4%.
- אֵין, hand 31: separate negator 22; વિના / વગર 3; privative compound 3; absorbed 3.
- Oaths, hand: 12 "lives" formulas; 6 negative oath אִם (all a negator); 3 oath כִּי (all
  કે); 2 "so may God do".
- Positive oath אִם לֹא, hand 15: nothing (including emphatic જ) 8; adverb 6; negative
  question 1.
- Interrogative הֲ: શું in 81% of 674 verses (base 4%). Hand 24: શું 20; કે … કે 2;
  nothing 2.
- מָה / מִי, hand 23: કોણ-forms 10; શું / શો 7; કેવ- / કેમ / શા માટે 4; other 2.

### Numbers, comparison, names

- Fractions, measures and repetition: about 60 expressions read.
- Comparison with מִן, hand 20: કરતાં 16; તુલનામાં 1; recast 3. Added વધારે and the like in
  12 of the 16.
- אֲדֹנָי יְהוִה → પ્રભુ યહોવાહ in about 83% of 291 verses; יְהוָה צְבָאוֹת → સૈન્યોના યહોવાહ in 88%
  of 248; אֱלֹהִים → ઈશ્વર in 87% of verses, દેવ 10%.

### Poetry and Aramaic

- Poetry: 18 verses with one Hebrew verb and several nouns; a repeated or supplied verb in
  a few.
- Aramaic (269 verses). Hand: דִּי 16 (nothing or restructured 7; relative 4; genitive
  ending 4; causal 1); passive 22 (-વામાં આવ- 7; active 6; noun/adj + થ- 3; adjective 3;
  other 3); active participle 20 (finite 12; noun 4; adjective 2; -તા 1; verb + હતો 1);
  infinitive 10 (-વું / -વાની / -વા માટે 8; finite 2); causative stems 10; אִיתַי 10 (છે /
  હોય 5; નથી 3; absorbed 2); לָא 7 (negator 6); waw 12 (word 5; -ઈને 1; nothing 6);
  suffixes 16 (pronoun or possessive 10; subject 2; nothing 4).

## C. Data defect to resolve: Psalm titles numbered verse 000

51 verses have target ids and `source_verse` ending in `000` (for example the title of
Psalm 11, `19011000`). WLCM has no verse 000: that title is part of Hebrew 11:1. These
title words find no source text, and the Hebrew title words in verse 1 find no target.
Other titles are numbered correctly (Psalm 3's title maps to `19003001`). This is a
versification mapping problem to fix upstream, not an alignment rule.

Eight Hebrew verses have no target text at all, four of them Psalm titles that span two
Hebrew verses (Ps 51, 52, 54, 60: the Gujarati title maps only to the second).

## D. Limits of this evidence

- One translation only: nothing here separates Gujarati from IRVGuj habits.
- Hand samples are 10–60 per construction, biased to shorter verses, and classified once.
- Verse-level rates show co-occurrence, not correspondence.
- Thinly studied: poetry (read, not tallied), Aramaic (small samples from two books),
  repetition and distributive expressions.
- Not studied: differences between genres within a section.
- Several rules follow the base guidelines and the Gujarati NT rules rather than direct
  Gujarati OT evidence.
