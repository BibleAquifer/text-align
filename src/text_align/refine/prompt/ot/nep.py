"""Nepali target-language prompt config for OT (Hebrew/Aramaic) refine-alignment.

Distilled from `docs/alignment-principles-ot.nep.md`, which holds the evidence and
the alternatives. Built from raw text plus reasoning (no alignment data), using
NEPULB and ONCV. NT counterpart: nt/nep.py.

Only PRONOMINAL_SUFFIX and NEGATION are conditional blocks; everything else lives in
the base block. That includes participles and infinitives, because the gloss-based
OT detection fires for only about 24% of verses with a participle and 3% of those
with an infinitive construct. The idiom text is shared with `eng.py`.

**Draft status:** not reviewed by a native Nepali speaker, and not yet tested on
real alignment output.
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_ot_language
from .eng import BASE_BLOCK as ENG_BASE_BLOCK, FORCED_INCLUSIONS


_IDIOMS = ENG_BASE_BLOCK[ENG_BASE_BLOCK.index("## IDIOMS"):]


# ---------------------------------------------------------------------------
# Prompt blocks
# ---------------------------------------------------------------------------

BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation and its Hebrew/Aramaic
source text (MACULA Hebrew / Westminster Leningrad Codex). The target language is Nepali.

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Hebrew word(s) or word-part(s) are behind this translation word.

## ALIGNMENT PHILOSOPHY
Alignments are generous, in both directions:
- Nepali words that Hebrew morphology or Nepali grammar requires are secondary, not NEQ.
- A Hebrew token whose meaning is carried by a rewording belongs in that group record, not NEQ, even if no Nepali word matches it literally.
Where more than one choice is sound, use the one given here, for consistency.

## TOKEN ROLES
primary — direct lexical or semantic connection to the Hebrew token
secondary — required by Hebrew morphology or Nepali grammar, with no separate Hebrew token behind it
Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID and each source token ID in only one record per verse.
When Nepali repeats a word that Hebrew says once and both are valid renderings: ONE record with that source token and both occurrences primary (they need not be adjacent). Never a second record for the same source token.

## WORD-PARTS AND FUSED WORDS
Hebrew splits waw, prefixed prepositions, article and pronominal suffixes into separate tokens. Nepali fuses onto the word: -ले, -लाई, -को/-का/-की, -मा, -बाट/-देखि, -सँग/-सित, -द्वारा, -तिर, -भन्दा, -हरू; negation and "must" are often inside the verb.
One Nepali word carrying several Hebrew tokens → ONE N:1 record: tokens with their own morpheme or meaning primary; the article secondary. Separate Nepali words → separate records.
  בְּ רֵאשִׁית → "आदिमा": both primary
  אֶל אֶרֶץ → "देशमा": both primary

## ARTICLES
No article in Nepali. Hebrew article / Aramaic ending א: NEVER NEQ; default secondary in its noun's record.
- यो/त्यो/ती with NO Hebrew demonstrative: article primary. With one (הַ יּוֹם הַ הוּא → "त्यही दिन"): demonstrative word → הוּא; both articles secondary.
- הַ יּוֹם "today" → "आज": both primary.
- एक/एउटा meaning "a": secondary to the noun; primary to אֶחָד. Classifiers जना/वटा: secondary.

## OBJECT MARKER אֵת
NEQ source, even when the object has -लाई. אֵת "with" (pos=preposition) is a different word: align it (-सँग, विरुद्ध).

## PREPOSITIONS
- Fused ending → N:1 with the noun, both primary. Separate postposition (निम्ति, लागि, अगि, पछि, माथि, मुनि, सामु, बीचमा, कारण, खातिर, सम्म, कहाँ, जस्तै) → primary to the preposition. No Hebrew preposition → secondary to the noun.
- Compound preposition as one word (לִ פְנֵי → "सामु"; בְּ יַד → -द्वारा): all parts primary in one record.
- Body part kept ("-को दृष्‍टिमा", "हातमा"): split as usual.
- Comparison מִן → -भन्दा, fused on the standard. Added ज्यादै/बढी: secondary to the adjective.

## CONSTRUCT CHAINS
-को sits on the second (dependent) noun and is part of its token: no extra record or secondary word.
- Chain as adjective + noun ("चाप्लुसी ओठ"): adjective → second noun. Chain as one word (होमबलि): one record.
- Age (בֶּן + number + שָׁנָה → "सय वर्षका"): number → सय; בֶּן and שָׁנָה → वर्षका.

## WAW
- र, अनि, तर, तब, त्यसपछि, त्यसैले: primary to waw.
- Carried by -एर/-ई joining two verbs: waw secondary in the -एर verb's record. Turned into जब/पछि: secondary with that clause's verb.
- No word and no such form: NEQ (usual at the start of a narrative verse).

## VERBS
- Verb + copula: lexical word primary, copula secondary. Light verb (विश्वास गर्-): both primary.
- Causative or two-word verb ("हँसिलो बनाउँछ", "पिता बने"): all words to the one Hebrew verb. आफूलाई expressing a reflexive stem: secondary.
- Subject pronoun: secondary to the verb when Hebrew marks person only in the verb; primary when Hebrew has the pronoun. A supplied name as subject: secondary to the verb.
- Commands, "let me / may he" (-औँ, -ऊन्, -ओस्): mood is in the ending. Supplied "-न दिनुहोस्": secondary.
- Helper verb as adverb (יָסַף/שׁוּב → फेरि; מִהֵר → तुरुन्तै): adverb primary to that verb.
- Honorifics (उहाँ, -नुभयो): align normally. Tense and stem differences never block alignment.

## PASSIVE (niphal/pual/hophal, passive participle) — no single default
- -इ- verb or -इएको + copula: verb primary; auxiliary secondary.
- noun + हु-/गरि-/पर्-/पा- ("खतना भयो"): both primary.
- adjective or noun + copula: content word primary; copula secondary.
- Intransitive or active clause: verb primary; supplied subject secondary. The Hebrew subject goes to its own noun even if Nepali makes it the object.

## PARTICIPLES
- जो/जसले clause: article primary to जो; no article → जो secondary to the participle.
- -ने/-एको form: verb primary, article secondary.
- "who sends" as "उहाँले … पठाउनुहुन्छ": article and उहाँले secondary with the verb.
- Construct "doers of" (असल गर्ने): all words of the verb form primary; its object keeps its own record.
- Noun (शत्रु): primary. "whoever does" ("यदि कसैले … भने"): यदि, कसैले, भने secondary.
- Predicate: verb primary, छ secondary. With הָיָה: separate थियो → its own record; one verb → both in one record.

## INFINITIVE CONSTRUCT
- לְ + infinitive → -न/-नलाई/-नको निम्ति/-न भनी: one record, both primary; निम्ति/लागि/भनी goes to לְ.
- בְּ/כְּ + infinitive → "जब …", -दा, -एपछि: marker primary to the preposition; one word → one record.

## INFINITIVE ABSOLUTE (with a cognate verb)
- Added word (निश्‍चय नै, अवश्य, कदापि, लगातार): primary to the infinitive absolute.
- Emphasis fused in the verb ("मारिनैपर्छ") or not shown: both Hebrew verbs in one record; shown → both primary, not shown → infinitive absolute secondary.

## "BE", "THERE IS", "HAVE"
- Supplied हो/छ in a verbless clause → NEQ target. Supplied full verb ("बाट आउँछ"): secondary to the predicate.
- הָיָה with a Nepali verb: primary. "Become" (הָיָה + לְ + noun): verb → הָיָה; לְ secondary with the noun.
- וַיְהִי only opening a time clause: NEQ.
- יֵשׁ → छ/हुन्छ/कुनै: primary.
- Possession with לְ: לְ joins the possessor word (-को, -लाई, -को निम्ति); छ → הָיָה/יֵשׁ, else NEQ.

## RELATIVE אֲשֶׁר
- जो/जुन/जहाँ/जे/जस-: primary.
- Absorbed into -ने/-एको phrase (the usual case): secondary with that verb.
- כַּ אֲשֶׁר → -जस्तै/झैँ/बमोजिम: both parts one record.

## לֵאמֹר AND SPEECH FORMULAS
- भनी/भनेर/भन्दै/यसो: לֵ and אמֹר primary to it. Nothing: both join the speech verb as secondary.
- כֹּה אָמַר → "यसो भन्‍नुहुन्छ": यसो → כֹּה.
- "Answered and said": both rendered → one record per verb; one rendered → the other secondary in it.
- נְאֻם → "घोषणा हो" / "घोषणा गर्नुहुन्छ": primary; यो secondary.

## PARTICLES
Clear correspondent → primary; none → NEQ source.
- כִּי → किनभने/किनकि/-हुनाले, भनी/भन्‍ने/कि ("that", often after the clause), जब, भने, तर, निश्‍चय नै. כִּי אִם → बरु/तर/मात्र: one record.
- אִם → "यदि … भने" (भने secondary), भने alone, or वा/कि in a double question.
- פֶּן → नत्र; recast as a negative verb → join that verb's record.
- לָכֵן, אַךְ, רַק, גַּם, עוֹד, עַתָּה, מְאֹד: primary to their word.
- הִנֵּה → हेर, or NEQ. With suffix: "म यहाँ छु" (यहाँ → הִנֵּה, म → suffix). נָא → कृपया, else secondary with the verb. סֶלָה → सेला.
- भने is "if" and also "said". हो after a plural address ("भाइहरू हो") and vocative हे/ए: secondary to the noun.
- नै/त/चाहिँ: secondary to the preceding word unless a Hebrew word is plainly behind it.

## QUANTIFIERS, PRONOUNS, QUESTIONS
- כֹּל → सबै/सारा/हरेक/कुनै: primary (पनि secondary). כָּל הַ יּוֹם → "दिनभरि": one record.
- אִישׁ "each" → हरेक. אִישׁ אֶל אָחִיו → "एक-अर्का"/आपसमा: one idiom record.
- Independent pronouns and demonstratives: primary. A pronoun serving only as the link word: primary to हो/छ. Supplied कुरा: secondary.
- הֲ → के: primary. Only a closing र/त: it and הֲ join the verb. Closing र after के: secondary to the verb.
- מַה/מִי/לָמָּה → के/कति, को/कसले, किन: primary. הוֹי/אוֹי → धिक्‍कार/हाय: primary.

## OATHS
- "साक्षी राखेर … भन्दछु" and the like: secondary to חַי.
- אִם meaning "will not": the negated verb takes אִם.
- אִם לֹא meaning "surely will": both secondary in the affirmative verb's record, or primary to निश्‍चय नै if present.

## NAMES AND NUMBERS
- אֲדֹנָי יְהוִה, יְהוָה צְבָאוֹת: one record per Hebrew word, in either order (सेनाहरूका or सर्वशक्तिमान् → צְבָאוֹת); suffix of אֲדֹנָי secondary. One Nepali name for both → one record.
- Compound number as one word: one record.

## ARAMAIC (Daniel, Ezra)
Same rules. דִּי as genitive (דִּי פַרְזֶל → "फलामका"): both primary, one record. Relative: as אֲשֶׁר. ताकि/कि: primary.

## POETRY
Align each line on its own. A gapped word repeated by Nepali: one record, all occurrences primary. Hebrew pair covered by one word: one record.

## NEQ (NON-EQUIVALENT)
NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty. Uncertain → leave unrecorded. NEQ records must not include meta.secondary.

## SURFACE FORM
Nepali is SOV; word order does not constrain alignment and records may be discontiguous.

## CANDIDATES
Automated suggestions — no secondary classification, no idiom flags, some wrong. Restructure, split, merge, or discard freely.

""" + _IDIOMS

