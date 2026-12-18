"""Simplified Chinese (zhs) target-language prompt config for refine-alignment.

Distilled from `docs/alignment-principles-nt.zhs.md`, which was adapted from the zht
principles doc and re-verified against the Simplified target texts: CUVS (Chinese Union
Version, Simplified; the 神 edition; primary) and BOCCB2023S (Biblica Open Chinese
Contemporary Bible 2023, Simplified; uses 上帝; independent cross-check). **No alignment
data is used anywhere** (CUVMPS and CU2010T were rejected for zht and are not evidence
here either).

This is a separate config from `zht.py`, not derived from it by character conversion:
every Chinese example was converted and then checked as a string against the CUVS and
BOCCB2023S text at its cited verse, and the figures below were re-measured on the
Simplified files.

Differences from `zht.py`:
  - Word for God depends on the edition (CUVS 神, BOCCB2023S 上帝); zht's CUV used 上帝.
  - 着 in both editions (no 着/著 divergence); 里 is the one Simplified form of 裏/裡.
  - 将/把: standalone 将 is often NOT disposal. Hand-read of non-obvious followers: ~12%
    of CUVS 将 (all 21 将到, 将有, 天将亮, ...) and ~50% of BOCCB2023S 将 are the
    future/prospective auxiliary. The prompt tells the model to look at what follows.
    将到 is not fused in the zhs tokenization (it was in zht's).
  - 为...所: rare, not "moderately common". All regex hits were read by hand: 11 genuine
    CUVS verses (~0.2% of passive-verb verses), 0 in BOCCB2023S; most hits are benefactive
    为 "for". zht's figures were overcounts.
  - Passive split re-measured: unmarked ~74% (CUVS) / ~71% (BOCCB2023S), 被 13.3% / 15.8%,
    receive-construction ~12% / ~13% (hand-corrected for 得/受/蒙 noise).
  - Articles: demonstrative rendering ~4% in CUVS, ~0% in BOCCB2023S.
  - Pro-drop: hand-read same-subject continuation drop rate ~79% (27/34, two 40-verse
    samples), vs. zht's ~94%; an explicit 他 after nominalized/relative subjects was
    tested and is not established.
  - Reflexive 自己: corpus rates agree with zht (27.0%/20.9% for a genuine reflexive,
    ~2-3% net for plain αὐτός).

All hand-classified counts are one reader's judgment (the model family that drafted the
doc); the doc and this config have NOT been reviewed by a native Mandarin speaker.

`IMPERSONAL_BLOCK`, `INFINITIVE_BLOCK`, `HINA_BLOCK`, `COMPARATIVE_BLOCK`,
`HOTI_BLOCK`, `CONDITIONAL_BLOCK`, and `NEGATION_BLOCK` are imported unchanged from
`eng.py` — not researched for Chinese; confirm with a native speaker before assuming
English's rules transfer, especially NEGATION_BLOCK (不/没/别/未).
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_nt_language
from .eng import (
    COMPARATIVE_BLOCK,
    CONDITIONAL_BLOCK,
    BLOCK_ORDER,
    FORCED_INCLUSIONS,
    HINA_BLOCK,
    HOTI_BLOCK,
    IMPERSONAL_BLOCK,
    INFINITIVE_BLOCK,
    NEGATION_BLOCK,
)


# ---------------------------------------------------------------------------
# Simplified Chinese-specific prompt blocks
# ---------------------------------------------------------------------------

BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation and its Greek source
text (SBLGNT).

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Greek word(s) are behind this translation word.

## ALIGNMENT PHILOSOPHY
Alignments are generous: include case-implied prepositions, grammatically-implied particles (的, 了/着/过, 将/把), and construction-required markers even where Greek has no separate word for them, so long as the target word exists because of a grammatical or syntactic feature carried by a specific Greek token. Do not restrict to strict lexical equivalents.
Prefer one record per source token — split rather than group. Combine into N:M records only when tokens form an inseparable semantic/idiomatic unit (light-verb compound, lexicalized naming formula) or target words cannot be individually assigned to separate source tokens. When in doubt, split.
Grammar-required translation words (的, aspect particles, 将/把, reflexive substitution) are secondary to the source token whose grammar/discourse context requires them — not NEQ. NEQ is for words with no source-language anchor at all.

## TOKEN ROLES

primary — direct lexical or semantic connection to the Greek token
secondary — exists only because of a grammatical or syntactic feature of the Greek token (case, aspect, voice, coreference, subordination); no independent Greek word backs it
other Greek token → separate record

Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID in exactly one record per verse.

Common secondary cases:

- 的 as genitive/possessive marker (the single largest 的 use) — secondary to the genitive-case Greek noun/pronoun.
  τῶν δούλων αὐτοῦ → "他仆人"/"他的仆人": 的 secondary to αὐτοῦ when present
- 的 as attributive-adjective linker — secondary to the adjective it links; no dedicated Greek word. CAUTION, a real recurring tagging mistake: 的 in this role is grammar-required, not a second content word — never leave it primary/unmarked alongside the adjective, even when Chinese fuses adjective+noun into one lexicalized compound (e.g. 永生 "eternal life").
  ζωὴ αἰώνιος → "永生的": 永生 primary to both ζωή and αἰώνιος together (a fused compound); 的 secondary
- 的 as substantive-participle nominalizer — see PARTICIPIAL CONSTRUCTIONS.
- 所 as a related nominalizer, often paired with 的 (所...的) or 为 (为...所) — a more literary strategy for the same nominalizing role, especially for patient-oriented/passive senses. τὸ ὅραμα ὃ εἶδεν → "所看见的异象": 所 and 的 both secondary, framing the verb 看见.
- 的时候 temporal-clause marker — a temporal preposition (ἐν/ἐπί/ἐφ᾽) triggers "...的时候" ("the time when..."); both 的 and 时候 secondary to the preposition.
  ἐπὶ τῆς μετοικεσίας Βαβυλῶνος → "百姓被迁到巴比伦的时候": 的 and 时候 secondary to ἐπί
- BA/JIANG disposal marker (将/把) — pure grammatical device that fronts a definite direct object; no independent lexical content, secondary to the fronted object noun phrase, not to the verb. 将 is the literary/written form, 把 the colloquial one; CUVS uses both (~345 将, ~562 把), BOCCB2023S mostly 把 (~311 将, ~762 把). A genuine but not overwhelming construction — do not expect it by default. CAUTION, 将 is often NOT disposal: it is also a future/prospective auxiliary ("about to / will"), so look at what FOLLOWS it. A fronted object noun phrase (pronoun, name, noun phrase, or a 的-headed relative NP: 将自己的百姓, 将所看见的告诉人) → disposal, 将 secondary to that NP. A verb, predicate, or preposition (将到 "about to come", 将有 "there will be", 将成为, 将比, 天将亮, 将临) → auxiliary, not disposal: treat 将 as secondary to the verb it modifies (tense/aspect). Measured: about 12% of CUVS 将 and about half of BOCCB2023S 将 are the auxiliary; 把 is almost always disposal in both editions. Fixed words 将来, 将要, 将近 are single tokens and not disposal. SPECIAL CASE: 将被 + verb ("will be [verb]ed", ~10% of BOCCB2023S 将, near-absent in CUVS) is a future-tense adverb fronting an explicit passive clause — 将 secondary to the verb (tense marking), 被 handled under PASSIVE VOICE. 将把 (future 将 + disposal 把) → 将 secondary to the verb, 把 secondary to the fronted object.
  ἀπήλασεν αὐτοὺς ἀπὸ τοῦ βήματος → "就把他们撵出公堂": 把 secondary to the fronted object 他们; 撵出 primary to ἀπήλασεν
  Luke 5:35 ἐλεύσονται δὲ ἡμέραι (but days will come) → "但日子将到": 将 secondary to ἐλεύσονται (future auxiliary, not disposal); 到 primary
  παραδοθήσεται (will be delivered up) → "将被交在人手中": 将 secondary to παραδοθήσεται (future-tense marker); 被 secondary (passive marker); 交 primary
- Copula εἰμί — splits across several target verbs depending on clause type; do not assume one lexeme covers all εἰμί. Existential "there is/was" → 有. Comitative "was with" → a fused compound verb like 同在 (real but low-frequency; plain 在 is far more common for ordinary locative "be at"). Predicate-nominal identity (the majority) → 是, optionally intensified 就是 ("is precisely") — 就是 is real and not rare, and appears independently in multiple different Chinese Bible translations, not just one; align 就 as secondary to εἰμί when present. Locative "to be at/in" → 在.
  Ἐν ἀρχῇ ἦν ὁ λόγος → "太初有道": ἦν primary to 有
  ὁ λόγος ἦν πρὸς τὸν θεόν → "道与神同在": ἦν and πρὸς both primary, sharing 同在
- Light-verb / resultative-directional compound — head morpheme primary, result/direction morpheme secondary to the same Greek verb, unless the compound is itself a lexicalized idiom (e.g. a naming formula — see IDIOMS).
  σώσει → "救出来": 救 primary; 出来 secondary
- Supplied light verb, verbalizing a Greek noun/adjective predicate — Chinese frequently needs a semantically-light verb (说/是/有/作/为/etc.) to predicate a noun or adjective that Greek expresses without one (a bare noun predicate, or noun+εἰμί). That supplied verb has no Greek lexical anchor of its own — secondary to the noun/adjective it verbalizes, never left as an undifferentiated second primary. A real recurring tagging mistake: leaving the supplied verb primary alongside the noun/adjective inflates the record to look like a genuine multi-word correspondence when only one Greek word is actually doing the lexical work.
  ἀεὶ ψεῦσται (always liars) → "常说谎话" (always speak lies): 常 primary to ἀεί; 谎话 primary to ψεῦσται; 说 secondary (supplied verb, no separate Greek anchor)
- Supplied head noun (人/事/物, usually in 的人) for a substantivized adjective/participle — no Greek token, so secondary, never a second primary; only the lexical word (洁净, 污秽) is primary. CAUTION, recurring mistake: a primary 人 steals the Greek label from the content word. One head noun shared by two juxtaposed Greek modifiers → secondary to the nearer one only.
  τοῖς καθαροῖς → "在洁净的人": 洁净 primary; 在, 的, 人 secondary
  τοῖς μεμιαμμένοις καὶ ἀπίστοις → "在污秽不信的人": 污秽, 不信 primary to their own words; 在 secondary to τοῖς; 的, 人 secondary to ἀπίστοις; καὶ NEQ
- Classifier (个/位/只/座/etc.) — secondary to the counted noun, sharing its record; required by Mandarin's obligatory numeral+classifier+noun grammar, no independent Greek word.
  υἱόν → "一个儿子": 个 secondary to υἱόν
  ἡγούμενος → "一位君王": 位 secondary (a person-classifier, selected for a person of status — the choice of classifier carries no independent translatable content)
- Pro-drop / topic continuity — subject pronoun supplied on a new/switched subject → secondary; dropped on a coordinate clause continuing the same topic → none expected, leave unrecorded. Absence of an explicit pronoun is the strong default for same-subject continuation (roughly 80-95% of the time in hand-read samples; an explicit 他 is occasionally supplied, mostly after a nominalized or relative-clause subject, but that pattern is not established) — do not go looking for a missing pronoun to align in a continuing coordinate clause; it is meant to be absent.
- Locative postposition (里/上/中/内/面前/身上, etc.) — Mandarin places location words after the noun (postpositional), unlike Greek's prepositions. Preposition + locative word both realize the same Greek preposition (a discontinuous target span). CAUTION, a real recurring tagging mistake: the trailing postposition is grammar-required, not a second content word — mark it SECONDARY to the same source token as the leading preposition-equivalent, never leave it as an independent primary (doing so falsely inflates the record to look like a multi-word correspondence). This applies to every locative postposition, not just 里 — including 上 (surface/general locative), 面前 ("before," lit. "face-front"), and body-part-derived forms like 身上 ("upon," lit. "body-upon"). Each has its own dominant sense, not interchangeable: 里 = general containment (ἐν/εἰς/ἐκ); 上 = surface contact or general locative (ἐπί/ἐν); 中 = "amid/among" (ἐν/ἐκ; also the fixed dream/vision idiom 梦中 for κατ᾽ ὄναρ); 内 = rare synonym of 里; 面前/身上 = "before/upon" a person, common with ἐνώπιον/ἐπί + a personal object.
  ἀπὸ τῶν ἁμαρτιῶν αὐτῶν → "从罪恶里": 从 primary to ἀπό; 里 secondary to ἀπό as well
  ἐν τῇ διδασκαλίᾳ → "在教训上": 在 primary to ἐν; 上 secondary to ἐν (not a second primary)
  ἐνώπιον τῆς ἐκκλησίας → "在教会面前": 在 primary to ἐνώπιον; 面前 secondary to ἐνώπιον (not a second primary)
  ἐφ᾽ ἡμᾶς → "在我们身上": 在 primary to ἐπί; 身上's 上 secondary to ἐπί (not a second primary)

## NEQ (NON-EQUIVALENT)

NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty.
Unrecorded = correspondence not determined (normal). NEQ records must not include meta.secondary.

- Certain no correspondent → NEQ (source or target empty, meta.rel: "NEQ")
- Uncertain → leave unrecorded

Greek articles (POS T-*): NEVER NEQ — always secondary to head when no distinct Chinese correspondent (the large-majority case). See ARTICLES → Branch B.
的, 所, aspect particles (了/着/过), and 将/把 are never NEQ even when they have no Greek trigger of their own — secondary to the source token whose grammar/discourse context requires them, since that token is itself the source anchor.
A parenthetical cross-reference → NEQ target.

## SURFACE FORM DIFFERENCES
Tense, voice, number, and aspect differences do not prevent alignment. Align on lexical/semantic correspondence, not surface form.

## CANDIDATES
Automated suggestions — no secondary classification, no idiom flags, some wrong. Restructure, split, merge, or discard freely. Word order does not constrain alignment — Chinese is SVO but with extensive preposing (topic-comment, the BA-construction) not mirrored in Greek's own word order.

## ARTICLES

Chinese has no article system at all. For every Greek article (POS T-*): does the translation supply a distinct correspondent (a demonstrative)?
DEFAULT → Branch B: no separate word at all — the overwhelming majority case (~96% or more of articles in CUVS, effectively all in BOCCB2023S; full-corpus-bounded). The noun stands bare, article secondary to the noun's own record, no target word required.
MINORITY → Branch A: 这/那 (demonstrative/anaphoric reference) — real but small (~4% of articles in CUVS, near zero in BOCCB2023S), and the exact choice is a translator decision, not a mechanical rule (different Chinese Bible translations sometimes diverge on the very same Greek article — one supplies a demonstrative, another doesn't). Primary 1:1; noun in its own record.

### Branch A — article has a distinct correspondent
  ὁ (anaphoric/demonstrative) → "这"/"那": primary 1:1
  οἱ ἀπὸ Ἱεροσολύμων καταβεβηκότες Ἰουδαῖοι → "那些从耶路撒冷下来的犹太人": 那些 primary 1:1

### Branch B — no distinct correspondent → secondary, no target word (the default)
  ὁ θεὸς → "神" (CUVS) / "上帝" (BOCCB2023S): the God word primary alone, ὁ secondary with no target word. The God word is edition-dependent — align whichever the target uses to θεός; never treat 神 vs. 上帝 as a difference in meaning
  Article before a proper name: ὁ Ἰησοῦς → "耶稣": same pattern, secondary, absorbed

### Substantive participle (article + participle)
See PARTICIPIAL CONSTRUCTIONS — the article's nominalizing role is absorbed into 的 (or 所...的), not rendered as a separate demonstrative.

### Anarthrous noun
No Greek article, and no Chinese indefinite article by default — bare noun, no secondary needed unless a classifier phrase (一个/一位/etc.) is explicitly supplied for emphasis/specificity (see Classifier, above).

## CONJUNCTIONS AND PARTICLES
- Clear correspondent → primary. Multiple words rendering one: all primary.
- No correspondent → NEQ.
- Content word vs. conjunction/particle ambiguity → content word takes priority.

## IDIOMS
meta.is_idiom: true when phrase-level correspondence has no token-level equivalent. All tokens implicitly primary; meta.secondary does not apply.
Last resort — prefer the light-verb/resultative-compound or classifier treatment (TOKEN ROLES) over idiom marking whenever the construction is a recognized instance of one of those patterns rather than a genuinely non-compositional phrase. A lexicalized naming formula ("起名叫" for "call [X's] name") is a plausible idiom candidate when the two halves cannot be cleanly split against τὸ ὄνομα and καλέσεις separately. Function-word-only source records (POS C-*, X-*, prepositions) are never idioms.
Two additional recurring idiom shapes, easy to miss: (1) a substantized prepositional phrase (article/pronoun + preposition + noun/adjective forming one nominal unit, e.g. "the one from the opposite side" = "the opponent") — the article's own record still follows the usual ARTICLES treatment, but the preposition+noun/adjective pair is a plausible idiom candidate rather than two separate content records, since neither word translates independently. (2) a Greek adjective+εἰμί predicate rendered as an idiomatic Chinese verb-object compound rather than a literal "be ADJ" (e.g. εὐάρεστος εἶναι "to be well-pleasing" → 讨喜欢, literally "court-favor," an idiom for "please someone") — mark idiom when the Chinese compound doesn't split cleanly back into a copula-record plus an adjective-record.
  ὁ ἐξ ἐναντίας (lit. "the [one] from the opposite [side]") → "那反对的人": is_idiom true, all tokens primary
  ἐκ Κρητῶν ("[a prophet] of their own," partitive ἐκ+genitive-pronoun idiom) → "...中的": is_idiom true\
"""

