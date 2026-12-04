# Alignment Principles — Gujarati (guj), New Testament

Guidelines for aligning the Indian Revised Version Gujarati (IRVGuj, primary) and the
Biblica Open Gujarati Contemporary Bible (OGCB) against the Greek New Testament (SBLGNT).

Sections marked **[guj]** contain Gujarati-specific rules. Everything not covered here
follows the base guidelines (`alignment-principles-nt.md`).

**Draft status:** not reviewed by a native Gujarati speaker, and no reviewer is currently
available; judgement calls are settled from the text (see
`alignment-judgement-calls.guj.md`). The
prompt config is `prompt/nt/guj.py`; it has not yet been tested on real alignment output.

---

## Evidence and method

Built from raw text plus reasoning. **No alignment data was used** (none was found for
Gujarati). IRVGuj and OGCB token TSVs were joined by verse to SBLGNT lemma/POS/morph
tags. Rules come from reading random verse samples per construction in both editions,
plus whole-NT counts, in two passes. The second pass enlarged the samples, hand-tallied
several constructions edition by edition, and compared the two editions verse by verse.

How to read the numbers:

- **Counts of Gujarati words** are exact.
- **Percentages "in verses containing X"** are verse-level proxies: the Gujarati word
  occurs somewhere in the verse, not necessarily as the rendering of X. "Base" is the
  rate in all verses. "Both" is the share of X-verses where both editions have the word.
- **Hand tallies** (passives, substantive participles, ἔχω, articles) classify a random
  sample token by token. They are one reader's classification of small samples.
- **Noun-pairing counts** pair 33 common Greek nouns and names with their Gujarati word,
  in verses where each occurs once (10,160 pairs over both editions), so the actual
  ending or following postposition can be read.
- **"IRVGuj OT"** figures are extra Gujarati usage from the same translation, not an
  independent check, and were not compared with the Hebrew.
- **"Observed"** means seen in a sample; it is not a frequency claim.
- The Hindi document supplied questions to ask, not rules. Gujarati findings below rest
  on Gujarati text.

**Edition independence:** mean verse-level token similarity between IRVGuj and OGCB is
0.46 (only 0.5% of verses are ≥0.9). Shared phrasing suggests a common heritage, so
agreement is weaker evidence than between two unrelated translations.

**Known data defect (OGCB, left as is):** the reph (ર્) is often mis-encoded as `ઁ`
after the cluster: કયોઁ = કર્યો, સવઁ = સર્વ, સંપૂણઁ = સંપૂર્ણ (about 1,570 tokens in
1,316 verses). Align such tokens as the intended word. Counts here repaired them in
memory only.

**Edition differences that matter**

| Item | IRVGuj | OGCB |
|---|---|---|
| "because/for" | કેમ કે (two tokens, 1,290×) | કેમકે (one token, 734×) |
| Quotative after speech verb | કહ્યું કે very common (1,131×) | much rarer (77×) |
| "about" | વિષે | વિશે (also વિષે) |
| "through" | દ્વારા | દ્રારા / દ્વારા |
| "truly (I tell you)" | નિશ્ચે | સાચે જ |
| ἰδού → જુઓ (verse-level) | 86% | 25% (often unrendered) |
| γάρ → કેમ કે / કેમકે (verse-level) | 85% | 43% (કારણ a further option) |
| καί → તથા / ને (verse-level) | 31% / 1% | 11% / 5% |
| Historical present of λέγω kept as present (Matt, Mark, John) | કહે છે / પૂછે છે 46% | 11% |
| Case marker written separately | rare (102) | more often (350), e.g. તેટલાં ને |

---

## Key differences from Hindi **[guj]**

1. **Case markers are fused to the word**: genitive -નો/-ની/-નું/-ના/-નાં, object/dative
   -ને, locative -માં, ablative/instrumental -થી, ergative/instrumental/locative -એ
   (ે). A free-standing case marker is an exception (see table above). Hindi's separate
   ने / को / का / में mostly have **no separate Gujarati token**.
2. Consequently **N:1 records are normal**: preposition + article + noun often share one
   Gujarati word (ἐν ἀρχῇ → પ્રારંભમાં).
3. **નથી** is a single word covering negation plus present copula.
4. Passive voice uses different devices (-વામાં આવ-, -આ- derived stems, પામ-, થ-).
5. Three genders; agreement has no alignment consequence.

---

## ALIGNMENT DIRECTION AND PHILOSOPHY

Alignments map translation → source. Be generous: grammar-required words are secondary,
not NEQ. Prefer one record per source token **where the target words can be split**.
Combine source tokens into one record when they share a Gujarati word.

---

## FUSED WORDS: ONE TARGET TOKEN, ONE RECORD **[guj]**

A target token may belong to only one record per verse. When one Gujarati word carries
several Greek words, make **one N:1 record**, with every Greek token that has its own
morpheme or meaning in the word **primary**; the article is secondary.

| Greek | Gujarati | Record |
|---|---|---|
| ἐν ἀρχῇ | પ્રારંભમાં | ἐν, ἀρχῇ → પ્રારંભમાં; both primary |
| ἐκ τοῦ οὐρανοῦ | સ્વર્ગમાંથી | ἐκ, οὐρανοῦ primary; τοῦ secondary |
| τοῦ θεοῦ | ઈશ્વરની / ઈશ્વરના | θεοῦ primary; τοῦ secondary (the genitive ending is part of the token) |
| ὁ θεός (subject, perfective verb) | ઈશ્વરે | θεός primary; ὁ secondary (the ergative -એ needs no separate treatment) |

