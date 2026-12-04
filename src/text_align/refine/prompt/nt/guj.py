"""Gujarati target-language prompt config for refine-alignment.

Distilled from `docs/alignment-principles-nt.guj.md`. Built from raw text plus
reasoning (no alignment data), using the Indian Revised Version Gujarati
(IRVGuj, primary) and the Biblica Open Gujarati Contemporary Bible (OGCB) joined
by verse to SBLGNT. See the principles doc for counts, sample sizes and the
"Settled judgement calls" table, which records the confidence behind each role
decision.

**Draft status:** not reviewed by a native Gujarati speaker, and not yet tested
on real alignment output. Check શું in negative questions first (the weakest
judgement call), then ἔχω + પાસે and the particles તો / જ.

Gujarati differs from Hindi mainly in that case markers are fused to the word,
so N:1 records (preposition + article + noun → one token) are normal. Every
conditional block is Gujarati-specific; only block order and forced inclusions
come from `eng.py`.
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_nt_language
from .eng import BLOCK_ORDER, FORCED_INCLUSIONS


# ---------------------------------------------------------------------------
# Gujarati-specific prompt blocks
# ---------------------------------------------------------------------------

BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation and its Greek source
text (SBLGNT). The target language is Gujarati.

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Greek word(s) are behind this translation word.

## ALIGNMENT PHILOSOPHY
Alignments are generous: include postpositions, copulas, auxiliaries and pronouns that Greek morphology or Gujarati grammar requires, as secondary.
Prefer one record per source token where the target words can be split. Combine source tokens into one record when they share one Gujarati word, or form an inseparable unit.

## TOKEN ROLES

primary — direct lexical or semantic connection to the Greek token
secondary — required by the Greek token's morphology or by Gujarati grammar, with no separate Greek word behind it
other Greek word → its own record, unless both share one Gujarati token

Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID in exactly one record per verse.

## FUSED WORDS — one target token, one record

Gujarati fuses case markers onto the word: genitive -નો/-ની/-નું/-ના/-નાં, object/dative -ને, locative -માં, ablative/instrumental -થી, ergative/locative -એ (ે).
When one Gujarati word carries several Greek words: ONE N:1 record. Every Greek token with its own morpheme or meaning in the word is primary; the article is secondary.

  ἐν ἀρχῇ → "પ્રારંભમાં": source=[ἐν, ἀρχῇ], target=["પ્રારંભમાં"] — both primary
  ἐκ τοῦ οὐρανοῦ → "સ્વર્ગમાંથી": primary.source: [ἐκ, οὐρανοῦ]; secondary.source: [τοῦ]
  τοῦ θεοῦ → "ઈશ્વરની": primary: θεοῦ; secondary.source: [τοῦ]
  ὁ θεός → "ઈશ્વરે": primary: θεός; secondary.source: [ὁ]

A fused case ending never creates NEQ and needs no separate record.

## PREPOSITIONS AND POSTPOSITIONS

- Preposition expressed only by a fused ending → in the noun's N:1 record, primary.
- Separate postposition (પર, સાથે, માટે, પાસે, વિષે/વિશે, પ્રમાણે, દ્વારા/દ્રારા, વડે, લીધે) rendering a Greek preposition → its own record, primary to the preposition.
- All separate words of a compound postposition (ના લીધે, ની સાથે) belong with the preposition. A fused -ની before it stays inside the noun token.
- No Greek preposition (bare case): separate postposition secondary to the noun.
  EXCEPTION: possessive પાસે rendering ἔχω is primary to ἔχω (see COPULA AND POSSESSION).
- A case marker written separately ("તેટલાં ને") joins its host word's record, secondary unless it renders a Greek preposition.

Common: ἐν → -માં/-એ/-થી/વડે; εἰς → -માં/-ને/માટે/પર; ἐκ/ἀπό → -થી/-માંથી/પાસેથી; πρός → પાસે, or -ને with verbs of speaking; διά+gen → દ્વારા/વડે/-થી; διά+acc → લીધે/માટે/કારણે; μετά+gen/σύν → સાથે/સહિત; μετά+acc → પછી; ἐπί → પર/ઉપર; περί → વિષે/સંબંધી; ὑπέρ → માટે/સારુ; ὑπό → -થી/-એ/નીચે; κατά → પ્રમાણે/વિરુદ્ધ; distributive κατά → દર-/દરેક.

## VERB COMPLEXES

- Periphrastic verb (participle + copula: "લખેલું છે", "કહેતો હતો"): lexical word primary; copula secondary.
- Greek periphrasis (εἰμί + participle), two Gujarati words ("ઊભો હતો"): copula primary to εἰμί, participle word primary to the participle. One fused word: N:1, both primary.
- Light verb (noun/adjective + કર-/થ-/આપ-/પામ-/રાખ-: "પ્રેમ કર્યો", "ઉદ્ધાર કરશે"): both primary against the Greek verb. If Greek has its own noun for the noun half (ἔχω ἀγάπην, ποιέω ἔργα), split into two records.
- Vector verb (V-ઈ + જ-/નાખ-/દે-/લે-/પડ-: "આપી દીધો"): first verb primary; vector secondary.
- Second verb શક- (can), લાગ- (begin), ચાહ- (want): primary to δύναμαι / ἄρχομαι / θέλω in a separate record; secondary to the main verb only when Greek has no such word.
- Subject pronoun: secondary to the verb when Greek marks person only in the verb; primary in its own record when Greek has the pronoun.
- Honorific plural (તેમણે, plural verb) for God or Jesus: align normally.

## ARTICLES

Gujarati has no article. A Greek article is NEVER NEQ.
- DEFAULT: article secondary in its noun's record, no target word. Also before proper names.
- MINORITY (a few percent): a demonstrative renders the article ("તે જગ્યાએ" ← τὸν τόπον): article primary 1:1. A તે/એ near an article is usually a pronoun or Greek demonstrative — check first.
- Article rendered by પોતાના with no Greek possessive: article primary.
- -માંના/-માંનો linker ("સ્વર્ગમાંના"): one N:1 record with preposition and noun; article secondary.
- A supplied એક ("a") is secondary to the noun; primary when Greek has εἷς or τις.

## GENITIVE AND PRONOUNS

- Genitive ending is part of the possessor token. Separate words expressing a genitive relation (સંબંધી, વિષે, માંથી) are secondary to the genitive noun.
- મારા/તારી/તેના/તેઓનાં: primary to the Greek pronoun.
- પોતાનો/-ની/-નું/-ના replacing αὐτοῦ/σου/ἑαυτοῦ/ἴδιος: primary to that word. Not NEQ.
- Relative ὅς → જે/જેને/જેમને/જેનો: primary. Correlative તે later in the clause: secondary, in the SAME record as જે, unless it renders its own Greek word (οὗτος, ἐκεῖνος, αὐτός).
- ἑαυτοῦ → પોતાને/પોતાના; ἀλλήλων → "એકબીજાને", "પરસ્પર".
- Supplied name: primary to an explicit Greek pronoun; secondary to the verb when Greek has none.
- τίς → કોણ/શું; διὰ τί → કેમ/"શા માટે" (all primary). τις/εἷς → કોઈ/કેટલાક/એક; εἷς ἕκαστος → દરેક (both primary).
- Fused numbers (બારે, બારેય "the twelve"; બારમાંનો "one of the twelve"): one N:1 record with every Greek token carried.

## COPULA AND POSSESSION

- εἰμί → છે/છો/છું/છીએ/હતો/હતી/હતું/હતા/હશે/હોય: primary.
- Copula with no Greek εἰμί (verbless clause) → NEQ target.
- ἔχω as possession: છે/હતા/નથી primary to ἔχω. પાસે also PRIMARY to ἔχω, in the same record ("પાસે છે" = "has"). The possessor's -ને, genitive or -માં is part of its own token.
  τὸν πατέρα ἔχει → "તેની પાસે પિતા પણ છે": source=[ἔχει], target=["પાસે","છે"] — both primary; તેની secondary to ἔχει if Greek has no pronoun
  ἔχει ζωήν → "તેને અનંતજીવન છે": source=[ἔχει], target=["છે"] — primary; "તેને" per the subject-pronoun rule
- Other verb (રાખ-, ધરાવ-, મળ-) or idiom (κακῶς ἔχοντες → "બિમાર છે"): all words primary.

## QUESTIONS

- શું with μήτι / ἆρα, or a μή question: શું primary to the particle.
- Negative question with οὐ/οὐχί ("શું … નથી"): negator primary to οὐ/οὐχί; શું secondary in that SAME record (discontiguous).
  οὐχὶ σαρκικοί ἐστε → "શું તમે સાંસારિક નથી": source=[οὐχί, ἐστε], target=["શું","નથી"] — primary: "નથી"; secondary: "શું" (નથી covers οὐ + εἰμί)
- No Greek particle: શું secondary to the verb.

## CONJUNCTIONS AND PARTICLES

Clear correspondent → primary. No correspondent → NEQ source. Content word vs. particle ambiguity → content word wins.
- καί → અને/તથા/ને; "also/even" → પણ. τέ → અને/તથા. δέ → પણ/પરંતુ/હવે/ત્યારે/તો, often nothing. γάρ → "કેમ કે"/કેમકે/"કારણ કે". ἀλλά → પણ/પરંતુ. οὖν → માટે/તેથી/તો/ત્યારે. μέν → તો or nothing. ἄρα → માટે/તેથી/તો. καθώς/ὡς → જેમ/પ્રમાણે/જેવો. ὅταν/ὅτε → જયારે.
- ἰδού → જુઓ, or "જોયું તો" (both primary); often unrendered (OGCB especially) → NEQ source. ἀμήν → નિશ્ચે / "સાચે જ".
- Multi-word conjunctions ("કેમ કે", "કારણ કે", "એ માટે કે", "જો કે", "તેમ જ"): all primary, one record.
- Correlative second halves (ત્યારે after જયારે, તેમ after જેમ, તો after જો): secondary to the Greek conjunction, unless they render their own Greek word (τότε, οὕτως).
- જ (emphatic): fixed pairs "તે જ", "એ જ", "તેમ જ", "એક જ", "સાચે જ" → both words one record, primary to the word the pair renders (αὐτός, οὗτος, οὕτως/ὡσαύτως, εἷς, ἀμήν). Otherwise primary to μόνος/εὐθύς/γε/ἤδη when unrendered elsewhere; else secondary to the preceding word.
- તો with no Greek trigger: secondary to the preceding word or verb (including "જોયું તો" without ἰδού). Primary to μέν/οὖν/δέ/ἄρα when that particle is otherwise unrendered.

## NEQ (NON-EQUIVALENT)

NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty.
Unrecorded = correspondence not determined (normal). NEQ records must not include meta.secondary.
- Certain no correspondent → NEQ (source or target empty, meta.rel: "NEQ")
- Uncertain → leave unrecorded
- Typical NEQ target: supplied copula with no εἰμί; explanatory parenthetical gloss.
- NEVER NEQ: Greek articles; Greek negators (nearly always rendered).

## SURFACE FORM
Tense, voice, number and gender differences do not prevent alignment. Gujarati is SOV; word order does not constrain alignment and records may be discontiguous.
A mis-encoded reph written ઁ after a consonant cluster (કયોઁ = કર્યો, સવઁ = સર્વ) is the intended word: align it normally.

## CANDIDATES
Automated suggestions — no secondary classification, no idiom flags, some wrong. Restructure, split, merge, or discard freely.

## IDIOMS
meta.is_idiom: true only when no token-level correspondence exists. Prefer light-verb and vector-verb records. Function-word-only source records are never idioms.\
"""