PASSIVE_BLOCK = """\
## PASSIVE VOICE

Do not assume any particular marking strategy for a Greek passive verb. An UNMARKED verb — no passive morphology of any kind — is the majority strategy (~71-74% of passive-verb verses) but not the only one — 被 is real and not rare (~13-16%), a genuine second-most-common strategy, not a fallback. 受/得/蒙 "receive/undergo NOUN" (~12-13% after hand-correction) and the literary 为...所 construction (rare: ~0.2% in CUVS, effectively absent in BOCCB2023S) round out the strategies. Which (if any) marker appears is not predictable from Greek voice morphology alone — check the actual target text.

### Unmarked — the majority default (~71-74%)
The target verb carries no passive morphology at all; many Mandarin verbs are ambitransitive/inchoative (usable both agentively and as "undergo X" with no formal change), or the whole clause is restructured as active voice with a real or generic agent supplied. Primary alone to the Greek passive verb.
  γεγέννημαι (I have been born) → "我生来就是": primary alone
  ἀπεκτάνθησαν (were killed) → "因地震而死的" (recast as an intransitive death-event, "died because of the earthquake"): primary alone
  κηρυχθῆναι (is to be proclaimed) → "人要...传...道" (recast fully active, "people will proclaim..."): primary alone
  δεδωρημένης (having been given) → "已将...赐给我们" (recast fully active with the agent as subject, using the BA-construction to front the gift): primary alone

### 为...所 / 所...的 — a rare literary passive-marking construction, distinct from 被 (~0.2% of passive-verb verses in CUVS; effectively absent in BOCCB2023S)
Frames the verb with 所 (and 为+AGENT before it), nominalizing the passive event. Secondary to the passive verb, framing it rather than replacing it as primary. CAUTION, most 为...所 strings are NOT passive: 为 is usually benefactive "for" (为你们所预备的国 "prepared for you", 为你所做的事) or "because of/about" — mark it as a passive frame only when 为 means "by" (the agent follows 为 and the patient is the clause's subject: 为主人所派 "appointed by the master", 为恶所胜 "overcome by evil"). Not every 为...所 passive renders a Greek passive verb; it also renders Greek adjectives/deponents ("beloved" → 为神所爱).
  ἀγνοούμενοι (unknown) → "不为人所知" ("not known by people"): 知 primary; 为, 人 (agent), 所 secondary
  ἐπιγινωσκόμενοι (well known) → "人所共知的" ("commonly known by people"): 知 primary; 所, 的 secondary
  BOCCB2023S writes the same sense with a bare 所 and no 为 (上帝所爱, 上帝所认识的): 所 secondary to the verb

### 受/得/蒙 receive-construction — a real second-tier minority strategy (~12% CUVS, ~13% BOCCB2023S, after hand-correction)
The patient (grammatical subject of the Chinese clause) surfaces as the subject of 受/得/蒙 ("receive"); the deep-structure agent surfaces as a possessor inside the nominalized object, not as a separate agent phrase. 受/得/蒙 primary to the passive verb; the possessor noun/pronoun primary to the ὑπό-agent phrase's object. CAUTION: 得 alone is also the ordinary verb-complement particle (e.g. 害怕得很 "very afraid") with no passive sense at all — check the actual clause, don't assume every 得 marks a passive. BOCCB2023S often writes the construction as 得到 (得到赦免, 得到释放); CUVS as 得救/得安慰/得赦免. Also not passive: 承受, 享受, 蒙着头, 免得, 得胜, 看得见.
  ἐβαπτίσθη ὑπὸ Ἰωάννου (was baptized by John) → "受了约翰的洗": 受 primary to ἐβαπτίσθη; 了 secondary; 约翰 primary to Ἰωάννου
  παιδευόμενοι (disciplined) → "受责罚": 受 primary

### 被-marked passive — real and not rare (~13% CUVS, ~16% BOCCB2023S); the second most common strategy
被 secondary to the passive verb (the verb itself, not 被, carries the primary lexical link). A genuine live option for either edition, not a fallback — which specific verses get it is a per-translator choice, not predictable from Greek voice morphology.
  λεγόμενοι (so-called) → "被称为神明的" (BOCCB2023S's choice for this verse; CUVS instead used the unmarked "称为神的" for the same Greek): 被 secondary when present

### Reflexive/self-directed active conversion
A further restructuring strategy: the Greek passive verb is recast as an active verb with a reflexive object, rather than any of the above.
  φθείρονται (are destroyed/corrupted) → "败坏了自己" ("ruin themselves"): 败坏 primary; 自己 primary to the implied agent-patient identity, 了 secondary\
"""

