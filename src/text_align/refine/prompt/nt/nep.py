"""Nepali target-language prompt config for refine-alignment.

Distilled from `docs/alignment-principles-nt.nep.md`, which holds the evidence and
the alternatives. Built from raw text plus reasoning (no alignment data), using
NEPULB and ONCV.

**Draft status:** not reviewed by a native Nepali speaker, and not yet tested on
real alignment output.

Nepali fuses case markers to the word and often fuses negation and obligation into
the verb, so N:1 records are common. The idiom text is shared with `eng.py`.
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_nt_language
from .eng import BASE_BLOCK as ENG_BASE_BLOCK, BLOCK_ORDER, FORCED_INCLUSIONS


_IDIOMS = ENG_BASE_BLOCK[ENG_BASE_BLOCK.index("## IDIOMS"):]


BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation and its Greek source
text (SBLGNT). The target language is Nepali.

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Greek word(s) are behind this translation word.

## ALIGNMENT PHILOSOPHY
Alignments are generous, in both directions:
- Nepali words that Greek morphology or Nepali grammar requires are secondary, not NEQ.
- A Greek word whose meaning is carried by a rewording belongs in that group record, not NEQ, even if no Nepali word matches it literally (a negator inside a phrase that reads positively).
Prefer one record per source token where the target words can be split.
Where more than one choice is sound, use the one given here, for consistency.

## TOKEN ROLES
primary — direct lexical or semantic connection to the Greek token
secondary — required by the Greek token's morphology or by Nepali grammar, with no separate Greek word behind it
Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID and each source token ID in only one record per verse.
Nepali often says a word twice where Greek says it once ("साधनको … देओ … देओ", "… नोकरहरू हौ या … सेवकहरू हौ"). When both are valid renderings: ONE record with that source token and both occurrences primary (they need not be adjacent). Never a second record for the same source token.

## FUSED WORDS — one target token, one record
Nepali fuses onto the word: -ले, -लाई, -को/-का/-की, -मा, -बाट/-देखि, -सँग/-सित, -द्वारा, -तिर, -कहाँ, usually -भन्दा and -माथि, plural -हरू. Negation and "must" are often inside the verb.
One Nepali word carrying several Greek words → ONE N:1 record. Greek words with their own morpheme or meaning in it are primary; the article is secondary.
  πρὸς τὸν Ἰησοῦν → "येशूकहाँ": primary: πρός, Ἰησοῦν; secondary.source: [τόν]
  μὴ φοβεῖσθε → "नडराओ": both primary

## VERBS
- Verb + copula ("गरेका छन्", "भएको थियो", "गइरहेका थिए"): lexical word primary, copula secondary. Greek εἰμί + participle: each word to its own Greek word.
- Compound endings inside one word (-इदि-, -इहाल्-, -इसक-, -इराख-, -इरह-): align the word to the Greek verb.
- Emphatic "-एको हो/हुन्": हो secondary to the verb, not εἰμί.
- Light verb ("विश्वास गर्छन्", "निको पार्नुभयो"): both primary against the Greek verb; split if Greek has its own noun.
- सक्-, चाह-, थाल्-/लाग्- → primary to δύναμαι, θέλω, ἄρχομαι/μέλλω; secondary to the main verb if Greek has none.
- Subject pronoun: secondary to the verb when Greek marks person only in the verb; primary when Greek has the pronoun.
- Honorifics (उहाँ, तपाईं, -नुहुन्छ, -नुभयो): align normally. Tense differences do not block alignment.

## COMMANDS AND "LET US"
- Usually inside the verb ending (सुन, गर्नुहोस्, गर्नू, सुनोस्, जाऔँ): ordinary verb record.
- Command as -नुपर्छ: whole word primary to the imperative; split हुनुपर्छ → secondary.
- "Let him" turned to "you" (λογιζέσθω ἄνθρωπος → "तिमीहरूले … ठान्नुपर्छ"): the pronoun is primary to ἄνθρωπος.
- "-एर + command" for two Greek imperatives (Ἆρον καὶ περιπάτει → "उठाएर हिँड"): each verb to its own word; καί secondary with the first verb.
- One imperative as two verbs ("जाओ गएर"): one record; a verb that only fills out the sense is secondary.
- ἄφες: primary where a word shows it ("गर्न देऊ"); if it is only the next verb's ending, put it in that record.

## ARTICLES
No article in Nepali. A Greek article is NEVER NEQ.
- Default: secondary in its noun's record (proper names too).
- A demonstrative or possessive standing for it ("त्यस बालकको"): article primary.
- एक/एउटा/"एक जना" meaning "a": secondary to the noun; primary to εἷς or τις.
- Classifiers जना/वटा: secondary to the number or noun.
- Genealogy "पेलेगका छोरा" ← τοῦ Φάλεκ: छोरा secondary to the name.

## PREPOSITIONS AND GENITIVES
- Fused ending: part of the noun's record.
- Separate postposition (निम्ति, लागि, बारेमा, कारणले, पछि, सामु, मध्ये, भित्र, मुनि, सम्म, विरुद्ध, अनुसार …): primary to the Greek preposition; with only a Greek case behind it, secondary to the noun.
- Name chain marked once ("प्रभु येशू ख्रीष्टको"): each name to its own word.
- Genitive recast as a clause ("ख्रीष्टले गर्नुभएको काम"): supplied verb secondary to the head noun.

## PRONOUNS AND SUPPLIED WORDS
- Possessives and आफ्नो (← αὐτοῦ, σου, ἑαυτοῦ, ἴδιος): primary.
- Supplied कुरा, थोक, जन, मानिस completing a pronoun, adjective or participle: secondary ("यी कुराहरू" ← ταῦτα).
- Relative ὅς → जो/जसले/जुन; ὅσοι → जति. A resuming त्यो/त्यसले: secondary in the same record, unless it renders its own Greek word.
- οὗτος/ἐκεῖνος/τοιοῦτος → यो, त्यो, उनी, उहाँ, यस्तो: primary.
- ἑαυτοῦ → आफू/आफैँ; unrendered → secondary to the noun or verb. ἀλλήλων → "एक-अर्का", आपस: all words primary.
- τίς → को/के/कसले; πῶς → कसरी; ποῦ → कहाँ: primary. διὰ τί → किन: both primary. Added भनी/भन्ने in an indirect question: secondary to the verb.
- τις → कोही/केही/"एक जना"; πᾶς → सबै/हरेक/जति: primary.
- οὐδείς/μηδείς → "कोही पनि", कसैले, कुनै: primary; the negative verb belongs to the Greek verb. No Greek verb → छैन joins οὐδείς.

## COPULA AND POSSESSION
- εἰμί → हो, छ, थियो, हुन्छ, बन्-, रह-, छैन, होइन: primary.
- Copula with no Greek εἰμί → NEQ target.
- ἔχω → "X-सँग / X-को / X-लाई … छ": छ primary to ἔχω. Possessor word: primary to a Greek pronoun or participle; if Greek has neither, secondary to ἔχω.
- ἔχω as भएको/भएर or another verb ("आदर गर"): primary to ἔχω.

## CONJUNCTIONS AND PARTICLES
Clear correspondent → primary; none → NEQ source.
- καί → र/अनि, "also" पनि; δέ → तर/र; γάρ → किनकि/किनभने; ἀλλά → तर/बरु; οὖν → त्यसैले/तब; τότε → त्यसपछि/तब; ὥστε → त्यसैले/ताकि; ὡς/καθώς → जसरी/-जस्तै/झैँ/अनुसार; ἰδού → हेर/लौ; ἀμήν → साँच्चै/आमेन.
- καί/δέ very often have no word.
- नै/त/चाहिँ: secondary to the preceding word unless one Greek word is plainly behind it (μόνος → मात्र).
- Question के: primary to μή/μήτι; otherwise secondary to the verb. Closing र/त in a question is not καί: secondary to the verb.
- भने is "if / as for" and also "said".
- Vocative हे/ए, and हो after a plural ("भाइहरू हो"): secondary to the noun, not the copula.

## SPEECH AND NARRATIVE FORMULAS
- ἀποκριθεὶς εἶπεν: both rendered → two records; one Nepali expression → one record, both primary.
- καὶ ἐγένετο introducing an event, unrendered: ἐγένετο NEQ. Real "happen" or a real subject: align it.

## NEQ (NON-EQUIVALENT)
NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty. Uncertain → leave unrecorded. NEQ records must not include meta.secondary.

## SURFACE FORM
Nepali is SOV; word order does not constrain alignment and records may be discontiguous.

## CANDIDATES
Automated suggestions — no secondary classification, no idiom flags, some wrong. Restructure, split, merge, or discard freely.

""" + _IDIOMS