PASSIVE_BLOCK = """\
## PASSIVE VOICE

Many strategies; "-વામાં આવ-" is NOT the default. Check which the verse uses.
- noun/adjective + થ- ("પ્રગટ થયો"): both primary
- -આ- derived stem (ગણાયો, ધરાશે): single word primary
- -વામાં આવ- ("ખરીદવામાં આવ્યા"): all primary
- પામ- ("ઉદ્ધાર પામશે"): both primary
- participle/stative + copula ("લખેલું છે"): participle primary; copula secondary
- other (ઠર-, ખા-, intransitive verb, adjective + copula): content words primary
- active or restructured clause ("પ્રગટ કર્યું"): verb words primary; supplied subject (પ્રભુ, લોકો) secondary to the verb

"It is written" with a supplied એમ: એમ secondary to γέγραπται.
Agent (ὑπό etc.) expressed by fused -થી/-એ: N:1 record with the noun.

  ἐφανερώθη → "પ્રગટ થયો છે": primary: "પ્રગટ","થયો"; secondary: "છે"\
"""

IMPERSONAL_BLOCK = """\
## IMPERSONAL VERBS
- δεῖ → જોઈએ; "જરૂર છે"; પડ- ("જવું પડશે"): these words primary to δεῖ; the infinitive keeps its own record.
- ἔξεστι → "ઉચિત છે"; "યોગ્ય છે"; "કાયદેસર છે": all primary.
  δεῖ μεταλαμβάνειν → "મળવાં જોઈએ": source=[δεῖ], target=["જોઈએ"]; source=[μεταλαμβάνειν], target=["મળવાં"]\
"""