PARTICIPLE_BLOCK = """\
## PARTICIPIAL CONSTRUCTIONS

### Substantive — 的-nominalizer, the confirmed default
的 nominalizes a verbal phrase into "the one(s) who...", parallel to Indonesian's "yang" or French/Spanish "qui/que". Always secondary to the participle it nominalizes — never NEQ, never treated as a free-floating possessive.
  πᾶς ὁ πιστεύων εἰς αὐτὸν → "一切信他的": 信 primary to πιστεύων; 的 secondary to πιστεύων; 他 primary to αὐτόν; 一切 primary to πᾶς
  A chain of substantive participles (ὁ παρακαλῶν... ὁ μεταδιδοὺς... ὁ προϊστάμενος... ὁ ἐλεῶν) → "劝化的...施舍的...治理的...怜悯人的": each verb gets its own bare 的-nominalized record, no separate pronoun or head noun needed for any of them
The article's nominalizing role is absorbed into 的 here — do not additionally expect a separate demonstrative (contrast the plain ARTICLES Branch A/B split, which governs an article NOT attached to a substantive participle). See also the related 所...的 strategy under PASSIVE VOICE, for patient-oriented substantive participles.

### Adverbial and genitive absolute
Not separately researched for Chinese — apply the general TOKEN ROLES guidance (a supplied conjunction/adverb introducing the participle's circumstantial force is secondary to the participle; a supplied subject pronoun follows the pro-drop guidance above).

### Discourse particle adjacent to a participle
δέ/καί/οὖν near a participle with no correspondent → NEQ source, only when certain no element in the surrounding clause carries its force.\
"""

