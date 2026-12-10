# Alignment Principles — Nepali (nep), New Testament

Guidelines for aligning the Nepali Unlocked Literal Bible (NEPULB) and the Biblica Open
Nepali Contemporary Version (ONCV) against the Greek New Testament (SBLGNT). One set of
guidelines covers both.

These are **guidelines, not rules**. Languages are untidy, and many constructions can be
aligned in more than one linguistically sound way. Each section gives the usual choice, for
consistency. "Also defensible" marks another choice that is not an error. Anything not
covered here follows the base guidelines (`alignment-principles-nt.md`).

**Draft:** not reviewed by a native Nepali speaker, and none is available. The prompt
config (`prompt/nt/nep.py`) is distilled from these guidelines and has not been run.

---

## Evidence

Built from the raw text of both editions joined by verse to SBLGNT. **No alignment data was
used** (none was found). The sources are seeded random samples, hand tallies and whole-NT
counts.

- Percentages are NEPULB / ONCV unless noted.
- Most counts are **verse-level**: the Nepali form occurs in the verse, not necessarily as
  the rendering of the Greek word. "Base" is its rate across all verses.
- Hand tallies were classified once, by one AI reader.
- The two editions are largely independent (mean word-level similarity 0.41 over 7,952
  verses; 8 identical), so agreement between them means something. There is no third text.

**Edition habits**

| Item | NEPULB | ONCV |
|---|---|---|
| "because": किनभने / किनकि | 335 / 864 | 51 / 1,005 |
| ताकि / कि | 271 / 471 | 170 / 204 |
| अनि / तब | 634 / 341 | 1,186 / 722 |
| vocative हे | 100 | 245 |
| ἰδού → हेर | 72% | 24% |
| "with" | mostly -सँग | -सित often |
| classifier वटा | fused (दुईवटा) | split (दुई वटा) |
| supplies कुरा "thing(s)" | more | less |

Words may contain a zero-width joiner (परमेश्‍वर), with no alignment consequence. NEPULB has
a few stray quote-mark tokens (ʻ ʼ ∶).

---

## Relation to Hindi and Gujarati

All three are verb-final, postpositional Indo-Aryan languages with no article. Their
documents supplied questions here, not answers.

| Feature | Nepali | Hindi | Gujarati |
|---|---|---|---|
| case markers | fused | mostly separate | fused |
| negation | often inside the verb; छैन, होइन separate | mostly separate | mostly separate |
| "must" | usually inside the verb | separate | separate |
| "that" | कि before, or भन्ने / भनी / भनेर after the clause | कि before | કે before |
| "except" | often fused -बाहेक | separate | separate |

The main consequence: Nepali needs many-to-one records inside verbs, not only on nouns.

---

## Generous alignment

Alignment is generous (base §2.1), in both directions. Extra Nepali words that grammar
requires are secondary. A Greek word whose meaning is carried by a rewording belongs in the
group record for that rewording, even if no Nepali word matches it literally: a negator
whose clause reads positively in Nepali still joins the group. NEQ is for a Greek word that
nothing in the Nepali carries.

---

## Repeated words

Nepali often repeats a verb, copula or noun that Greek states once (Rom 6:16, δοῦλοί …
ἐστε → नोकरहरू हौ … सेवकहरू हौ). When both are valid renderings, align both to the Greek
word: **one record** with the one source token and both Nepali occurrences primary, even if
they are far apart. A source token cannot appear in two records; `clean-alignments` drops
both if it does.

---

## Fused words

When one Nepali word carries several Greek words, make one record. Greek words with their
own morpheme or meaning in it are primary; the article is secondary.

| Greek | Nepali | Roles |
|---|---|---|
| πρὸς τὸν Ἰησοῦν | येशूकहाँ | πρός, Ἰησοῦν primary; τόν secondary |
| μὴ φοβεῖσθε | नडराओ | both primary |
| δεῖ ποιεῖν | गर्नुपर्छ | both primary |
| εἰ μὴ … θεός | परमेश्‍वरबाहेक | all primary |