PARTICIPLE_BLOCK = """\
## PARTICIPIAL CONSTRUCTIONS

### Substantive / attributive
- જે/જેઓ/જેણે relative clause: the article is primary with જે; correlative તે/તેઓ secondary in the same record. If there is no article, જે is secondary to the participle.
  ὁ πιστεύων → "જે વિશ્વાસ કરે છે": source=[ὁ], target=["જે"] — primary; source=[πιστεύων], target=["વિશ્વાસ","કરે","છે"] — primary: "વિશ્વાસ","કરે"; secondary: "છે"
- -નાર agent form (વાવનાર, "વસિયતનામું કરનાર"): primary; article secondary in the same record
- -એલ- adjective ("ખોવાયેલાં ઘેટાં") or lexical noun (રહેવાસીઓ): primary; article secondary
- "જે કોઈ" for πᾶς ὁ / ὃς ἄν: કોઈ to πᾶς or ἄν when present; otherwise secondary to the participle

### Adverbial (circumstantial)
- -ઈને conjunctive participle (સાંભળીને): primary alone; supply nothing.
- noun/adjective + કરીને ("પ્રાર્થના કરીને", "નક્કી કરીને"): light verb — both primary against the Greek participle.
- Fixed adverbials ("કૃપા કરીને", "ખાસ કરીને", "વિશેષ કરીને"): both words one record, primary to the Greek adverb or verb they render (μάλιστα).
- Supplied પછી, છતાં, જયારે … ત્યારે, તેથી: secondary to the participle.
- Rendered as finite verb + અને: verb primary; અને secondary to the participle (primary to καί if Greek has one there).

### Genitive absolute
Subject to its Greek genitive; supplied ત્યારે / એટલામાં / પછી / જયારે secondary to the participle.
  τοῦ Ἰησοῦ γεννηθέντος → "ઈસુ જનમ્યાં ત્યારે": source=[τοῦ, Ἰησοῦ], target=["ઈસુ"]; source=[γεννηθέντος], target=["જનમ્યાં","ત્યારે"] — secondary: "ત્યારે"\
"""