A postposition written as a **separate** token (પર, સાથે, માટે, પાસે, વિષે …) gets the
preposition in its own record when the preposition is explicit: πρός → પાસે, separate
from the noun.

When a case marker is written separately (OGCB તેટલાં ને), it joins the record of its
host word: secondary, unless it renders an explicit Greek preposition.

---

## TOKEN ROLES **[guj]**

- **primary** — direct lexical or semantic connection to the Greek token
- **secondary** — required by the Greek token's morphology or by Gujarati grammar, with
  no separate Greek word behind it

Every record needs at least one primary per populated side.

- **Postposition for a bare Greek case** (no preposition): secondary to the noun.
  Exception: possessive પાસે rendering ἔχω is primary to ἔχω (see ἔχω).
- **Compound postposition** (ના લીધે, ની સાથે, ને માટે, પાસેથી): all its separate
  words belong with the preposition; if there is no preposition, secondary to the noun
  (same ἔχω exception).
- **Periphrastic verb** (participle + copula: લખેલું છે, કરે છે, કહેતો હતો): lexical
  word primary; copula secondary.
- **Light verb** (noun/adjective + કર-/થ-/આપ-/પામ-/રાખ-: પ્રેમ કર્યો, ઉદ્ધાર કરશે,
  વિશ્વાસ કરે, માફ થયાં): both primary, N:1 against the Greek verb. If Greek has its own
  noun for the noun half (ἔχω ἀγάπην, ποιέω ἔργα), split into two records.
- **Vector verb** (V-ઈ + જ-, નાખ-, દે-, લે-, પડ-: ગરકાવ થઈ જાય, વેરી નાખ્યાં, આપી દીધો,
  પકડી લીધો): first verb primary, vector secondary.
- **Modal/phasal second verb** (શક- "can", લાગ- "begin", ચૂક- "already", ચાહ- "want"):
  primary to its own Greek verb (δύναμαι, ἄρχομαι, ἤδη, θέλω) in a separate record;
  secondary only when Greek has no such word (e.g. a verbal aspect or voice rendering).
- **Subject pronoun**: secondary to the verb when Greek marks the person only in the
  verb; primary in its own record when Greek has the pronoun.
- **Honorific plural**: plural verb or pronoun (તેમણે, હતા) for a singular God/Jesus is
  normal agreement; align straightforwardly.

---

## DEFINITENESS AND ARTICLES **[guj]**

Gujarati has no article.

- **Default:** article secondary in its noun's record, no target word.
- **Minority:** a demonstrative (એ, આ, તે, પેલો) renders the article (τῷ πνεύματι →
  તે દુષ્ટાત્માને, Acts 16:18; τὸν τόπον → તે જગ્યાએ in both editions, Luke 10:32;
  τοῦ ἄρτου → આ રોટલી, OGCB 1 Cor 11:28): article primary 1:1.
  Hand samples: 2 of 30 articles (IRVGuj); in a second sample of 50 article + noun/
  adjective pairs, 1 in IRVGuj and 2 in OGCB. A તે or એ near an article is usually a
  pronoun, copular subject or Greek demonstrative, so check before linking it.
- **Article → પોતાના** (reflexive possessive, "one's own father and mother",
  Luke 18:20): align પોતાના to the Greek possessive pronoun if one exists; otherwise to
  the article, primary.
- **Article before a proper name:** secondary, no word.
- **Article + participle → જે…** : the article is primary with જે. With no article, જે
  is secondary to the participle. See PARTICIPLES.
- **-માંના / -માંનો linker** (સ્વર્ગમાંના સ્વર્ગદૂતો "the angels in heaven"): one word
  holding preposition, noun and attributive article; N:1, article secondary.
- **No indefinite article:** a supplied એક is secondary to the noun; primary when Greek
  has εἷς or τις meaning "a certain / one".
- **Never NEQ an article.**

---

## GENITIVE **[guj]**

The genitive suffix agrees with the **possessed** noun and sits on the possessor.

- Normally inside the possessor's token: no separate handling.
- Genitive → another relation: સંબંધી, વિષે, માંથી, or a restructured clause. Separate
  words are secondary to the genitive noun.
- Genitive of a pronoun: મારા, તારી, તેના, તેમનો, તેઓનાં — primary to the pronoun.
- **પોતાનો/-ની/-નું/-ના** replaces an ordinary possessive pronoun when co-referent with
  the subject (τὸν λαὸν αὐτοῦ → પોતાના લોકોને, Matt 1:21): primary to αὐτοῦ / σου /
  ἑαυτοῦ / ἴδιος. Not NEQ.
- **Apposition rephrased** (IRVGuj Matt 1:1, ઇબ્રાહિમનાં દીકરા **જે** દાઉદના દીકરા):
  a supplied જે is secondary to the following noun.

---

## COPULA, EXISTENCE, POSSESSION **[guj]**

- εἰμί → છે, છો, છું, છીએ, હતો/હતી/હતું/હતા, હશે, હોય: primary.
- No Greek εἰμί, copula supplied (equational or existential clause): NEQ target, per
  the base guidelines on ellipsis.