*Evidence:* -ले, -लाई, -को, -मा, -बाट, -सँग and -द्वारा are almost never written separately.
-भन्दा and -माथि usually fuse. निम्ति and लागि never do.

---

## Verbs

- **Verb plus copula** (गरेका छन्, भएको थियो, गइरहेका थिए): the lexical word is primary,
  the copula secondary. Where Greek itself has εἰμί + participle, give each its own word.
- **Compound verbs in one word** (-इदि-, -इहाल्-, -इसक-, -इराख-, -इरह-): align the word to
  the Greek verb. The second element needs nothing in Greek.
- **Emphatic -एको हो / हुन्**: हो is secondary to the verb. It is not εἰμί.
- **Light verbs** (विश्वास गर्-, निको पार्-, दया पा-): both words primary against the Greek
  verb. Where Greek has its own noun, split.
- **"can, want, begin, about to, ought"** (सक्-, चाह-, थाल्- / लाग्-): primary to δύναμαι,
  θέλω, ἄρχομαι, μέλλω, ὀφείλω; secondary to the main verb when Greek has no such word.
- **Added aspect** (-दै थियो, -इरह-): secondary, unless Greek has its own word (μένω, ἔτι).
- **Subject pronoun**: secondary to the verb when Greek marks person only in the verb;
  primary when Greek has the pronoun.
- **Honorifics** (उहाँ, तपाईं, -नुहुन्छ, -नुभयो): align normally.

Tense does not control alignment. A Greek imperfect is usually a simple past or थियो, and
only occasionally progressive.

*Evidence:* the noun + light verb pair is the normal rendering of προσεύχομαι, θεραπεύω,
πιστεύω, εὐχαριστέω and ἀγαπάω (85–98% of their verses). διδάσκω and σῴζω often take one
verb (सिकाउ-, बचा-), especially in NEPULB. δύναμαι → सक्- 91 / 93%; θέλω → चाह-, इच्छा
84 / 82%.

---

## Articles

The Greek article is usually secondary in its noun's record, with no Nepali word. It is not
marked NEQ.

- A demonstrative or possessive that stands for the article (τοῦ παιδίου → त्यस बालकको):
  article primary.
- एक, एउटा, एक जना meaning "a": secondary to the noun; primary to εἷς or τις.
- Genealogies supply छोरा "son" (τοῦ Φάλεκ → पेलेगका छोरा): छोरा secondary to the name.

*Evidence:* about 27 of 30 sampled article + noun pairs had no Nepali word for the article.

---

## Pronouns and supplied words

- Possessive pronouns, and आफ्नो replacing αὐτοῦ, σου, ἑαυτοῦ or ἴδιος: primary.
- **Supplied कुरा, थोक, जन, मानिस** completing a pronoun, adjective or participle
  (ταῦτα → यी कुराहरू): secondary.
- **Relative ὅς** → जो, जसले, जुन; ὅσοι → जति. A later त्यो or त्यसले resuming it is
  secondary in the same record. Where a demonstrative or personal pronoun renders the
  relative itself (ἐν ᾧ → उहाँमा), it is primary.

*Evidence:* with a neuter plural standing alone, कुरा / थोक appears in 77 / 49% (οὗτος) and
83 / 68% (πᾶς) of verses, base 14 / 12. For masculine plurals, Nepali usually just adds
-हरू to the adjective. A following correlative is normal.

---

## Copula and possession

- εἰμί → हो, छ, थियो, हुन्छ, बन्-, रह- and their negatives होइन, छैन: primary.
- A copula with no Greek εἰμί behind it: NEQ (base §9.1.5).

### ἔχω

Nepali says "with X / of X / to X there is": तिमीहरूसँग … छ, जसको कान छ, हामीलाई अधिकार छ.

- छ is primary to ἔχω.
- The possessor word is primary to the Greek pronoun or participle it renders. Where Greek
  has neither, it is secondary to ἔχω.
- ἔχω as भएको / भएर, or recast with another verb (आदर गर): that word is primary.