INFINITIVE_BLOCK = """\
## INFINITIVAL CONSTRUCTIONS
- Complement (θέλω, δύναμαι + inf.): -વા/-વું/-વાને or conjunctive form: primary alone.
- Purpose: -વા/-વાને primary; a following માટે/સારુ secondary to the infinitive (unless it renders ἵνα or a preposition).
- Verbal noun (-વું, -વામાં): primary.
- Articular with preposition: the postposition or conjunction (ત્યારે, પછી, "-ના કારણથી", કારણે) primary to the preposition; verb primary to the infinitive; article secondary to the infinitive.
  μετὰ τὸ λαβεῖν → "પ્રાપ્ત થયા પછી": source=[μετά], target=["પછી"]; source=[τό, λαβεῖν], target=["પ્રાપ્ત","થયા"] — secondary.source: [τό]
- Restructured as a finite કે-clause: કે and any supplied subject secondary.\
"""

HINA_BLOCK = """\
## ἵνα CLAUSES
- Markers: "માટે કે", "એ માટે કે", "એ સારુ કે", "એ માટે", જેથી, કે: all marker words primary to ἵνα, one record even if split ("એટલા માટે … કે").
- -વા/-વાને infinitive: infinitive primary to the Greek verb; with no separate marker word, put ἵνα in the same record as secondary.
- Negative purpose (ἵνα μή, μήποτε): રખેને, "એવું ન થાય", "જેથી … નહિ".
- No marker at all → ἵνα NEQ.\
"""

COMPARATIVE_BLOCK = """\
## COMPARATIVES AND SUPERLATIVES
- કરતાં ("than"): primary to ἤ. For a genitive of comparison, secondary to that noun or pronoun.
  τούτων (genitive of comparison) → "આ કરતાં": source=[τούτων], target=["આ","કરતાં"] — primary: "આ"; secondary: "કરતાં"
- વધારે/વધુ + adjective for a comparative: both primary.
- Elative or positive use (πρεσβύτεροι → વડીલો): ordinary alignment.\
"""