- **Periphrastic εἰμί + participle:** two Gujarati words (ἤμην ἐφεστώς → ઊભો હતો,
  Acts 22:20): copula primary to εἰμί, participle word primary to the participle. One
  fused word (ἔσται πατουμένη → ખૂંદી નંખાશે, Luke 21:24): N:1, both primary.

### ἔχω

Hand tally of 28 tokens:

| Strategy | IRVGuj | OGCB |
|---|---|---|
| possessor-ને + છે/હતા | 10 | 11 |
| possessor + પાસે + છે/નથી | 4 | 5 |
| genitive or locative possessor (અમારો…છે, તારામાં…છે) | 3 | 2 |
| other verb or restructuring | 11 | 10 |

- છે/હતા/નથી: primary to ἔχω.
- પાસે: **primary** to ἔχω, in the same record as the copula, because પાસે છે together
  means "has". It is the sole carrier when there is no copula. This is an exception to
  the postposition rule under TOKEN ROLES. A copula or નથી follows પાસે closely in
  about 80% of ἔχω verses containing પાસે (100 of 124 IRVGuj, 102 of 123 OGCB).
  પાસે is selective: it occurs in about 20% of all 625 ἔχω verses but about half of 31
  with concrete objects (bread, money, sheep and the like); "need" and "ears" usually
  take -ને.
- The possessor's -ને, genitive or -માં is part of its own token: no separate handling.
- Another verb (રાખ-, ધરાવ-, મળ-) or idiom (κακῶς ἔχοντες → બિમાર છે): all words
  primary.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| John 6:47 | ἔχει ζωὴν αἰώνιον | તેને અનંતજીવન છે | તેને અનંતજીવન છે |
| 1 John 2:23a | οὐδὲ τὸν πατέρα ἔχει | તેમની પાસે પિતા પણ નથી | તેની પાસે પિતા નથી |
| 1 John 2:23b | καὶ τὸν πατέρα ἔχει | તેને પિતા પણ છે | તેની પાસે પિતા પણ છે |
| Rev 3:8 | μικρὰν ἔχεις δύναμιν | તારામાં થોડી શક્તિ છે | તારામાં થોડી શકિત છે |
| John 19:7 | νόμον ἔχομεν | અમારો એક નિયમ છે | અમારે એક નિયમ છે |
| Luke 5:31 | οἱ κακῶς ἔχοντες | જેઓ બિમાર છે | માંદાને |

---

## CONJUNCTIONS AND PARTICLES **[guj]**

Typical correspondents (observed and supported by verse-level rates; always align to
what is actually in the verse):

| Greek | Gujarati |
|---|---|
| καί "and" | અને, તથા (much more in IRVGuj), ને (more in OGCB) |
| καί "also/even" | પણ |
| δέ | પણ/પરંતુ (49% / 40% of δέ verses, base 30 / 26), હવે, ત્યારે, તો; often nothing |
| γάρ | કેમ કે / કેમકે, કારણ કે, કેમ; often nothing in OGCB (about 4 verses in 10 have none of these) |
| ἀλλά | પણ, પરંતુ (પણ in 89% of IRVGuj ἀλλά verses, base 30%) |
| οὖν | માટે (45% / 22%), તેથી (12% / 22%), તો, ત્યારે |
| ὥστε | માટે, તેથી, એટલે, કે, જેથી |
| καθώς / ὡς | જેમ (… તેમ), પ્રમાણે, જેવો/જેવા |
| ὅταν / ὅτε | જયારે (… ત્યારે) |
| ἰδού | જુઓ; OGCB often has nothing (Acts 10:17) → NEQ |
| ἀμήν | નિશ્ચે (IRVGuj), સાચે જ / ખચીત (OGCB); the closing "Amen" is આમીન in both |

- **Multi-word conjunctions** (કેમ કે, કારણ કે, એ માટે કે, એ સારુ કે, જો કે "although",
  તેમ જ): all words primary, one record.
- **Correlative second halves** (ત્યારે after જયારે, તેમ after જેમ, તો after જો, તોપણ
  after જો કે): secondary to the Greek conjunction. If the second word renders its own
  Greek word (τότε, οὕτως), align it there instead.
- **જ** (emphatic): primary to a Greek emphatic or intensive (γε, αὐτός, ἤδη, μόνος,
  εὐθύς); otherwise secondary to the word it follows. Clearest trigger: μόνος (48% /
  54% of its verses have જ, against 8% / 10% elsewhere), then εὐθύς and its synonyms
  (21% / 47%).
- **Fixed pairs with જ** (તે જ "that same", એ જ, તેમ જ, એક જ, સાચે જ): about half of the
  જ without a trigger listed above. Both words go in one record, primary to the Greek
  word the pair renders (αὐτός, οὗτος, οὕτως / ὡσαύτως, εἷς, ἀμήν). With no such word,
  the first word aligns normally and જ is secondary to it.
- **તો** (topic/contrast, "then"): mainly the second half of a condition (68% / 62% of
  εἰ/ἐάν verses, against 6% elsewhere): secondary to εἰ/ἐάν. Also to μέν/οὖν/δέ/ἄρα when
  one is otherwise unrendered; otherwise secondary to the preceding word. This includes
  "if … then" restructuring of a Greek participle or indicative clause, and મેં જોયું તો
  ("I looked, and there…") without ἰδού: secondary to the verb.
- **τέ** → અને, તથા (76% / 79% of its verses, base about 50%). **μέν** → તો (32% / 23%,
  base 12%) or nothing. **ἄρα** → માટે, તેથી, તો.