*Evidence (40 verses):* about 25 used one of the "there is" patterns, 2 used भएको, and 13–15
were recast.

---

## Conjunctions and particles

Align a connector where there is a clear correspondent. Otherwise the Greek word is NEQ.

| Greek | Usual Nepali |
|---|---|
| καί | र, अनि; "also" पनि; very often nothing |
| δέ | तर, र, or nothing |
| γάρ | किनकि, किनभने |
| ἀλλά | तर, बरु |
| οὖν | त्यसैले, त्यसकारण, यसकारण, तब, or nothing |
| τότε | त्यसपछि, तब, अनि |
| ὥστε | त्यसैले, यसकारण; ताकि, कि |
| ὡς, καθώς | जसरी, -जस्तै, झैँ, अनुसार; ὡς also जब, करिब |
| ἰδού, ἀμήν | हेर, लौ (often nothing); साँच्चै, साँचो, आमेन |

**नै, त, चाहिँ** occur far more often than any Greek particle behind them: usually secondary
to the preceding word. Make one primary only when a particular Greek word is plainly behind
it. μόνος → मात्र is a clear case.

Traps:

- **भने** is both "if / as for" and "said".
- **र** or **त** closing a question is a question tag, not καί.
- **हो** after a plural address (भाइहरू हो) is a vocative particle, not the copula.
- **के** is both "what" and the yes/no question marker.

*Evidence:* about half or more of verses opening with καί or δέ have no connector for it.

---

## Prepositions and case

- Usually a fused ending: part of the noun's record.
- A separate postposition (निम्ति, लागि, बारेमा, कारणले, पछि, सामु, मध्ये, सम्म, विरुद्ध …)
  rendering a Greek preposition: primary to the preposition.
- The same postposition with only a Greek case behind it: secondary to the noun.

| Greek | Usual Nepali |
|---|---|
| ἐν, εἰς, ἐπί | -मा; εἰς also भित्र, -तिर; ἐπί also -माथि |
| ἐκ, ἀπό, παρά + gen | -बाट, -देखि; ἐκ also -मध्ये |
| διά + gen / acc | -द्वारा / कारण, निम्ति, खातिर |
| πρός | -लाई, -कहाँ, -सँग |
| μετά + gen | -सँग, -सित |
| κατά + acc / gen | अनुसार, -मा / विरुद्ध |
| περί / ὑπέρ | बारेमा, विषयमा / निम्ति, खातिर |
| ὑπό + gen / acc | -ले, -द्वारा / मुनि |

Bare cases: nominative takes -ले or nothing; accusative nothing or -लाई; dative -लाई, -मा
or nothing.

### Genitives

Most keep -को / -का / -की on the dependent noun.

- In a name chain only the last word is marked (प्रभु येशू ख्रीष्टको): align each name to
  its own word.
- A compound-like pair (पाप क्षमा) can be two records, or one if written as one word.
- A genitive recast as a clause (ख्रीष्टले गर्नुभएको काम): the supplied verb is secondary to
  the head noun.

*Evidence:* 72% of 2,299 matched genitive pairs had -को / -का / -की.

---

## Negation

Look for the negative both in the verb (नडराओ, गर्दैन, सकेनन्) and as a separate word
(होइन, छैन, न). μή is mostly the prefix न-; οὐ is mostly a verb ending or separate word.

- Fused: one record, negator and Greek verb both primary, even with a light verb
  (οὐ πιστεύετε → विश्वास गर्दैनौ).
- **μή in a question** → के: primary to μή.
- **οὐδείς** → कोही पनि, कसैले, कुनै: primary to οὐδείς; the negative verb belongs to the
  Greek verb. With no Greek verb, छैन joins οὐδείς.
- **οὐκέτι, οὔπω** → अब, फेरि, अझै: primary to the adverb. With no adverb, one record with
  the verb.
- **οὐ μή**: usually one negative verb holding both. A reinforcer (कहिल्यै, पटक्कै) goes
  to μή.