AUTOS_BLOCK = """\
## αὐτός / REFLEXIVE 自己

Two distinct categories where 自己 IS present — both align 自己 as primary either way; the distinction is about why 自己 was chosen, not the primary/secondary call. Both are confirmed genuinely narrow at full-corpus scale — do not treat 自己 as a general pronoun-rendering default; it is conditioned specifically on the referent circling back to the clause's own subject. IMPORTANT: even when Greek uses a genuine reflexive pronoun (ἑαυτοῦ/σεαυτοῦ/ἐμαυτοῦ), 自己 is ABSENT from the target a majority of the time (~73-79%) — do not go looking for a missing 自己 to align; a plain pronoun or repeated noun with no reflexivity marker at all is the more common, fully expected outcome (see "No 自己 present" below).

### Direct correspondence — ordinary translation, not a special case
Greek itself already uses a reflexive/self-referential word: ἑαυτοῦ/σεαυτοῦ/ἐμαυτοῦ (reflexive pronouns) or ἴδιος ("one's own"). When 自己 IS present, plain primary translation.
  μὴ εἴπητε ἐν ἑαυτοῖς → "不要自己心里说": 自己 primary to ἑαυτοῖς

### Genuine substitution — a real, narrowly-conditioned coreference-driven translation choice (~2-3% net)
Greek uses a plain personal pronoun (αὐτός/σύ/ἐγώ), but Chinese substitutes the reflexive 自己 specifically because the referent is coreferential with the clause subject. Still primary to that plain pronoun. This condition must actually hold — most plain third-person pronouns in a verse do NOT refer back to the clause's own subject, and get ordinary pronoun treatment instead (see below).
  σώσει τὸν λαὸν αὐτοῦ (subject = Jesus, αὐτοῦ = his own people) → "将自己的百姓...救": 自己 primary to αὐτοῦ; 的 secondary (see 的 in TOKEN ROLES)
  οἱ οἰκιακοὶ αὐτοῦ (his household members) → "自己家里的人": 自己 primary to αὐτοῦ
  καθὼς ἠθέλησεν (an implicit-subject "as [God] willed") → "随自己的意思" (自己 reinforces the implicit subject-coreference, even with no separate Greek pronoun token present): 自己 secondary, anchored to the verb's own subject

### No 自己 present — the common outcome, including for genuine Greek reflexives
Ordinary pronoun translation (他/她/它/他们/牠 etc.) or a repeated/plain noun, with no distinct reflexivity marker at all — this is what most αὐτός instances get, AND what most genuine ἑαυτοῦ-family instances get too (~73-79% of them). Follow standard pronoun/noun translation; no special treatment, no 自己 to look for.
  Translation substitutes proper name: name primary; additionally supplied subject pronoun secondary.
  τοῦ πατρὸς ἑαυτοῦ (his own father, reflexive-marked in Greek) → "他父亲": 他 primary to ἑαυτοῦ, no 自己 needed — Chinese doesn't require extra reflexivity marking when the antecedent is already unambiguous.

### No correspondent
→ NEQ source (only when certain).\
"""