- **καὶ ἰδού** → also જોયું તો (9% / 5% of its verses): both words primary to ἰδού.
- No correspondent at all → leave the Greek particle NEQ.

---

## PREPOSITIONS **[guj]**

Fused suffix → N:1 with the noun. Separate postposition → its own record.

| Greek | Common Gujarati |
|---|---|
| ἐν | -માં, -એ, -થી, વડે, દ્વારા |
| εἰς | -માં, -ને, માટે, સારુ, પર |
| ἐκ / ἀπό | -થી, -માંથી, પાસેથી |
| πρός | પાસે; with speech verbs -ને |
| διά (gen.) | દ્વારા / દ્રારા, વડે, -થી, મારફતે |
| διά (acc.) | લીધે, માટે, કારણે |
| μετά (gen.) / σύν | સાથે, સહિત |
| μετά (acc.) | પછી |
| ἐπί | પર, ઉપર |
| περί | વિષે / વિશે, સંબંધી |
| ὑπέρ | માટે, સારુ |
| ὑπό | -થી, -એ (agent), નીચે |
| κατά | પ્રમાણે, વિરુદ્ધ; distributive દર- / દરેક |
| παρά | પાસેથી, પાસે, તરફથી |

**Noun-pairing check** (IRVGuj / OGCB, share of paired tokens):

| Greek | Fused ending or following postposition |
|---|---|
| ἐν | -માં or -માંના 71% / 64% |
| εἰς | -માં 57% / 52%; -એ 10% both; પર follows 9% / 8% |
| ἐκ | -માંથી or -થી 70% / 58% |
| ἀπό | -થી or -માંથી 64% / 53% |
| πρός | પાસે follows 28% / 26%, usually after -ની; -ને 21% / 19% |
| μετά (gen.), 16 cases | સાથે follows 62% / 69% |
| σύν, 18 / 15 cases | સાથે follows 44% / 53% |
| ἐπί | પર follows 38% / 33% |
| ὑπό (gen.), about 20 cases | -એ 45% both |
| bare genitive | -નો/-ની/-નું/-ના/-નાં about two thirds |
| bare dative | -ને 33% / 26% |
| bare nominative | no ending 52%; ergative -એ 42% |
| bare accusative | no ending 49% / 55%; -ને 32% / 26% |
| vocative | no ending 100% / 97% |

διά and μετά with the accusative had too few cases to judge.

Verse-level rates for both editions (IRVGuj / OGCB):

| Greek | Word | IRVGuj | OGCB | Both | Base |
|---|---|---|---|---|---|
| πρός | પાસે | 38.0 | 30.9 | 28.8 | 8.4 / 7.0 |
| πρός | -ને + કહ-/પૂછ- | 30.9 | 27.8 | 22.6 | 15.0 / 12.0 |
| διά | માટે | 30.1 | 24.4 | 15.0 | 13.5 / 13.4 |
| διά | લીધે / કારણે | 17.0 | 16.4 | 10.7 | 2.6 / 2.7 |
| διά | દ્વારા / દ્રારા | 11.9 | 15.2 | 7.2 | 1.4 / 2.0 |
| κατά | પ્રમાણે | 32.9 | 23.6 | 20.6 | 4.0 / 3.6 |
| κατά | વિરુદ્ધ / વિરુધ્ધ | 9.8 | 10.0 | 8.2 | 1.3 / 1.4 |

---

## NEGATION **[guj]**

Negators: ન, નહિ / નહીં, નથી, ના, and fused or compound forms નહોતો/નહોતું,
વિના, વગર. Nearly every verse with οὐ (97% IRVGuj, 94% OGCB) or μή (92% / 90%) has one,
so **a Greek negator should almost never be NEQ**.

**મા is normally "mother", not a negator.** It is also sometimes માં "in" written without
the anusvara. The prohibitive use is practically absent from the NT (બીહો મા, Matt 10:28
IRVGuj).

- Negator → primary. Position is free: before the verb (ન કરો) or after it (કરશો નહિ,
  બીશ નહિ).
- **નથી** where Greek has οὐ + εἰμί: one record, both primary. Where Greek has οὐ + a
  present-tense verb (થતો નથી): નથી primary to οὐ, the verb word to the verb. Where Greek
  has οὐ only (verbless clause): નથી primary to οὐ.
- **નહોતો / નહોતું** + οὐ (+ εἰμί): same logic.
- **Negator fused into another word** (વિના, વગર with a participle or infinitive:
  મોકલ્યા વગર for ἐὰν μὴ ἀποσταλῶσιν): μή primary in that record.
- **Prohibition** (μή + imperative/subjunctive): ન, નહિ, sometimes ના.
  **All are primary to μή**; the choice has no effect on alignment. In verses with
  one μή and one negator: present imperative (82) ન 36 / 34, નહિ 43 / 42; aorist
  subjunctive (32) ન 25 / 20, નહિ 7 / 8. The editions use the same word in 85 of 124.
  ન never ends a verse; નહિ often does. નહિ is more frequent still in the IRVGuj OT.
  The verb shape (ન કરો, કરશો નહિ, કરતા નહિ) does not clearly track Greek tense.
  Also નાખી ન દો: ન primary to μή, the verbs to the Greek verb.
