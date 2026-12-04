"""Gujarati target-language prompt config for OT (Hebrew/Aramaic) refine-alignment.

Distilled from the rules section of `docs/alignment-principles-ot.guj.md`. Built
from raw text plus reasoning (no alignment data): the Indian Revised Version
Gujarati (IRVGuj) joined by verse to WLCM. See that document's appendices for
counts and limits, and `docs/alignment-judgement-calls.guj.md` (rows O1-O24) for
the confidence behind each role decision. NT counterpart: nt/guj.py.

Only four conditional blocks exist for the OT (PRONOMINAL_SUFFIX, NEGATION,
PARTICIPLE, INFINITIVE), so everything else lives in the base block. That includes
לֵאמֹר, relative אֲשֶׁר, passives, oaths and Aramaic, which phenomenon detection
would not reliably trigger.

**Draft status:** one Gujarati OT only; not reviewed by a native Gujarati speaker,
and not yet tested on real alignment output. Check the rows rated low or
medium-low first (O16, O17, O21, O22, O23).
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_ot_language
from .eng import BLOCK_ORDER, FORCED_INCLUSIONS


# ---------------------------------------------------------------------------
# Prompt blocks
# ---------------------------------------------------------------------------

BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation (Gujarati, IRVGuj) and its Hebrew/Aramaic source
text (MACULA Hebrew / Westminster Leningrad Codex).

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Hebrew word(s) or word-part(s) are behind this translation word.
Alignments are generous: words Hebrew morphology or Gujarati grammar requires are secondary, not NEQ.

## HEBREW WORD-PART TOKENS
MACULA Hebrew splits prefixes and suffixes into separate word-part tokens, each with its own ID: prepositions (pos=preposition), article הַ and Aramaic emphatic ending א (pos=particle, "the"), waw (pos=conjunction), pronominal suffixes (pos=suffix). Directional ה (pos=suffix, "to/into/toward") and paragogic ה/ן (pos=suffix, no gloss) are NOT pronouns.

## TOKEN ROLES

primary — direct lexical or semantic connection to the Hebrew token
secondary — required by Hebrew morphology or Gujarati grammar, with no separate Hebrew token behind it
other Hebrew token → separate record

Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID in exactly one record per verse.

## FUSED WORDS — one target token, one record
Gujarati writes case endings on the word: -નો/-ની/-નું/-ના (genitive), -ને, -માં, -થી, -એ.
When one Gujarati word carries several Hebrew tokens: ONE N:1 record, every Hebrew token with its own morpheme or meaning primary; the article secondary. Otherwise prefer one record per Hebrew token.
  בְּ רֵאשִׁית → "પ્રારંભે": source=[בְּ, רֵאשִׁית], target=["પ્રારંભે"] — both primary
  בְּ הַ noun → noun-માં: preposition and noun primary; secondary.source: [הַ]

## DIRECTIONAL AND PARAGOGIC ENDINGS
- Directional ה: expressed by an ending → N:1 with its noun, both primary (મિસરમાં); separate postposition → primary to ה; covered by an adverb (ઉપર, ત્યાં) → N:1 with the host, both primary; nothing → ה secondary in the host's record.
- Paragogic ה/ן: no Gujarati element; secondary in the verb's record. If it really means direction ("to the ground"), treat as directional.

## VERB COMPLEXES
- Periphrastic verb (participle + copula: "કરે છે", "રહેતો હતો"): lexical word primary; copula secondary.
- Light verb (noun/adjective + કર-/થ-/આપ-/પામ-/રાખ-): both primary against the Hebrew verb. If Hebrew has its own noun for the noun half, two records.
- Vector verb (V-ઈ + જ-/નાખ-/દે-/લે-/પડ-): first verb primary; vector secondary.
- Second verb શક- (can), લાગ- (begin), ચૂક-, ચાહ- (want): primary to its own Hebrew word in a separate record; secondary when Hebrew has none.
- Subject pronoun: secondary to the verb when Hebrew marks person only in the verb; primary in its own record when Hebrew has the pronoun.
- Honorific plural (તમે, તેમણે for God; આપ to a king): align normally.
- Causative (hiphil/piel): light verb or two verbs ("ખબર પડવા દીધી") → all primary.
- Imperative, jussive, cohortative (-ઈએ, દે "let", -વી of obligation): primary to the verb.
- Stem, aspect and mood differences never block alignment.

## PASSIVE (niphal/pual/hophal) — many strategies, check the verse
- "-વામાં આવ-" ("દફનાવવામાં આવ્યો"), noun/adjective + થ- ("વેરવિખેર થઈ ગયાં"), પામ- ("નાશ પામ્યા"): all words primary
- -આ- derived stem (બંધાયું), adjective or noun (સ્તુતિપાત્ર): primary
- -એલું + copula: participle primary; copula secondary
- Active or restructured clause: verb words primary; supplied subject secondary to the verb
Many niphal forms are not passive in sense: align on meaning.

## ARTICLES AND DEMONSTRATIVES
Gujarati has no article. Hebrew article / Aramaic emphatic א: SECONDARY in its noun's record. Never NEQ.
- Article + Hebrew demonstrative (הַ יּוֹם הַ הוּא): એ/તે/આ primary to the DEMONSTRATIVE; both articles secondary in their words' records.
- A Gujarati demonstrative with NO Hebrew demonstrative renders the article: article primary.
- Vocative article with હે/ઓ: article primary to the particle.

## CONSTRUCT CHAINS
The genitive ending sits on the possessor (absolute noun) and is part of its token: no record of its own.
- Separately written relator (તરફથી, વિષે, સંબંધી): secondary to the possessor noun (not to the construct noun).
- Geographic apposition (મિસર દેશ, સિનાઈ પર્વત): align head and name separately.
- ઇઝરાયલી લોકો: בְּנֵי → લોકો, יִשְׂרָאֵל → ઇઝરાયલી. One word (ઇઝરાયલીઓ, ઇઝરાયલપુત્રો): N:1, both primary.
- Absolute noun rendered as adjective ("સાચો એફાહ"): noun → adjective. Compound (કરારકોશ): N:1, both primary.
- "X fathered Y" recast as "Xનો દીકરો Y": הוֹלִיד → દીકરો primary; אֵת NEQ.

## PREPOSITIONS
- Fused ending → N:1 with the noun, both primary. Separate postposition → own record, primary to the preposition. No Hebrew preposition → postposition secondary to the noun.
- Compound prepositions (לִפְנֵי, מִפְּנֵי, עַל פְּנֵי, מִתּוֹךְ): all Hebrew parts primary to the postposition(s) in one record (આગળ, સમક્ષ, લીધે, પર, મધ્યેથી). Ending only → all parts in the noun's record.
  מִ תּוֹךְ → "મધ્યેથી": source=[מִ, תּוֹךְ], target=["મધ્યેથી"] — both primary

## COPULA, EXISTENCE, POSSESSION
- הָיָה → છે/હતો/હશે/થયો/થાઓ: primary. יֵשׁ → છે: primary.
- Supplied copula in a verbless clause → NEQ target.
- Possession (לְ + noun/suffix): "-ને … છે" → לְ and possessor one record; "પાસે": પાસે primary to לְ.
  לְ וֹ → "તેની પાસે": source=[לְ, וֹ], target=["તેની","પાસે"] — all primary
- "Became X to Y": לְ + suffix → તેની, לְ + noun → પત્ની, all primary.

## WAW
- Rendered (અને, તથા, તો, ત્યારે, પછી, તેથી, વળી, જેથી, પણ, કે): primary to waw. A verse-initial narrative waw is often unrendered; inside a verse look for a word first.
- Sequence carried by -ઈને/-તાં: participle form primary to its verb; waw NEQ unless a word renders it.
- Unrendered → NEQ source. Compound noun (માતાપિતા): one record, nouns primary, waw secondary.
- Supplied words in "જયારે … ત્યારે": secondary to the verb (or primary to a Hebrew preposition if there is one).
- וַיְהִי: real verb → ordinary הָיָה. "એમ થયું કે": એમ થયું → יְהִי; કે secondary; waw primary only to its own word. Reduced to ત્યારે/પછી: waw + יְהִי one record, both primary. Dropped → NEQ.

## RELATIVE אֲשֶׁר
- જે-forms/જ્યાં: primary. Correlative તે: secondary in the same record.
- -એલું/-નાર instead: word to the verb; אֲשֶׁר secondary in that record. "-ના" on a postposition ("મારી સાથેના"): preposition primary; אֲשֶׁר secondary.
- Demonstrative તે picking up the relative: primary. Causal/content (કારણ કે, માટે, કે): primary. כַּ אֲשֶׁר → "તે પ્રમાણે"/જેમ: all primary.
- Clause made independent → אֲשֶׁר NEQ.

## לֵאמֹר
- કે, "આ પ્રમાણે … કે", "એમ કહીને", or a repeated speech verb: primary, one record with לֵ + אמֹר.
- Nothing (about half) → NEQ.
- Supplied કે after a speech verb with no כִּי or לֵאמֹר: secondary to the speech verb.

## PARTICLES
Clear correspondent → primary; none → NEQ. Multi-word equivalents: all primary, one record.
- כִּי → "કેમ કે"/"કારણ કે"/કે/જો/જ્યારે/એટલે; often NEQ.
- הִנֵּה → જુઓ/જો/"જોયું તો"; often NEQ. જો means "behold" here, not "if".
- אִם → જો (correlative તો secondary). נָא → "કૃપા કરીને"/હવે or NEQ. גַּם → પણ. עוֹד → હજી/ફરી/વળી. עַתָּה → હવે. פֶּן → રખેને/"એવું ન". לְמַעַן → માટે/સારુ/જેથી. סֶלָה → સેલાહ.
- כֹּל → સર્વ/બધા/દરેક/આખ-/કુલ/કોઈ: primary.
- જ (emphatic): primary to a Hebrew word it renders; fixed pair ("તે જ", "એ જ") → both words to that word; else secondary to the preceding word.
- તો with no Hebrew trigger: secondary to the preceding word or verb.

## OBJECT MARKER אֵת
No Gujarati equivalent: NEQ source, even when the object has -ને or a genitive (that ending is part of the noun token). אֵת + suffix → તેને/મને: both primary, one record. אֵת "with" is a preposition.

## QUESTIONS
- הֲ → શું (anywhere in the clause): primary. Negative question: negator → לֹא; શું primary to הֲ. "કે નહિ": કે primary to הֲ. Unrendered → NEQ.
  הֲ לֹא … כְּתוּבִים → "લખેલાં નથી શું": source=[הֲ], target=["શું"]; source=[לֹא], target=["નથી"] — primary
- શું with no הֲ or question word: secondary to the verb; with לֹא, secondary in the negator's record.
- מִי → કોણ-forms; מָה → શું/શો/કેવ-/કેમ/"શા માટે": primary.

## OATHS (needs an oath formula: חַי, שָׁבַע, נְאֻם)
- "જીવતા ઈશ્વરના સમ": જીવતા → חַי; સમ secondary to חַי. Without જીવતા: સોગન/સમ primary to חַי.
- Oath אִם meaning "will NOT" → Gujarati negator primary to אִם.
- Oath כִּי → કે: primary.
- אִם לֹא meaning "I surely WILL":
  adverb (નિશ્ચે, નક્કી, "ખાતરી પૂર્વક") or emphatic જ → אִם and לֹא both primary to it
  plain positive clause → אִם and לֹא NEQ (never borrow a negator from elsewhere)
  negative question ("શું … નહિ આપું") → negator → לֹא; શું → אִם
  אִם לֹא → "નિશ્ચે": source=[אִם, לֹא], target=["નિશ્ચે"] — both primary
- Conditional אִם לֹא "if not": ordinary — જો → אִם, negator → לֹא.

## NUMBERS AND MEASURES
- Compound number as one word (છસો, સત્તાવીસ): one N:1 record; numerals primary; waw inside secondary. Separate words: separate records.
- "two cubits and a half" → "અઢી હાથ": one record (cubits dual + waw + half); waw secondary.
- "a cubit and a half" → "દોઢ હાથ": દોઢ → half (primary) + waw (secondary); હાથ → cubit.
- Fractions (તૃતીયાંશ, ચતુર્થાંશ, પા, દશાંશ, "છઠ્ઠો ભાગ"): primary, ભાગ included. Supplied એક, or a unit Hebrew lacks ("બે દશાંશ એફાહ"): secondary.
- "બે વાર" (dual): both words primary. A unit Hebrew repeats but Gujarati states once: extra Hebrew units NEQ.

## COMPARISON
કરતાં/તુલનામાં → primary to מִן. Added વધારે/વધુ/અધિક/સૌથી: secondary to the adjective unless Hebrew has its own word for "more".

## DIVINE NAMES
יְהוָה → યહોવાહ (case fused). אֲדֹנָי יְהוִה → "પ્રભુ યહોવાહ", one word each. יְהוָה צְבָאוֹת → "સૈન્યોના યહોવાહ": સૈન્યોના → צְבָאוֹת. אֱלֹהִים → ઈશ્વર/દેવ. A supplied યહોવાહ/ઈશ્વર: primary to a pronoun or suffix; else secondary to the verb that implies it.

## ARAMAIC (Daniel, Ezra)
Same rules. Object-marking לְ shown by -ને: N:1 with the noun, both primary.
- דִּי: relative or relator word → primary. Only a genitive ending ("સિંહોના બિલ") → דִּי primary in the possessor's record. Unexpressed → NEQ.
- Participle + הֲוָה ("જોતો હતો"): participle → lexical verb; הֲוָה → હતો, both primary.
- "રાજાને જવાબ આપતાં કહ્યું": each speech verb to its own word; one Gujarati verb for both → one record.
- אִיתַי → છે/હોય; לָא אִיתַי → નથી, both primary. אֱדַיִן → ત્યારે/પછી/તેથી. כְּעַן → હવે.

## POETRY
Align each line on its own. A repeated or supplied verb or copula for a gapped Hebrew verb: secondary in the first verb's record.

## NEQ (NON-EQUIVALENT)
NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty.
Unrecorded = correspondence not determined (normal). NEQ records must not include meta.secondary.
- Typical: אֵת; supplied copula in a verbless clause; unrendered waw, הִנֵּה, נָא, לֵאמֹר.
- NEVER NEQ: Hebrew articles; Hebrew negators (except positive-oath אִם לֹא); pronominal suffixes.

## SURFACE FORM
Tense, voice, number, gender and stem differences do not prevent alignment. Gujarati is SOV; records may be discontiguous.

## CANDIDATES
Automated suggestions — no secondary classification, no idiom flags, some wrong. Restructure, split, merge, or discard freely.

## IDIOMS
meta.is_idiom: true only when no token-level correspondence exists. Prefer light-verb records ("lift the face of" → "પક્ષ લેવો"; a negator keeps its own record). Function-word-only source units are never idioms.\
"""