- **οὔτε, οὐδέ** → न, न त, or absorbed into the verb.
- **Litotes** turned positive (οὐκ ὀλίγος → धेरै): one record for both words.
- **μὴ γένοιτο** (कदापि होइन, कहिल्यै यस्तो नहोस् …): split it if the words pair up, and
  otherwise use an idiom record.

A negator is rarely NEQ. When Nepali says the thing positively, the negator joins the group
record that carries the meaning.

*Evidence:* only 5% of single-οὐ verses and 12–15% of single-μή verses have no negative.

---

## Passive voice

Align the content words as primary and any copula or auxiliary as secondary. An agent
ending is part of the noun. A supplied subject in an active recasting (परमेश्‍वरले) is
secondary to the verb.

*Evidence (113 forms):* -इ- suffix about 44% (लगिनेछ); noun or adjective + हु- / बन् about
22% (भेला भए); active recasting about 18%; intransitive verb about 7% (बाँचोस्); पा-, पर्-
and others the rest.

---

## Participles

- **-ने** or **-एको** forms (प्रेम गर्नेहरू): verb primary, article secondary.
- **जो / जसले clause**: the article is primary to जो. Also defensible: article secondary
  with the participle, and जो with it. Without an article, जो is secondary.
- **-एर, -ई, -दै**: primary to the participle.
- **Supplied जब, पछि, हुनाले, तापनि**: secondary to the participle.
- **Participle as a finite verb + र / अनि**: र is secondary to the participle, or primary to
  a Greek καί that is there.
- **Genitive absolute**: its subject goes to the Greek genitive noun or pronoun.
- **πᾶς ὁ + participle**: सबै, हरेक, जति primary to πᾶς.

*Evidence:* substantive participles (105): -ने about 45%, relative clause about 30%, -एको
about 15%. Without an article, -एर / -ई leads, then -एपछि and जब; genitive absolutes lean to
जब and -दा.

---

## Infinitives and "must"

- The infinitive form (-न, -नु, -ने): primary to the infinitive.
- **Purpose** -नको निम्ति / लागि: the postposition is secondary to the infinitive, unless it
  renders a Greek preposition or ἵνα.
- **Article + preposition** (μετὰ τό पछि, πρὸ τοῦ अगि, διὰ τό कारणले, ἐν τῷ -दा): the Nepali
  marker is primary to the preposition; the article is secondary. If marker and verb are one
  word, one record.
- **Recast as a finite clause**: supplied भनी / कि and subject are secondary.
- **δεῖ** is usually fused with its infinitive (गर्नुपर्छ). Split, पर्- goes to δεῖ.
- **ἔξεστι** → उचित छ, अनुमति छ: all primary.

Most -नुपर्- forms have no δεῖ behind them; they render imperatives or subjunctives and are
simply part of the verb.

---

## ἵνα

- **ताकि** or **कि** before the clause, **भनी / भनेर** after it: primary to ἵνα. If a clause
  has both, put both in one record.
- **-नको निम्ति / लागि**: निम्ति / लागि primary to ἵνα, the verb form to the Greek verb.
- **No marker** (होस्, सकून्, a bare infinitive): the verb is primary to the Greek verb;
  ἵνα joins as a secondary source. Also defensible: ἵνα as NEQ.

*Evidence (580 verses):* ताकि 33 / 19; भनी / भनेर 21 / 27; infinitive or निम्ति forms about
25–30; no marker about 6.

---

## ὅτι

- **Causal**: किनकि, किनभने, हुनाले: primary. Fused -एकोले: one record with the verb.
- **Content**: कि before the clause or भन्ने / भनी / भनेर after it: primary to ὅτι.
- **No marker** (before direct speech, or a nominalized clause like खाएको देखे): ὅτι NEQ.
- **भनी / भनेर with no ὅτι**: primary to λέγων if present; otherwise secondary to the
  speech or thought verb.

*Evidence (1,086 verses):* no marker 26 / 33%; कि is much commoner in NEPULB.

---

## Conditions and exceptions

- **यदि … भने**: यदि primary to εἰ / ἐάν, भने secondary in the same record. भने alone is
  primary.
