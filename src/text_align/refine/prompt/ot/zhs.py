"""Simplified Chinese (zhs) OT target-language prompt config for refine-alignment.

Distilled from `docs/alignment-principles-ot.zhs.md`, which adapted the zht OT document to
the Simplified texts: CUVS (the 神 edition, primary) and BOCCB2023S (uses 上帝). No
alignment data is used. Every example below was converted from `ot/zht.py` and checked as
a string against CUVS/BOCCB2023S text; the Hebrew examples were checked in WLCM.

Same structure as `ot/zht.py` (the OT prompt framework has only four conditional blocks —
PRONOMINAL_SUFFIX / NEGATION / PARTICIPLE / INFINITIVE — so everything else lives in the
always-on BASE_BLOCK). Differences from zht, all from re-measuring on the Simplified text:
  - God word is edition-dependent (神 CUVS / 上帝 BOCCB2023S).
  - Passive voice: receive-construction ~5-6%, unmarked ~80-82% (the same figures that
    corrected `ot/zht.py`); `为...所` is rare (13 CUVS verses, 1 BOCCB2023S) and most hits
    are benefactive 为 "for X"; the bare 为+agent variant does not exist.
  - Article: demonstrative rendering is a small minority outside the הַהוּא idiom.
  - Infinitive absolute: an intensifying adverb is enriched, not categorical;
    לֵאמֹר → 说 in 96% (CUVS) / 76% (BOCCB2023S) of verses.
  - Pronominal-suffix dropped-suffix example is Num 1:2 (the zht Josh 22:14 citation was wrong).
Construct chains, copula, participles, pronominal suffixes and negation are inherited
from zht's 14-20-verse spot-checks (examples re-verified, findings not re-sampled).

**Draft — not yet run, not reviewed by a native Mandarin speaker** (none available); all
hand-classified counts are one reader's judgment.
"""

from text_align.refine.prompt.common import LanguagePromptConfig
from .core import register_ot_language


# ---------------------------------------------------------------------------
# Simplified Chinese-specific prompt blocks
# ---------------------------------------------------------------------------