PASSIVE_BLOCK = """\
## PASSIVE VOICE
Nepali varies: -इ- verb ("लगिनेछ"), noun/adjective + गरि-/हु-/बन्- ("भेला भए"), active recasting, intransitive verb, पा-/पर्-.
Content words primary; copula or auxiliary secondary; agent ending is part of the noun; a supplied subject (परमेश्‍वरले) is secondary to the verb.\
"""

IMPERSONAL_BLOCK = """\
## IMPERSONAL VERBS
- δεῖ is usually fused with the infinitive ("गर्नुपर्छ"): one record, both primary. Split: पर्- to δεῖ.
- "आवश्यक छ" ← δεῖ, "उचित छ"/"अनुमति छ" ← ἔξεστι: all primary.\
"""

PARTICIPLE_BLOCK = """\
## PARTICIPLES
- -ने/-एको form ("प्रेम गर्नेहरू"): verb primary, article secondary.
- जो/जसले clause: article primary to जो; no article → जो secondary to the participle.
- -एर/-ई/-दै: primary to the participle. Supplied जब, पछि, हुनाले, तापनि: secondary to it.
- Finite verb + र/अनि: र secondary to the participle, or primary to a Greek καί that is there.
- Genitive absolute: subject to the Greek genitive.\
"""

INFINITIVE_BLOCK = """\
## INFINITIVES
- -न/-नु/-ने: primary to the infinitive.
- Purpose "-नको निम्ति/लागि": postposition secondary, unless it renders a preposition or ἵνα.
- Preposition + article + infinitive (पछि, अगि, कारणले, -दा): marker primary to the preposition, article secondary; one word → one record.
- Recast as a finite clause: supplied भनी/कि and subject secondary.\
"""