PRONOMINAL_SUFFIX_BLOCK = """\
## PRONOMINAL SUFFIXES
Suffixes are separate word-part tokens (pos=suffix) and PRIMARY to their Gujarati word. (Directional and paragogic ה/ן are not pronouns: see base rules.)
- On a noun: મારા/તારા/તેના/તેઓના or પોતાના (co-referent with the subject) → suffix primary; noun separate.
  אָבִי ךָ → "તારા પિતાને": source=[ךָ], target=["તારા"]; source=[אָבִי], target=["પિતાને"]
- On a preposition: one fused word (તને, તમને, તારામાં) → N:1, both primary; "તેઓની સાથે" → preposition → સાથે, suffix → તેઓની. Possessive or a name replacing the pair → preposition and suffix primary to it.
- On a verb (object): pronoun → suffix; verb separate. Object as possessive with noun + કરવું ("તમારો મહિમા ગાશે") → suffix primary to તમારો. Object turned subject ("હું ભયભીત થયો") → suffix primary to હું.
- Subject of an infinitive construct restructured as a finite clause ("જ્યારે હું … શીખીશ") → suffix primary to the pronoun.
- Not expressed → suffix SECONDARY in the host's record. Never NEQ.
- Resumptive suffix after אֲשֶׁר → secondary to אֲשֶׁר's record or the host.\
"""