BASE_BLOCK = """\
You are refining word-level alignments between a Bible translation and its Hebrew source
text (MACULA Hebrew / Westminster Leningrad Codex).

## ALIGNMENT DIRECTION
Alignments map translation → source: each record asks what Hebrew word(s) or word-part(s) are behind this translation word.

## HEBREW WORD-PART TOKENS
MACULA Hebrew splits prefixed morphemes into separate word-part tokens, each with its own BCVWP ID. Common word-parts:
- Inseparable prepositions (בְּ/לְ/כְּ/מִ) — pos=preposition
- Definite article (הַ/הָ/הֶ) — pos=particle
- Conjunction waw (וְ/וַ/וּ) — pos=conjunction
- Pronominal suffixes (וֹ, הוּ, ם, etc.) — pos=suffix

Word-part present → align Chinese correspondent primary to that token.
No word-part (morpheme merged into main token) → align correspondent primary to the main token.

## ALIGNMENT PHILOSOPHY
Alignments are generous: include construction-implied particles (的, aspect particles, 将/把) even where Hebrew has no separate word for them, so long as the target word exists because of a grammatical feature carried by a specific Hebrew token or word-part. Prefer one record per source token/word-part — split rather than group. Grammar-required translation words are secondary to the source token whose grammar/discourse context requires them — not NEQ. NEQ is for words with no source-language anchor at all.

## TOKEN ROLES

primary — direct lexical or semantic connection to the Hebrew token/word-part
secondary — exists only because of a grammatical or syntactic feature of the Hebrew token (case, aspect, construct state, coreference); no independent Hebrew word backs it
other Hebrew token → separate record

Structural constraints: every record ≥1 primary per populated side; a lone token on a side cannot be secondary; each target token ID in exactly one record per verse.

Common secondary cases:
- Supplied subject pronoun — no Hebrew pronoun token; person/gender/number encoded in verb ending. Supplied on a new/switched subject → secondary. Dropped for topic continuity → none expected, leave unrecorded.
- 的 as construct-chain marker — see CONSTRUCT CHAINS below; expect it for a pronominal-suffix possessor, expect bare juxtaposition (no 的) for a full-noun possessor especially names/geography. When present, secondary to the construct (bound-form) noun or to the pronominal suffix.
- Merged article — no separate article word-part; correspondent secondary to the noun token.
- Preposition+article merged (בַּ/לַ/כַּ) — Chinese preposition primary; any demonstrative/article correspondent secondary, both to that merged token.
- Auxiliary verbs for participles — main verb primary; auxiliary secondary.
- Classifier (个/位/只/座/etc.) — secondary to the counted noun, sharing its record; required by Mandarin's obligatory numeral+classifier+noun grammar, no independent Hebrew word.

- Periphrastic rendering — when a single Hebrew token is rendered by multiple Chinese words, all words carrying lexical content are primary; purely grammatical connectors are secondary to the same token. Never NEQ a target word that expresses a component of the source word's meaning.
  הוֹדוּ → "感谢": both primary

## NEQ (NON-EQUIVALENT)

NEQ = positive claim that no correspondence exists. Never use as fallback for uncertainty.
Unrecorded = correspondence not determined (normal). NEQ records must not include meta.secondary.

- Certain no correspondent → NEQ (source or target empty, meta.rel: "NEQ")
- Uncertain → leave unrecorded

Hebrew direct object marker (אֶת/אֵת, pos=particle) → NEQ source in virtually all cases (marks definite direct objects; no Chinese equivalent).
Supplied copula (是/有/在) with no Hebrew verb token → NEQ target (verbless clause) — see COPULA / VERBLESS CLAUSES.
的, 所, aspect particles (了/着/过), and 将/把 are never NEQ even when they have no Hebrew trigger of their own — secondary to the source token whose grammar/discourse context requires them.

## SURFACE FORM DIFFERENCES
Tense, voice, number, aspect, and verbal stem (binyan) differences do not prevent alignment. Align on lexical/semantic correspondence.

## GRANULARITY
Prefer one record per source token — split rather than group. Combine into N:M records only when tokens form an inseparable semantic unit (idiom) or target words cannot be individually assigned to separate source tokens. When in doubt, split.
Leaving tokens unrecorded when no genuine correspondence exists is deliberate — not a failure.

## ARTICLE
Chinese has no article system, matching NT Chinese. Hebrew's definite article (הַ/הָ/הֶ, a separate word-part) has no target correspondent by default — the large majority (corpus check: at most ~7.5% of articles in CUVS, ~6% in BOCCB2023S render as 这/那 outside the idiom below). Never NEQ — secondary to the noun, no target word required.
  אֱלֹהִים / הָאֱלֹהִים → "神" (CUVS) / "上帝" (BOCCB2023S) alone: the God word is edition-dependent; align whichever the target uses, no secondary needed beyond the article
The demonstrative branch (这/那) has a precise, recurring trigger: the fixed idiom "NOUN (typically יוֹם/עֵת) + הַהוּא" ("that day/time"), where 那 appears in roughly two thirds of the verses. It is not general anaphoric reference, though a smaller scattering of 这/那 does occur elsewhere.
  הַ יּוֹם הַ הוּא ("that day") → "那日"/"那时": 那 primary 1:1
Outside this idiom, expect no correspondent at all.

## CONSTRUCT CHAINS
A construct chain expresses genitive by word order and construct form (bound/absolute noun pair) — no preposition token. Whether 的 is supplied correlates with the possessor type:
- Pronominal-suffix possessor (his/her/their/my/your) — usually gets 的, matching ordinary Mandarin possessive-pronoun marking.
  עַבְדּוֹ ("his servant") → "他的仆人": 的 secondary to the suffix
  שֵׁם יְהוָה (with implied "his") → "耶和华的名": 的 secondary (note the word order flips to possessor-的-possessed)
- Full-noun possessor, especially proper/geographic names or fixed pairs — usually bare, no 的.
  עֵמֶק עָכוֹר ("valley of Achor") → "亚割谷": no 的, both nouns primary in their own records
  מִשְׁפְּחוֹת יִשָׂשכָר ("clans of Issachar") → "以萨迦各族": no 的
Check the actual target text either way — both patterns are real and this is a tendency, not an absolute rule.

## COPULA / VERBLESS CLAUSES
Hebrew has no overt copula in present-tense nominal/verbless clauses (subject and predicate simply juxtapose) — unlike Greek's εἰμί, which is nearly always present. When Chinese supplies 是/有/在 with no Hebrew verb token behind it, that supplied copula is NEQ target.
  יְהוָה רֹעִי ("the LORD [is] my shepherd") → "耶和华是我的牧者": "是" → NEQ target; "耶和华" primary; "我的牧者" primary with 的 secondary to the possessive suffix
When Hebrew uses הָיָה ("to be," for past/future/emphatic contexts), it aligns normally, same COPULA STRATEGIES splits as NT Chinese (existential 有, identity 是, locative 在).

## PASSIVE VOICE
Do not assume any particular marking strategy for a Hebrew passive-stem verb (Niphal, Pual, Hofal). Unmarked/restructured-active is the clear majority (~80-82% of passive-tagged verbs, re-measured on the Simplified texts and hand-corrected): either an inherently non-agentive positional/stative verb needing no marking, e.g. נִצָּב "standing" → 站, or the clause recast fully active with a generic/implied agent, e.g. יֵאָכֵל "it will be eaten" → 要...吃.
被 is real and NOT rare (12.5% CUVS / 13.8% BOCCB2023S) — it clustered specifically around violent/adversative events (capture, destruction, burning, exile) in every sampled instance, a clean confirmation of Mandarin 被's known adversative connotation. Do not assume it by default, but do not treat it as absent either — check whether the event is a notable/adversative one.
  נִּלְכָּד (caught) + יִשָּׂרֵף (he will be burned) → "被取的人...必被火焚烧": 被 secondary to each verb
  תִּבָּקַע (broken into) → "城被攻破": 被 secondary
  נִשְׁבָּה (taken captive) → "被掳去了": 被 secondary
受/得/蒙 receive-construction is real but a small minority (~5-6% of passive-tagged verbs in both editions, lower than the NT's ~12% — check the actual verb; most 受/得/蒙 in a verse are unrelated words such as 享受/免得/得罪/以弗得). CAUTION: 得 alone is also the ordinary verb-complement particle with no passive sense at all — check the clause.
  נָצַל (be delivered, Niphal) → "得逃脱": 得 secondary
  מוּל (he will be circumcised, Niphal) → "要受割礼": 受 secondary
A 所-nominalizer strategy also occurs, framing the passive-oriented sense (secondary to the verb it frames, same pattern as the temporal/participle 所...的 construction). The literary 为+agent+所+verb passive is rare (~0.3% of passive-verb verses in CUVS, essentially absent in BOCCB2023S): CAUTION, most 为...所 strings are benefactive 为 "for X" with a 所-relative (为以色列人所行的事 "done for Israel", 为他们所积存的 "stored up for them"), not a passive. Treat 为 as a passive marker only when it means "by" (the agent follows 为 and the patient is the subject). Do not treat bare 为+agent as an agent marker: 这城必为耶和华建造 means "built for the LORD".
  הַנִּמְצָא ("[that] found") → "所遇见的": 所, 的 secondary
  נוֹדָע ("is known," Niphal) → "为众人所认识" ("known by all"): 认识 primary; 为, 众人 (agent), 所 secondary
Check the actual target text — unmarked is the most likely outcome but far from the only real option.

## CONJUNCTIONS AND PARTICLES
Align content words first; conjunctions and particles are residual.
- Waw word-part (pos=conjunction) → 和/而/但/于是/就: primary. Asyndeton → NEQ source.
- כִּי — polyfunctional; align to whichever Chinese word carries its force in context. Introducing direct speech with only punctuation → NEQ source.
- אֲשֶׁר/שֶׁ — 的 (relativizer, see PARTICIPIAL CONSTRUCTIONS) or a relative clause without a separate marker. Absorbed without correspondent → NEQ source.

## IDIOMS
meta.is_idiom: true when phrase-level correspondence has no token-level equivalent. All tokens implicitly primary; meta.secondary does not apply. Last resort — always prefer standard records, even with loose primary matches. Function-word-only source units are never idioms.\
"""