- **भए** (counterfactual), **-एमा**: usually part of the verb; the record then holds both.
- **εἰ in a question** → के: primary.
- **ἐάν meaning "-ever"** after a relative: part of the relative's record or NEQ.
- **εἰ μή "except"** → -बाहेक: εἰ and μή primary.
- **ἐὰν μή** → नभएसम्म, -एन भने, बिना: the negative is in the verb, so μή goes with it.
- **Recast as "only"** (οὐ … εἰ μή X → X मात्र): मात्र primary to εἰ μή. The main-clause
  negator goes in the मात्र record too.
- **εἰ δὲ μή "otherwise"** → नत्रता, नत्र, or a clause like यदि उसले यसो गर्‍यो भने: one
  record with εἰ, δέ and μή, though the Nepali may have no negative.

*Evidence:* यदि with भने or भए appears in about half of εἰ / ἐάν verses; भने alone is common.

---

## Comparison

- **-भन्दा** is usually fused on the standard: one record, with ἤ also primary if present.
- **बढी, अझ, झन्, धेरै**: primary to μᾶλλον or a comparative form; secondary when the
  adjective already carries the comparison.
- **सबैभन्दा**: primary to a superlative, secondary when the adjective word carries it.
- Comparative forms used as titles or plain adjectives (एल्डर, जवान): align as ordinary
  words.

*Evidence (236 comparative verses):* -भन्दा 41 / 45; बढी and similar 39 / 39.

---

## αὐτός

- Third person (ऊ, उहाँ, तिनी, त्यो) and possessive (उहाँको, आफ्नो): primary.
- Intensive (आफैँ, आफू, स्वयम्) and "same" (एउटै, उही): primary.
- Unrendered: leave it with the verb as secondary, or unrecorded.

*Evidence:* nominative αὐτός gets an intensive word in only about 30%.

---

## Numbers, quantifiers and vocatives

- Classifiers **जना, वटा**: secondary to the number or noun.
- **τις** → कोही, केही, कति, एक जना, एउटा: primary.
- **πᾶς** → सबै, हरेक, सारा, जति: primary.
- **Vocative** हे, ए, and हो after a plural: secondary to the noun.

*Evidence:* plural vocatives usually take -हरू हो (69 / 90%); हे or ए is optional and more
frequent in ONCV.

---

## Speech and narrative formulas

- **ἀποκριθεὶς … εἶπεν**: where both verbs are rendered (जवाफ दिए र भने), two records.
  Where one Nepali expression covers both, one record with both primary.
- **καὶ ἐγένετο** introducing an event: usually unrendered, so ἐγένετο is NEQ. Where γίνομαι
  has a real subject or means "happen", align it.

*Evidence:* NEPULB usually renders both verbs of ἀποκριθεὶς εἶπεν (74%); ONCV often only
"answered" (52%). यसो भयो for ἐγένετο is rare.

---

## Commands, prohibitions and "let us"

Nepali usually puts the mood in the verb ending (सुन, गर्नुहोस्, गर्नू, सुनोस्, जाऔँ), so
the plain case is an ordinary verb record. The points below are where it is less plain.

**Subjects**

- A तिमी, तिमीहरू or हामी with no Greek pronoun is secondary to the verb. With σύ or ὑμεῖς
  in Greek, it is primary.

**"Must" in place of a command**

- A command may become -नुपर्छ (त्याग्नुपर्छ, ठान्नुपर्छ). The whole word is primary to the
  imperative; there is no δεῖ to look for. Split off (गरिएको हुनुपर्छ), हुनुपर्छ is secondary.

**"Let him / them"**

- -ओस् / -ऊन् is part of the verb record.
- It may be turned around to "you": λογιζέσθω ἄνθρωπος → तिमीहरूले … ठान्नुपर्छ. The
  pronoun stands where ἄνθρωπος was, so primary to it. Also defensible: pronoun secondary
  to the verb and ἄνθρωπος NEQ.