- **οὐ μή** (86 verses): a plain negator is present in 99% in each edition. Reinforcement:
  કદી/કદાપિ/ક્યારે 16% IRVGuj, 38% OGCB; નહિ જ or જ નહિ 16% IRVGuj, 4% OGCB. Rare
  positive rephrasing (પામ્યા વગર રહેશે નહિ). One negator: οὐ and μή both
  primary in that record. Reinforcer present: negator to οὐ, reinforcer to μή.
- **οὐκέτι / μηκέτι** (67 verses): હવે (51% in both) or ફરી (16% / 12%) … negator (99%),
  often discontiguous: one record, all words primary.
- **οὐδείς / μηδείς** (307 verses): કોઈ (60% / 61%), કંઈ/કાંઈ/કશું (42% / 20%), એક પણ …
  with a negator (95% / 94%): one record, all primary.
- **οὔτε … οὔτε, οὐδέ, μηδέ**: કે, અથવા, પણ નહિ …; each Greek word to its own Gujarati
  word. These words also coordinate, so અથવા, કે, તથા or વળી ("nor") can render them.
  A shared sentence-final negator goes with the first Greek negator.
- **οὐ and μή are never linked to a connector** (અને, તથા, વળી) **or to an emphatic
  particle on its own** (જ, તો). If nothing renders the negator, it is NEQ.
- **Negation recast as positive** ("cannot … unless" → "only if … can"): ἐὰν μή / εἰ μή
  → તો જ, one record with both primary; the main clause's οὐ is NEQ, because the
  Gujarati main clause is positive. John 3:27 OGCB: આપવામાં આવ્યું હોય તો જ … પામી શકે છે
  — ἐὰν μή → તો જ; οὐ NEQ.
- **μὴ γένοιτο**: એવું ન થાઓ / ના, એવું ન થાય (IRVGuj), ના, કદી નહિ (OGCB): idiom,
  `meta.is_idiom: true`.
- Rhetorical μή questions (શું …?): શું primary to μή.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| Matt 10:28 | μὴ φοβεῖσθε | બીહો મા | ડરો નહિ |
| John 6:43 | μὴ γογγύζετε | બડબડાટ ન કરો | કચકચ ના કરો |
| Rom 12:14 | μὴ καταρᾶσθε | શ્રાપ આપતા નહિ | શાપ આપો નહિ |
| Luke 18:30 | οὐχὶ μὴ ἀπολάβῃ | પ્રાપ્ત થશે જ | પામ્યા વગર રહેશે નહિ |
| Rev 9:6 | οὐ μὴ εὑρήσουσιν | મળશે જ નહિ | મળશે નહિ |
| Rom 11:11 | μὴ γένοιτο | ના એવું ન થાઓ | ના કદી નહિ |

---

## PASSIVE VOICE **[guj]**

Several coexisting strategies, and **-વામાં આવ- is not the default**. Check which one
the verse uses.

Hand tally of 69 Greek passive-form tokens (includes deponent-like forms such as
μνήσθητι):

| Strategy | Examples | IRVGuj | OGCB | Roles |
|---|---|---|---|---|
| noun/adj + થ- | પ્રગટ થયો, સાજો થયો, તૃપ્ત થશે | 20 | 14 | both primary |
| active or restructured clause | સત્તા આપી, પ્રગટ કર્યું | 13 | 23 | see below |
| -આ- derived or mediopassive stem | ગણાયો, કરાશે, અપાયેલું | 13 | 13 | single word primary |
| -વામાં આવ- | ખરીદવામાં આવ્યા | 7 | 8 | all primary |
| પામ- | ઉદ્ધાર પામશે, બાપ્તિસ્મા પામ્યા | 5 | 4 | both primary |
| participle/stative + copula | લખેલું છે, લખ્યું છે | 5 | 2 | participle primary, copula secondary |
| other (ઠર-, ખા-, intransitive, adj + copula) | ન્યાયી ઠરે, ઠોકર ખાય, આધીન છે | 6 | 5 | content words primary |

The two editions used the same category for 43 of the 69 (62%), so **the strategy cannot
be predicted from the Greek**. On the whole-NT proxy, -વામાં આવ- occurs in 15% of
IRVGuj and 21% of OGCB passive verses (base 4 / 7; both editions in 10%).

- **Active conversion:** a supplied subject (પ્રભુ, લોકો) is secondary to the verb.
- **"It is written"**: લખેલું છે / લખ્યું છે (with એમ, secondary).
- **Agent** (ὑπό etc.): fused -થી / -એ → N:1 with the noun.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| 1 Cor 6:20 | ἠγοράσθητε | ખરીદવામાં આવ્યા છે | ખરીદવામાં આવ્યા હતા |
| Mark 2:5 | ἀφίενται | માફ થયાં છે | માફ કરવામાં આવ્યા છે |
| Matt 5:6 | χορτασθήσονται | તૃપ્ત થશે | ધરાશે |
| 1 Cor 12:7 | δίδοται | અપાયેલું છે | આપવામાં આવ્યું છે |
| Rev 6:4 | ἐδόθη | સત્તા આપવામાં આવી | સત્તા આપી |
| Col 1:26 | ἐφανερώθη | પ્રગટ થયો છે | પ્રગટ કર્યું છે |
| Rom 10:13 | σωθήσεται | ઉદ્ધાર પામશે | તારણ પામશે |

---

## PARTICIPLES **[guj]**

### Substantive and attributive