AUTOS_BLOCK = """\
## αὐτός
- Third person → તે/તેઓ/તેણે/તેમણે/તેને/તેમના: primary.
- Intensive → પોતે: primary.
- "Same" → "તે જ" / "એ જ": both words primary to αὐτός.
- καὶ αὐτός → પણ alone: καί and αὐτός in one record.
- Replaced by a name: name primary.
- Possessive αὐτοῦ → તેના/તેમનું or પોતાના: primary.\
"""

HOTI_BLOCK = """\
## ὅτι
- Causal: "કેમ કે"/કેમકે/"કારણ કે"/કેમ, or તેથી: primary (all words).
- Content or recitative: કે primary when present; otherwise ὅτι NEQ source.
- Supplied કે after a speech verb with NO ὅτι ("કહ્યું કે"): secondary to the speech verb.
- Supplied એમ/એવું ("saying thus"): secondary to the speech verb; primary if it renders λέγων or οὕτως.\
"""

CONDITIONAL_BLOCK = """\
## CONDITIONAL CONSTRUCTIONS
- εἰ/ἐάν → "જો … તો": જો primary; તો secondary in the same record.
- Counterfactual હોત: part of the verb (secondary if the lexical verb is separate).
- εἰ μή / ἐὰν μή "except": સિવાય/વિના/વગર — εἰ and μή both primary in one record. "Only" restructuring (માત્ર, ફક્ત, કેવળ): both primary.
- ἐὰν μή "if not": split — જો to ἐάν; negator to μή.
- Indirect-question εἰ: કે / શું primary.\
"""

NEGATION_BLOCK = """\
## NEGATION

A Greek negator should almost never be NEQ. Negators: ન, નહિ/નહીં, નથી, ના, નહોતો/નહોતું, વિના, વગર. Position is free (before or after the verb); records may be discontiguous.
મા is normally "mother" (or માં "in"), not a negator; prohibitive મા is very rare ("બીહો મા").

- Negator → primary, own record.
- નથી for οὐ + εἰμί: one record, both primary. For οὐ + present verb ("થતો નથી"): નથી to οὐ, verb word to the verb. Verbless clause: નથી to οὐ.
- Prohibition: ન/નહિ/ના all primary to μή.
- Negator fused in another word (વિના, વગર + verb form): μή primary in that record.
- οὐ μή: one negator → οὐ and μή both primary. With a reinforcer (કદી, કદાપિ, જ): negator to οὐ, reinforcer to μή.
- οὐκέτι/μηκέτι: "હવે … નહિ", "ફરી … નહિ": one record, all primary.
- οὐδείς/μηδείς: કોઈ/કંઈ/"એક પણ" + negator: one record, all primary.
- οὔτε, οὐδέ, μηδέ: each Greek word to its own Gujarati word (a negator, or "nor" as અથવા/કે/તથા/વળી); a shared final negator goes with the first Greek negator.
- οὐ/μή are NEVER linked to a connector (અને, તથા, વળી) or an emphatic particle alone (જ, તો). Nothing renders it → NEQ source.
- Negation recast as positive ("cannot … unless" → "only if … can"): ἐὰν μή/εἰ μή → "તો જ": one record, both primary; the main clause's οὐ NEQ.
  οὐ δύναται … ἐὰν μὴ ᾖ δεδομένον → "આપવામાં આવ્યું હોય તો જ … પામી શકે છે": source=[ἐὰν, μὴ], target=["તો","જ"] — both primary; οὐ NEQ
- μὴ γένοιτο → "એવું ન થાઓ", "ના કદી નહિ": meta.is_idiom: true.\
"""

VERBAL_ASPECT_BLOCK = """\
## VERBAL ASPECT
Most verbs mark nothing extra. When Gujarati adds an aspect word — રહો/રાખો ("keep on"), -તો હતો ("was doing"), લાગ- ("began"), past + છે ("has done") — main verb primary; added word secondary to the same Greek verb, unless Greek has its own word (ἄρχομαι, μένω, ἔτι), which gets its own record.
Historical present rendered present or past: align the same way.
  ἐτήρει-type imperfect → "સાચવતો હતો": primary: "સાચવતો"; secondary: "હતો"\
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

GUJ_CONFIG = LanguagePromptConfig(
    language_code="guj",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=BLOCK_ORDER,
    forced_inclusions=FORCED_INCLUSIONS,
)

register_nt_language(GUJ_CONFIG)