- μή τις κρινέτω → कसैले … दोष लगाउन नदेओ ("let no one judge"): कसैले goes to τις; दोष लगाउन
  नदेओ is one record with κρινέτω and μή, the helper देओ being secondary.

**Prohibitions**

- Usually the prefix न- on the verb: one record with the negator and the verb.
- **"Stop …ing"** has no negative word: μὴ γογγύζετε → गनगन गर्न छोड, बन्द गर. The छोड or
  बन्द गर carries μή, so one record with both Greek words. Do not mark μή NEQ.

**A command next to another verb**

- Greek participle + imperative (πορευθέντες ἀπαγγείλατε → गएर … बताइदेओ, or जाओ र …):
  each verb to its own Greek word. A supplied र is secondary to the participle.
- Greek imperative + καί + imperative as -एर + imperative (Ἆρον καὶ περιπάτει → उठाएर
  हिँड): the -एर form is primary to the first imperative, even though it no longer looks
  like a command. καί joins that record as secondary.
- One Greek imperative as two Nepali verbs (ὑπάγετε → जाओ गएर): one record. A verb that
  fills out the sense (गएर … काम गर) is secondary.

**Opening words**

- δεῦτε, δεῦρο → आओ: primary.
- ἄφες "let": primary where a Nepali word shows it (छोडिदेऊ, गर्न देऊ). Where it is only the
  ending of the next verb (गाडून्), put ἄφες in that verb's record.
- ἰδού, ἴδε: see Conjunctions and particles.

---

## Question words

| Greek | Usual Nepali |
|---|---|
| τίς (person) | को, कसले, कसलाई, कसको |
| τί | के; "why" किन |
| διὰ τί, ἱνατί | किन |
| πῶς | कसरी |
| ποῦ, πόθεν | कहाँ, कता; कहाँबाट |
| πότε | कहिले |
| ποῖος | कुन, कस्तो |
| πόσος | कति |

- The question word is primary, case ending included.
- **किन for διὰ τί**: one record, τί primary and διά also primary.
- Indirect questions often add भनी / भन्ने: secondary to the verb of asking or knowing.
- A question recast without a question word (τί ἐστιν εὐάρεστον → खुशी तुल्याउने कुराहरू):
  align the word that carries the sense; also defensible is NEQ for τίς.
- A sentence-final र or त is secondary to the verb.

*Evidence:* each word above has its usual form in 70–100% of its verses.

---

## Reflexive, reciprocal and demonstrative pronouns

- **ἑαυτοῦ, ἐμαυτοῦ, σεαυτοῦ** → आफू, आफैँ, आफ्नो, आ-आफ्ना: primary. Unrendered: secondary
  to the noun or verb.
- **ἀλλήλων** → एक-अर्का, आपस, एउटाले अर्कोलाई: all those words primary, one record.
- **οὗτος** → यो, यी, यस-, यही; **ἐκεῖνος** → त्यो, ती, त्यस-: primary. Nepali also uses
  उनी, उहाँ or त्यो where Greek has οὗτος: still primary.
- **τοιοῦτος** → यस्तो, त्यस्तो: primary.
- A supplied कुरा after a demonstrative is secondary (see above).
- A demonstrative that only resumes a relative or participle (जो … त्यो) with its own
  οὗτος in Greek: primary to οὗτος.

The SBLGNT file gives the lemma ἑαυτοῦ to many plain αὐτούς and αὐτήν forms. Treat those as
αὐτός.

*Evidence:* ἀλλήλων → एक-अर्का or आपस 81 / 89%; true reflexive forms → an आफ- word 78 / 77%;
οὗτος → a यो-type word about 70–83%.

---

## NEQ and idioms

NEQ is a positive claim of no correspondence: supplied copulas, explanatory glosses, stray
quote tokens. When unsure, leave the word unrecorded.

Idioms have no Nepali-specific guidance: follow base §7.

---

## Scoring notes

- No scoring override. Fused negation with a light verb gives legitimate two-to-two records
  that the smearing signal will count; check this after a first run.
- A small stopword list is in `scoring_stopwords.py`.

---

## Not yet covered

- The Old Testament