| Strategy | Example | Roles |
|---|---|---|
| જે / જેઓ / જેણે … (+ correlative તે / તેઓ) | જે ઊતર્યા તે; જેઓ બહાર નીકળ્યા તે | article primary with જે (no article: જે secondary to participle); correlative secondary |
| agentive -નાર | વસિયતનામું કરનાર, છાપ લેનારાઓને | one word (or noun + -નાર) primary; article secondary |
| perfective -એલ- adjective | ખોવાયેલાં ઘેટાં, આવેલા લોકો | primary; article secondary |
| lexical noun | રહેવાસીઓ, સાથીઓ | primary; article secondary |

Hand tally of 39 article + participle tokens:

| Strategy | IRVGuj | OGCB |
|---|---|---|
| જે relative | 22 | 16 |
| -નાર | 10 | 9 |
| restructured | 3 | 6 |
| lexical noun/adjective | 2 | 4 |
| -એલ- participle | 2 | 4 |

Same category in both editions for 27 of 39. IRVGuj uses જે more; OGCB restructures
more. જે કોઈ renders πᾶς ὁ / ὃς ἄν: કોઈ to πᾶς or ἄν when present; otherwise secondary
to the participle.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| John 3:18 | ὁ πιστεύων | જે વિશ્વાસ કરે છે | જે કોઈ … વિશ્વાસ કરતો નથી (neg. clause) |
| Mark 4:14 | ὁ σπείρων | વાવનાર | વાવનાર |
| Luke 2:38 | τοῖς προσδεχομένοις | જેઓ … રાહ જોતાં હતા તે | વાટ જોનાર |
| Rev 10:8 | τοῦ ἑστῶτος | જે … ઊભો છે તેના | ઊભા રહેલાં |
| John 5:7 | ὁ ἀσθενῶν | તે બીમાર માણસે | પીડીતે |


### Adverbial (circumstantial)

- **-ઈને conjunctive participle** (સાંભળીને, લઈને, કરીને): primary alone; nothing
  supplied. Main device in both editions.
- પછી, છતાં, -તાં, જયારે … ત્યારે, તેથી: the supplied conjunction word is secondary to
  the participle.
- Finite verb + અને: the verb is primary; અને secondary to the participle (or to καί if
  Greek has one there).
- **કરીને** is mostly the -ઈને form of the light verb કર- (પ્રાર્થના કરીને, નક્કી કરીને;
  all 14 sampled IRVGuj cases were a form of કર-): both words primary against the Greek
  verb. Fixed adverbials (કૃપા / મહેરબાની કરીને "please", ખાસ / વિશેષ કરીને
  "especially", about 8–9% of uses; the latter renders μάλιστα in 58% / 83% of its 12
  verses): both words primary in one record against the Greek adverb or verb.

### Genitive absolute

… હતા ત્યારે, … એટલામાં, … પછી, … હોવાથી. Subject pronoun/noun to its Greek genitive;
ત્યારે / એટલામાં / પછી secondary to the participle (જયારે too when OGCB adds it).

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| Matt 17:5 | ἔτι αὐτοῦ λαλοῦντος | તે બોલતો હતો એટલામાં | જયારે હજુ તો તેઓ બોલતા હતા એટલામાં |
| Luke 24:36 | αὐτῶν λαλούντων | તેઓ એ વાતો કહેતાં હતા ત્યારે | એ વાતો તેઓ કરતા હતા એટલામાં |
| Matt 2:1 | τοῦ Ἰησοῦ γεννηθέντος | ઈસુ જનમ્યાં ત્યારે | ઈસુના જન્મ પછી |


---

## INFINITIVES **[guj]**

- **Complement** (θέλω, δύναμαι + inf.): -વા / -વું / -વાને / bare conjunctive form
  (સાજો થવા ચાહે છે, આવી શકતો નથી): primary alone.
- **Purpose**: -વા, -વાને, -વા માટે / સારુ: માટે/સારુ secondary to the infinitive.
- **Subject / verbal noun**: -વું (પ્રવેશવું, પસાર થવું), -વામાં (સાંભળવામાં ચપળ):
  primary.
- **Articular with preposition**: ἐν τῷ → … ત્યારે, -તાં; μετὰ τό → પછી; διὰ τό →
  -વાને કારણે / કારણથી. The postposition or conjunction is primary to the preposition,
  verb to the infinitive, article secondary to the infinitive.
- **Restructured as finite clause** with કે: કે and any supplied subject secondary.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| Jas 1:19 | εἰς τὸ ἀκοῦσαι | સાંભળવામાં | સાંભળવામાં |
| Matt 3:11 | βαστάσαι | ઊંચકવાને | ઉપાડવા |
| Matt 24:12 | διὰ τὸ πληθυνθῆναι | વધી જવાના કારણથી | વધી જવાને કારણે |
| Heb 10:26 | μετὰ τὸ λαβεῖν | પ્રાપ્ત થયા પછી | થયા પછી |


---

## ἵνα CLAUSES **[guj]**

620 verses, verse-level:

| Marker | IRVGuj | OGCB | Both | Base |
|---|---|---|---|---|
| -વા / -વાને | 26.6 | 25.2 | 14.7 | 17.8 / 16.4 |
| જેથી | 16.8 | 29.4 | 11.8 | 2.0 / 3.5 |
| એ માટે | 14.0 | 5.6 | 1.9 | 3.0 / 1.0 |
| માટે કે | 8.7 | 2.1 | 0.8 | 1.0 / 0.3 |
| સારુ કે | 3.4 | 0.0 | 0.0 | 0.3 / 0.0 |
| રખેને, એવું/એમ ન | 3.1 | 1.5 | 1.1 | 0.8 / 0.4 |