HINA_BLOCK = """\
## ἵνα
- ताकि/कि before, भनी/भनेर after: primary to ἵνα (both present → one record).
- "-नको निम्ति/लागि": निम्ति/लागि primary to ἵνα, verb form to the verb.
- No marker ("होस्", "सकून्", bare infinitive): ἵνα secondary in the verb's record.\
"""

COMPARATIVE_BLOCK = """\
## COMPARISON
- Fused -भन्दा: one record with the standard; ἤ also primary if present.
- बढी/अझ/झन्/धेरै: primary to μᾶλλον or a comparative form; secondary if the adjective already carries it.
- सबैभन्दा: same, for superlatives. Titles (एल्डर, जवान): ordinary words.\
"""

AUTOS_BLOCK = """\
## αὐτός
- Third person (ऊ, उहाँ, तिनी, त्यो), possessive (उहाँको, आफ्नो), intensive (आफैँ, स्वयम्), "same" (एउटै, उही): primary.
- Unrendered: secondary to the verb, or unrecorded.\
"""

HOTI_BLOCK = """\
## ὅτι
- Causal किनकि/किनभने/हुनाले: primary. Fused -एकोले: one record with the verb.
- Content: कि before, or भन्ने/भनी/भनेर after the clause: primary.
- No marker (direct speech, "खाएको देखे"): ὅτι NEQ.
- भनी/भनेर with no ὅτι: primary to λέγων if present, else secondary to the speech or thought verb.\
"""

CONDITIONAL_BLOCK = """\
## CONDITIONS AND EXCEPTIONS
- "यदि … भने": यदि primary, भने secondary in the same record. भने alone: primary.
- Counterfactual भए, -एमा inside the verb: one record with the verb.
- εἰ in a question → के: primary.
- εἰ μή → -बाहेक (often fused, "परमेश्‍वरबाहेक"): εἰ and μή primary.
- ἐὰν μή → "नभएसम्म", "…एन भने", बिना: μή goes with the negative verb or word.
- Recast as "only" (οὐ … εἰ μή X → "X मात्र"): one record with मात्र for εἰ, μή and the main-clause negator.
- εἰ δὲ μή "otherwise" → नत्रता, नत्र, "यदि … यसो गर्‍यो भने": one record with εἰ, δέ and μή all primary.\
"""

NEGATION_BLOCK = """\
## NEGATION
Look inside the verb (नडराओ, गर्दैन, सकेनन्) and for a separate word (होइन, छैन, न). A negator is rarely NEQ. When Nepali says the thing positively, the negator joins the group record that carries the meaning.
- Fused: one record, negator and verb both primary, also with a light verb ("विश्वास गर्दैनौ").
- "Stop …ing" has no negative word (μὴ γογγύζετε → "गनगन गर्न छोड", "बन्द गर"): one record with both Greek words.
- μή τις κρινέτω → "कसैले … दोष लगाउन नदेओ": कसैले to τις; the rest one record with μή and the verb, देओ secondary.
- μή in a question → के: primary to μή.
- οὐκέτι/οὔπω → अब, फेरि, अझै: primary to it; no adverb → one record with the verb.
- οὐ μή: usually one negative verb holding both; a reinforcer (कहिल्यै, पटक्कै) goes to μή.
- οὔτε/οὐδέ → न, "न त", or absorbed into the verb.
- Litotes turned positive (οὐκ ὀλίγος → धेरै): one record for both.\
"""

VERBAL_ASPECT_BLOCK = """\
## VERBAL ASPECT
Added aspect words (-दै थियो, -इरह-, थाल्-) are secondary to the verb, unless Greek has its own word (ἄρχομαι, μένω, ἔτι).\
"""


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

NEP_CONFIG = LanguagePromptConfig(
    language_code="nep",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=BLOCK_ORDER,
    forced_inclusions=FORCED_INCLUSIONS,
)

register_nt_language(NEP_CONFIG)