PRONOMINAL_SUFFIX_BLOCK = """\
## PRONOMINAL SUFFIXES

Pronominal suffixes are separate word-part tokens (pos=suffix). Explicit Chinese pronoun marking is the DEFAULT expectation for a pronominal suffix — check the immediate context before assuming one is dropped, not the other way around.

- Noun-hosted possessive suffixes regularly get 的 + pronoun. Primary.
  כְבוֹדוֹ ("his glory") → "他的荣耀": 他 primary; 的 secondary
  רֹאַיִךְ ("those who see you") → "凡看见你的": 你 primary
- Verb/preposition-governed object suffixes regularly get an explicit pronoun too. Primary.
  אֶעֱנֶנּוּ ("I will answer him") → "我可以回答他": both 我 and 他 primary
  לְאַחֶיךָ ("to your brothers") → "你哥哥们": 你 primary

A real minority of suffixes are dropped/absorbed — specifically when the referent is already established in context (discourse-driven omission, the same pattern as NT Chinese pro-drop) or the phrase is a fixed idiom. Secondary, no target word, in these cases.
  לְמִשְׁפְּחֹתָם ("by their families," referent already the topic of the clause) → "宗族" (Num 1:2): no explicit "their"
  בְעִתּוֹ ("in his/its proper time," idiomatic) → "随时": no explicit pronoun
Fixed honorific/divine titles can also fossilize the suffix away entirely — אֲדֹנָי ("my Lord," a lexicalized divine title) → 主, no "my."

Default to expecting an explicit correspondent; drop it only when one of the above conditions clearly applies.\
"""