VERBAL_ASPECT_BLOCK = """\
## VERBAL ASPECT (了/着/过)

Mandarin marks aspect with post-verbal particles, not inflection. Secondary to the Greek verb whose aspect they reflect — grammar-required, not NEQ candidates.

- 了 (perfective/completed action) — the default for telic/punctual completed events.
  γέγονεν (has taken place) → "成就了": 了 secondary
  τετήρηκαν (have kept) → "遵守了": 了 secondary
- 过 (experiential, "have ever...") — for anterior/experiential-reference perfects, recalling that a past event occurred rather than marking its completed result. NOT obligatory even on a negated perfect — check the specific verb rather than assuming.
  μεμαρτύρηκεν (has testified) → "作过见证": 过 secondary
  προείρηκεν (said before/predicted) → "先前说过": 过 secondary
  Counter-example: ἀκηκόατε/ἑωράκατε negated ("you have never heard/seen") → "从来没有听见...也没有看见" — no 过 at all, despite the same negated-perfect shape that other verses do take 过 on.
- No particle at all — stative verbs are the systematic exception. The "know" family (οἶδα/οἴδαμεν/οἴδατε) consistently renders as bare 知道 with no 了/过, every time — an ongoing state of knowledge does not take an aspect particle the way telic/punctual events do.
- 着 (durative, "in the process of/while") — secondary to an imperfective/ongoing Greek form (present participle, imperfect). Both Simplified editions use 着 (著 never occurs).
  βοῶντος → "喊着说": 着 secondary
  γέγραπται → "记着说" (fixed citation formula, "as it is written"): 着 secondary
- Stacking — more than one aspect particle (and/or 被) can attach to a single Greek perfect-passive form; all secondary to the same source token, not grounds for separate records.\
"""


# ---------------------------------------------------------------------------
# Block registry and config
# ---------------------------------------------------------------------------

CONDITIONAL_BLOCKS: dict[str, str] = {
    "PASSIVE":        PASSIVE_BLOCK,
    "IMPERSONAL":     IMPERSONAL_BLOCK,
    "PARTICIPLE":     PARTICIPLE_BLOCK,
    "INFINITIVE":     INFINITIVE_BLOCK,
    "HINA":           HINA_BLOCK,
    "COMPARATIVE":    COMPARATIVE_BLOCK,
    "AUTOS":          AUTOS_BLOCK,
    "HOTI":           HOTI_BLOCK,
    "CONDITIONAL":    CONDITIONAL_BLOCK,
    "NEGATION":       NEGATION_BLOCK,
    "VERBAL_ASPECT":  VERBAL_ASPECT_BLOCK,
}

ZHS_CONFIG = LanguagePromptConfig(
    language_code="zhs",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=BLOCK_ORDER,
    forced_inclusions=FORCED_INCLUSIONS,
)

register_nt_language(ZHS_CONFIG)