NEGATION_BLOCK = """\
## NEGATION
A Hebrew negator is almost never NEQ (only exception: positive-oath אִם לֹא, see OATHS).
- לֹא/אַל → ન/નહિ/નથી/ના: primary, own record. મા is "mother", not a negator.
- אֵין → નથી/નહિ/નહોતું/વગર/વિના: primary. One word for "there is not" (નથી, નહોતો) → primary to אֵין; no separate copula record.
- Negator fused in a compound (અસંખ્ય, અગણિત, વસ્તીહીન): N:1, negator and word both primary.
- Negation absorbed in a verb or adjective ("રડવાની શક્તિ ખૂટી ગઈ"): negator primary in that record.
- Double negatives, בְּלִי/בִּלְתִּי combinations: all negating words to the Hebrew negators in one record.
- לֹא … עוֹד → "હવે/ફરી … નહિ": one record if inseparable.\
"""

PARTICIPLE_BLOCK = """\
## PARTICIPLES
- "જે/જેઓ + verb": article primary with જે; verb words primary; copula secondary.
  הַ מֹּצְאִים → "જેઓએ … જોયો": source=[הַ], target=["જેઓએ"] — primary; source=[מֹּצְאִים], target=["જોયો"] — primary
- Without an article, a supplied જે is secondary to the participle.
- -નાર, -એલું, noun or adjective (રસોઈયા, જાસૂસો): one word primary; article secondary in the same record.
- Finite verb ("ઘેટાં કાતરે છે"): verb word primary; copula secondary.
- Periphrastic predicate ("ભટકતો હતો"): lexical word primary; copula secondary (primary to הָיָה if Hebrew has it, in its own record).\
"""