Also bare કે, માટે alone, or a subjunctive clause with no marker.

- Whatever words mark the clause (એ માટે કે, જેથી): all primary to ἵνα. The parts may be
  split (એટલા માટે … કે): still one record.
- -વા infinitive: infinitive primary to the Greek verb; if no separate marker word,
  put ἵνα in the same record, secondary.
- No marker at all → ἵνα NEQ.
- Negative purpose (ἵνα μή, μήποτε): રખેને, એવું ન થાય, જેથી … નહિ.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| John 18:9 | ἵνα πληρωθῇ | એ માટે કે … પૂર્ણ થાય | એટલા માટે … કે … પૂર્ણ થાય |
| Titus 1:5 | ἵνα … ἐπιδιορθώσῃ | … તે માટે | એટલા માટે … કે |
| John 3:16 | ἵνα … μὴ ἀπόληται | એ સારુ કે … નાશ ન થાય | એ માટે … નાશ ન થાય |

---

## ὅτι **[guj]**

- **Causal:** કેમ કે / કેમકે, કારણ કે, કેમ; or તેથી placed after the clause. Primary.
- **Content:** કે primary. A કે token occurs in 87% of IRVGuj and 61% of OGCB ὅτι verses
  (base 50 / 25), so expect NEQ ὅτι more often in OGCB.
- **Recitative:** કે primary when present.
- **Supplied કે after a speech verb with no ὅτι** (કહ્યું કે; about 1,100 of 1,546
  λέγω-without-ὅτι verses in IRVGuj, about 200 in OGCB): secondary to the speech verb.
- Supplied એમ / એવું ("saying thus"): secondary to the speech verb; primary if it
  renders λέγων, οὕτως.

---

## CONDITIONALS AND EXCEPTIONS **[guj]**

- εἰ / ἐάν → જો … તો: જો primary; તો secondary.
- Counterfactual … હોત: હોત is the verb's (secondary if the lexical verb is separate).
- **εἰ μή / ἐὰν μή "except"** (128 verses, IRVGuj / OGCB): સિવાય (24% / 28%), વિના or
  વગર (29% / 14%): εἰ and μή both primary. "Only" restructuring (માત્ર, ફક્ત, કેવળ,
  એકલા; 11% / 13%, Matt 14:17): both primary.
- **ἐὰν μή "if not"**: જો … ન હોય / નહિ તો: split — જો to ἐάν, negator to μή.
- Indirect-question εἰ: કે, શું.

---

## COMPARISON **[guj]**

- **કરતાં** "than": primary to ἤ; for a genitive of comparison, secondary to that noun
  (આ કરતાં ← τούτων, John 1:50).
- વધારે / વધુ + adjective for a comparative: both primary, because the Greek comparative
  form itself says "more". (The Old Testament makes વધારે secondary: Hebrew has no such
  form.)
- Bare adjective + કરતાં elsewhere: adjective primary.
- Elative or comparative used positively (πρεσβύτεροι → વડીલો): one word, ordinary
  noun alignment.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| John 1:50 | μείζω τούτων | આ કરતાં … મોટી | આના કરતાં પણ વધારે મોટી |
| John 3:13 | εἰ μή | તેમના સિવાય | તે વિના |

---

## VERB FORMS, QUESTIONS AND IMPERSONALS **[guj]**

- **Imperfect:** often a plain past (ભંગ કર્યો, John 5:18). When marked (સાચવતો હતો,
  આશા રાખતા હતા), participle primary, auxiliary secondary.
- **Continuative or iterative additions** (કર્યા કરે, થતો જાય, Rev 22:11): the added
  verb is secondary unless Greek has its own word (ἔτι stays in its own record).
- **Aspect additions** (verse-level, IRVGuj / OGCB; most verses mark nothing):

  | Greek | Added Gujarati | Rate | Compared with |
  |---|---|---|---|
  | present imperative | રહો, રાખો "keep on" | 19% / 20% | aorist imperative 7% |
  | imperfect | -તો હતો "was doing" | 21% / 19% | aorist 4% |
  | imperfect | લાગ- "began" | 5% / 8% | aorist 3% / 2% |
  | perfect | past form + છે "has done" | 36% / 31% | aorist 13% |

  Main verb primary; the added word secondary to it, unless Greek has its own word
  (ἄρχομαι, μένω, ἔτι), which then gets its own record.
- **Historical present:** IRVGuj often keeps it (તે તેને કહે છે, John 14:22; OGCB કહ્યું).
  Align the same either way; a separate છે is secondary.
- **Yes/no questions:** શું occurs in about two thirds of verses with μήτι, οὐχί or ἆρα
  (70% / 63%, base 6). With such a particle: શું primary to it, or, in a negative
  question (શું … નથી), the negator primary to οὐχί and શું secondary in that record.
  With no Greek particle: શું secondary to the verb. In negative οὐχί questions શું is
  almost never next to the negator (1 of 52 cases): in short questions શું opens the
  clause and the negator closes it, so the record is discontiguous.