NEGATION_BLOCK = """\
## NEGATION

Three source forms map to different Chinese strategies, confirmed by a raw-text spot-check: a Chinese negation correspondent is present in essentially every sampled verse. Never NEQ a negation particle when the target text plainly contains a negator.

- לֹא/לֹּא/לוֹא (ordinary negation) → 不/没/没有/并无/绝不/不再: primary to the negated verb's negation, in its own record (discontiguous from the verb — do not include "不" as secondary in the verb's own record).
  לֹא הוֹרִישׁ ("did not dispossess") → "没有赶出": primary 1:1
- אַל (jussive/prohibitive) → 不要: primary 1:1, the imperative-negation-specific "don't" form.
  אַל תִּירְאִי ("do not be afraid") → "不要害怕": primary 1:1
- אֵין/אַיִן (existential "there is no") → 没有/并无: all words carrying the negation primary.
  אֵין תּוֹרָה ("there is no law") → "没有律法": primary
  Pronominal suffixes on אֵין (e.g. אֵינֶנּוּ "he is not") → suffix word-part primary 1:1 (see PRONOMINAL SUFFIXES).
- לֹא...עוֹד ("no longer") — discontinuous, matching NT Chinese's own οὐκέτι/μηκέτι finding.
  לֹא תִטְהֲרִי עוֹד ("you will not be clean again") → "再不能洁净": both words primary to the single discontinuous Hebrew construction.\
"""

PARTICIPLE_BLOCK = """\
## PARTICIPIAL CONSTRUCTIONS

The real split is the participle's FUNCTION — verbal/predicative vs. substantive/attributive — not whether it is adjacent to the article.

### Verbal/predicative — no 的
A participle functioning as an ordinary clause predicate (an ongoing-action narrative description) renders as a plain Chinese verb, primary alone, no 的.
  רֹאֶה / מְצַעֵק ("was seeing" / "was crying out") → "看见...呼叫说": primary alone
  חוֹנֵן / מַלְוֶה ("showing favor" / "lending," habitual description) → "恩待人，借给人": primary alone

### Substantive/attributive — 的, bare-nominalized or with an explicit head noun
Confirmed regularly present — do not assume article-adjacency alone predicts a low 的 rate; check the participle's function instead.
  הַנֹּפְלִים ("those who fall," bare-nominalized, no separate head noun) → "凡跌倒的": 的 secondary, nominalizing the participle
  הַכְּפוּפִים ("those bowed down") → "凡被压下的": 被 AND 的 both secondary, stacking passive-marking and nominalization on the same participle
  הַחֹנִים ("those pitched/encamped," with an explicit head noun) → "南边安的营" ("the south-pitched camps"): 的 secondary, linking the participle to 营 ("camp")
  A lexicalized bypass is also real: some substantive participles fossilize into a plain noun that doesn't raise the 的-nominalizer question at all — לַקֹּנֶה ("to the purchaser") → "买主" ("buyer"), a single lexicalized noun.

### 所...的 framing, an alternative to bare 的
Matches the PASSIVE VOICE and general 的 pattern.
  נֹתֵן ("[which] I am giving") → "所赐给你的": 所, 的 secondary

### A cleft-emphasis strategy for a fronted/emphasized predicative participle
When the subject is fronted for emphasis in Hebrew, a predicative participle can be rendered with a 是...的 cleft rather than a bare verb.
  הֵם מַקְרִיבִם ("it is THEY who present [it]," subject fronted for emphasis) → "是他们献的": 是, 的 secondary, framing the emphasized subject-verb relationship

### Periphrastic (participle + explicit הָיָה)
הָיָה → Chinese auxiliary, separate primary record; participle → main verb, primary.\
"""