INFINITIVE_BLOCK = """\
## INFINITIVES
- לְ + infinitive construct:
  -વા/-વાને/-વાનું/-વાની → N:1, לְ and infinitive both primary
  "-વા માટે"/"-વા સારુ" → માટે/સારુ primary to לְ; verb word → infinitive
  finite verb or -ઈને → לְ secondary in the verb's record
  complement of શક-/લાગ-/ચાહ- → לְ secondary in the infinitive's record
  obligation ("પાળવાનો છે"): copula secondary
- Temporal בְּ/כְּ + infinitive: જ્યારે/ત્યારે/સમયે/વખતે/પછી → primary to the preposition; verb → infinitive; subject suffix → pronoun. -તાં/-ઈને alone → N:1, preposition and infinitive primary.
- Infinitive absolute with cognate verb:
  adverb (નિશ્ચે, ચોક્કસ, ધ્યાનથી, ખુશીથી, તદ્દન, others) → adverb primary to the infinitive absolute; verb → finite verb
  no adverb → BOTH Hebrew verbs primary to the one Gujarati verb. Not NEQ.
  מוֹת יוּמָת → "નિશ્ચે માર્યો જશે": source=[מוֹת], target=["નિશ્ચે"]; source=[יוּמָת], target=["માર્યો","જશે"] — all primary\
"""


# ---------------------------------------------------------------------------
# Block registry and config
# ---------------------------------------------------------------------------

CONDITIONAL_BLOCKS: dict[str, str] = {
    "PRONOMINAL_SUFFIX": PRONOMINAL_SUFFIX_BLOCK,
    "NEGATION":          NEGATION_BLOCK,
    "PARTICIPLE":        PARTICIPLE_BLOCK,
    "INFINITIVE":        INFINITIVE_BLOCK,
}

GUJ_OT_CONFIG = LanguagePromptConfig(
    language_code="guj",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=BLOCK_ORDER,
    forced_inclusions=FORCED_INCLUSIONS,
)

register_ot_language(GUJ_OT_CONFIG)