- **τίς:** કોણ, શું primary; કેમ, શા માટે (διὰ τί) all primary.
- **τις / εἷς:** કોઈ, કેટલાક, એક primary; εἷς ἕκαστος → દરેક, both primary.
- **Numbers:** the expected number word appears in 78–95% of verses (checked δύο, τρεῖς,
  πέντε, ἑπτά, δώδεκα, χίλιοι). Fused forms (બારે, બારેય "the twelve"; બારમાંનો "one of
  the twelve") are one word: N:1 with every Greek token they carry.
- **δεῖ** (97 verses): જોઈએ (50% in each, base 2); also જરૂર / અગત્ય છે and પડ- (માર્યા
  જવું પડશે). The δεῖ words are primary to δεῖ; the infinitive keeps its own word.
- **ἔξεστι** (21 verses): ઉચિત છે (IRVGuj 81%, OGCB 10%); યોગ્ય, કાયદેસર, છૂટ. All
  primary.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| Matt 12:23 | Μήτι οὗτός ἐστιν | શું આ … હોઈ શકે | શું આ … હોય શકે |
| 1 Cor 3:3 | οὐχὶ σαρκικοί ἐστε | શું તમે સાંસારિક નથી | શું તમે દુન્યવી નથી |
| 2 Tim 2:6 | δεῖ … μεταλαμβάνειν | મળવાં જોઈએ | મળવાં જોઈએ |
| John 3:14 | ὑψωθῆναι δεῖ | ઊંચા કરાવાની જરૂર છે | ઊંચો કરવાની જરૂર છે |
| Rev 11:5 | δεῖ αὐτὸν ἀποκτανθῆναι | માર્યા જવું પડશે | માર્યા જવું જોઈએ |
| Luke 14:3 | Ἔξεστιν | ઉચિત છે | યોગ્ય છે |

---

## PRONOUNS **[guj]**

- Third person તે / તેઓ / તેમણે / તેણે also serve as demonstratives; align to αὐτός or
  a demonstrative as the context requires.
- Intensive αὐτός → પોતે: primary. Nominative αὐτός is often just તે / તેઓ, or only
  પણ with καὶ αὐτός (αὐτός in the same record).
- Reflexive ἑαυτοῦ → પોતાને / પોતાના; ἀλλήλων and reciprocal ἑαυτούς → એકબીજાને,
  અંદરોઅંદર, પરસ્પર.
- Relative ὅς → જે, જેને, જેમને, જેનો…: primary. Correlative તે: secondary, in the same
  record as જે (the relative, or the participle for a જે-clause), unless it renders its
  own Greek word. A later તે-form follows in about 80% of verses with a જે-form (loose
  count), about as often when Greek has no pronoun as when it has one (article +
  participle verses: 89% vs 91% IRVGuj, 82% vs 85% OGCB), so it completes the Gujarati
  construction.
- Supplied name for a pronoun or implied subject (ઈસુએ): primary to an explicit Greek
  pronoun; secondary to the verb when Greek has no pronoun.

---

## VOCATIVES **[guj]**

ઓ, હે, અરે before a noun: primary to ὦ when present; otherwise secondary to the
vocative noun. A bare vocative noun is primary alone. OGCB often writes ભાઈઓ અને બહેનો
for ἀδελφοί: all primary to ἀδελφοί.

**Cross-checked examples**

| Ref | Greek | IRVGuj | OGCB |
|---|---|---|---|
| John 12:19 | πρὸς ἑαυτούς | પરસ્પર | એકબીજાને |
| Matt 8:25 | Κύριε | ઓ પ્રભુ | હે પ્રભુ |
| Luke 17:13 | Ἰησοῦ ἐπιστάτα | ઓ ઈસુ સ્વામી | ઓ ઈસુ માલીક |

---

## NEQ

NEQ is a positive claim of no correspondence, never a fallback. Typical cases: supplied
copula with no εἰμί; explanatory glosses (OGCB parentheticals such as હાલ સિરિયા માં);
unrendered particles. Fused case suffixes never create NEQ. Uncertain → leave
unrecorded.

---

## IDIOMS

`meta.is_idiom: true` only when no token-level correspondence exists. Prefer light-verb
and vector-verb records. Function-word-only source records are never idioms (μὴ γένοιτο
is the exception listed under NEGATION, since it contains a verb).

---

## Scoring notes **[guj]**

- N:1 fused words do not trigger token smearing by themselves (one target token).
- `scoring_stopwords.py` has a `guj` core: અને, તથા, કે, પણ, તો, જ, છે, છો, છું, છીએ,
  હતો, હતી, હતું, હતા. It is intersected with `stopwordsiso`, which lacks તથા and હતો,
  so those two are not suppressed.
- No scoring-signal override is set.

---

## Settled judgement calls

No native speaker is available, so some rules above were decided from the text. They are
listed with their confidence in `alignment-judgement-calls.guj.md` (rows N1–N6), together
with the OT calls. Apply them as rules; revisit any that real alignment
output shows to be wrong.

## Limits of this evidence

- Hand tallies are small (10–69 tokens) and classified by one reader.
- Particles, aspect, ἵνα, δεῖ, ἔξεστι, numbers and most negation rates are verse-level
  proxies.
- The noun pairing covers only 33 nouns and names; some prepositions have very few cases.
- Conative and iterative nuances were not separated within the aspect counts.
- Role assignments (primary vs secondary) follow the base guidelines; corpus text cannot
  prove them. A trial alignment run reviewed against these rules is the next test.