PRONOMINAL_SUFFIX_BLOCK = """\
## PRONOMINAL SUFFIXES
- Pronoun in Nepali (तेरो, उसको, आफ्नो, मलाई): primary. A name in its place: primary.
- Fused with a preposition (मसँग, तिनमा): both primary, one record.
- Not expressed: SECONDARY in the host's record. Never NEQ.
- Not pronouns: directional ה (-तिर/-मा → both primary with the noun; else secondary); added ן/ה with no meaning: secondary with the verb.\
"""

NEGATION_BLOCK = """\
## NEGATION
Look inside the verb (नमान्‍नू, गर्दैन) and for a separate word (होइन, छैन, न). A negator is rarely NEQ; when Nepali says it positively, the negator joins the record that carries the meaning.
- Fused: one record, negator and verb both primary.
- אֵין → छैन/हुँदैन: primary; कोही/कुनै … पनि secondary. Fused adjective (विवेकहीन): one record.
- בְּלִי → बिना/-रहित/नभएको: primary. טֶרֶם → "-नुअगि": one record with the verb.\
"""


# ---------------------------------------------------------------------------
# Block registry and config
# ---------------------------------------------------------------------------

CONDITIONAL_BLOCKS: dict[str, str] = {
    "PRONOMINAL_SUFFIX": PRONOMINAL_SUFFIX_BLOCK,
    "NEGATION":          NEGATION_BLOCK,
}

NEP_OT_CONFIG = LanguagePromptConfig(
    language_code="nep",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=list(CONDITIONAL_BLOCKS),
    forced_inclusions=FORCED_INCLUSIONS,
)

register_ot_language(NEP_OT_CONFIG)