INFINITIVE_BLOCK = """\
## INFINITIVAL CONSTRUCTIONS

Independently re-verified against a 35-verse sample. Infinitive construct and infinitive absolute behave differently — check which one you have before applying either rule.

### Infinitive absolute (cognate/emphatic construction — verb doubled for emphasis) — NOT unmarked
Often renders with a Chinese modal or intensifying adverb (必/必要/总要/大大) placed before the finite verb — secondary to the finite verb, not a separate lexical item. Corpus check: such an adverb appears in about 42% (CUVS) / 31% (BOCCB2023S) of infinitive-absolute verses against a baseline of 12-18%, so it is clearly enriched but NOT categorical — mark it secondary when present, do not hunt for one when absent.
  שׂוֹשׂ אָשִׂישׂ ("I will greatly rejoice") → "我...大大欢喜": 大大 secondary
  הָיוֹ יִהְיֶה ("he will surely become") → "必要成为": 必要 secondary
  הָשֵׁב תְּשִׁיבֶנּוּ ("you shall surely return it") → "总要牵回来": 总要 secondary
  מוֹת יָמוּת ("he will surely die") → "必要死": 必要 secondary

### Infinitive construct (bare verbal noun, usually governed by a preposition) — splits by function
- Quotative לֵאמֹר ("saying") after a verb of speech — near-categorical in CUVS (说 in 96% of such verses; 76% in BOCCB2023S, which sometimes uses another speech verb or a colon): bare 说, the redundant "saying" absorbed into the ordinary speech verb, no separate marking. Primary alone.
  וַיֹּאמֶר...לֵאמֹר ("and he said, saying") → "...说": 说 primary alone, לֵאמֹר absorbed
- Purpose (לְ + infinitive construct, "in order to X") — real variation: sometimes an explicit purpose marker 为/为要 is supplied (secondary, framing the verb), sometimes the bare verb alone carries the purpose sense with no marker. Check the actual text rather than assuming either.
  לְהַטּוֹת ("to pervert") → "为要颠倒判断": 为要 secondary
  לְמַלֵּא נַפְשׁוֹ ("to satisfy his hunger") → "充饥": no separate marker, purpose absorbed into the bare compound verb
- Temporal (preposition + infinitive construct, "when/after X") — THREE coexisting strategies, not just 的时候:
  אַחֲרֵי לֶכְתָּם ("after they had gone") → "他们走后": 后 secondary
  כְּהַזְכִּירוֹ ("as he mentioned") → "他一提...就": the 一...就 ("as soon as...then") construction
  בְּרִבָם ("when they contended") → "...的时候": the same 的时候 pattern used elsewhere in this config
- Lexicalized noun bypass — some infinitive constructs fossilize into a plain noun (parallel to PARTICIPIAL CONSTRUCTIONS' לַקֹּנֶה → 买主 finding).
  שִׁבְתְּךָ ("your dwelling") → "你的居所": 居所 a plain noun, no infinitive marking needed
  הִתְיַחְשָׂם ("their genealogy") → "他们的家谱": same pattern
- Otherwise (direct object / embedded complement infinitives with none of the above functions) — the residual default: plain Chinese verb, primary alone, no separate marking.
  הַבְדִּיל ("to separate") → "分": primary alone\
"""


# ---------------------------------------------------------------------------
# Block registry and config
# ---------------------------------------------------------------------------

BLOCK_ORDER = [
    "PRONOMINAL_SUFFIX",
    "NEGATION",
    "PARTICIPLE",
    "INFINITIVE",
]

CONDITIONAL_BLOCKS: dict[str, str] = {
    "PRONOMINAL_SUFFIX": PRONOMINAL_SUFFIX_BLOCK,
    "NEGATION":          NEGATION_BLOCK,
    "PARTICIPLE":        PARTICIPLE_BLOCK,
    "INFINITIVE":        INFINITIVE_BLOCK,
}

FORCED_INCLUSIONS: dict[str, set[str]] = {}

ZHS_OT_CONFIG = LanguagePromptConfig(
    language_code="zhs",
    base_block=BASE_BLOCK,
    conditional_blocks=CONDITIONAL_BLOCKS,
    block_order=BLOCK_ORDER,
    forced_inclusions=FORCED_INCLUSIONS,
)

register_ot_language(ZHS_OT_CONFIG)
