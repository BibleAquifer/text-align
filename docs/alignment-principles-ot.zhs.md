# Alignment Principles — Mandarin Chinese, Simplified script (zhs), Old Testament

**STATUS: DRAFT — adapted from `alignment-principles-ot.zht.md`, with every example
re-verified against the Simplified texts and the corpus-scale counts re-run
(2026-12-18).** Passive voice (the section most affected) was fully re-measured and
hand-resampled; the other sections' *findings* are inherited from zht's 14–20-verse
spot-checks and were not re-sampled, only their examples re-verified (see "What was and
was not re-verified" below). Not reviewed by a native Mandarin speaker, and all
hand-classified counts are one reader's judgment.

Guidelines used by `refine-alignment` when aligning Bible translations into Simplified
Chinese against the Hebrew Old Testament (WLCM, Westminster Leningrad Codex) source.

Sections marked **[zhs]** contain Chinese-specific rules or examples. Unmarked sections
are shared with the English OT guidelines (`alignment-principles-ot.md` and
`prompt/ot/eng.py`). The NT counterpart is `alignment-principles-nt.zhs.md`.

Target texts, from `~/git/BN-Content/aquifer-pipeline/output/zhs/`:

- **CUVS** — Chinese Union Version, Simplified (the 神 edition). Primary edition.
- **BOCCB2023S** — Biblica Open Chinese Contemporary Bible 2023, Simplified (uses 上帝).
  An independent modern cross-check.

Source file (not yet written): `src/text_align/refine/prompt/ot/zhs.py`

---

## Methodology

**No alignment data is used anywhere in this document** (CUVMPS and CU2010T are not
evidence — see the zht documents for why they were rejected). The method is the zht
OT method, applied to the Simplified texts:

1. **Verse-level joins.** WLCM tokens are joined to CUVS/BOCCB2023S verse text by the
   verse files' `source_verse` column (Hebrew verse numbering), so versification
   differences are handled by the data, not by hand. CUVS ids equal `source_verse`
   throughout the OT; BOCCB2023S differs in 2,024 verses. A few verses are absent from
   a given edition's file (CUVS covers 4,062 of the 4,100 passive-verb verses).
2. **Corpus counts.** Regex/character proxies over those joins. Real and repeatable, but
   a verse-level proxy is not a token-level alignment.
3. **Verse numbers follow WLCM (Hebrew) numbering** throughout, as the joins do; a few
   psalm/prophet citations differ from English Bibles by one.
4. **Hand reading.** Random samples (fixed seeds, 35 verses per pool) classified by one
   reader. Wilson 95% intervals are quoted where a rate comes from a sample.

**How the examples were checked.** The zht examples were converted t2s with OpenCC.
Every backticked Chinese string was then searched, punctuation removed, in the CUVS and
BOCCB2023S text of its cited verse, and every Hebrew string in WLCM at its cited verse
(consonants only). Corrections found: Isa 20:6 cited `נִצַּלְנוּ` but the verse has
`לְהִנָּצֵל`; Jer 33:7 `וְנִבְנֽוּ` / `这城必为耶和华建造` is actually Jer 31:38
`וְנִבְנְתָה הָעִיר לַיהוָה` and the `为` there means "for", not "by" (see PASSIVE VOICE);
Josh 22:14 does not contain `לְמִשְׁפְּחֹתָם` or `按着宗族` (replaced, see PRONOMINAL
SUFFIXES); Gen 1:1 reads `起初，神创造天地` in CUVS (`上帝` is BOCCB2023S).

### What was and was not re-verified for zhs

| Section | Status |
|---|---|
| Passive voice | Re-measured on the Simplified texts; `为...所` hits all read; `受`/`得`/`蒙` hand-resampled (35 verses × 4 pools). **Two zht headline figures did not hold** (see below). |
| Article | Corpus counts re-run (new verse-level figures). |
| Infinitival | Two corpus checks re-run (infinitive absolute adverb; `לֵאמֹר`→`说`); the zht "4/4" claim is softened. Function-by-function sub-cases inherited. |
| Construct chains, copula, participles, pronominal suffixes, negation | Findings **inherited** from zht's spot-checks; examples re-verified in the Simplified text; not re-sampled. |

The Hebrew tokenization, the Mandarin grammar and (for CUVS) the translation itself are
the same as in zht, which is why inheriting is reasonable; the zhs NT work found that
corpus-scale figures usually agree with zht to within a point or two, but also that
hand-sampled claims can overstate (`为...所`), so inherited findings are provisional.

---

## ALIGNMENT DIRECTION

Alignments map translation → source: each record asks what Hebrew word(s) or
word-part(s) are behind this translation word.

---

## HEBREW WORD-PART TOKENS

MACULA Hebrew splits prefixed morphemes into separate word-part tokens, each with its
own ID: inseparable prepositions (בְּ/לְ/כְּ/מִ), the definite article (הַ/הָ/הֶ), the
conjunction waw (וְ/וַ/וּ), and pronominal suffixes each get their own token. Align each
word-part independently per the guidance below.

---

## ALIGNMENT PHILOSOPHY **[zhs]**

Alignments are generous: include construction-implied particles (的, aspect particles,
将/把) even where Hebrew has no separate word for them, so long as the target word
exists because of a grammatical feature carried by a specific Hebrew token or word-part.
Prefer one record per source token/word-part — split rather than group. Grammar-required
translation words are secondary to the source token whose grammar/discourse context
requires them — not NEQ. NEQ is for words with no source-language anchor at all.

---

## TOKEN ROLES **[zhs]**

primary — direct lexical or semantic connection to the Hebrew token/word-part
secondary — exists only because of a grammatical or syntactic feature of the Hebrew
token (case, aspect, construct state, coreference); no independent Hebrew word backs it
other Hebrew token → separate record

Structural constraints: every record ≥1 primary per populated side; a lone token on a
side cannot be secondary; each target token ID in exactly one record per verse.

---

## ARTICLE **[zhs]**

Chinese has no article system, matching the NT finding. The WLCM article is the `Td`
word-part (24,756 tokens). A zht spot-check of 20 verses (~30 articles) found roughly 27
of 30 with no target correspondent. The corpus re-run (verse-level, zhs) agrees on the
direction but puts the demonstrative minority higher than "close to universal":

| Verses (22,869 in both editions) | n | contain `这`/`那` — CUVS | — BOCCB2023S |
|---|---|---|---|
| article, no Hebrew demonstrative | 9,332 | 32.8% | 27.2% |
| any Hebrew demonstrative (`זֶה`/`אֵלֶּה`/`זֹאת`) | 2,306 | 74.7% | 59.9% |
| neither | 11,231 | 15.5% | 12.9% |
| article + `הַהוּא`/`הַהִיא` ("that") idiom | 422 | 68.0% (`那`) | 65.4% (`那`) |

The "neither" row is the idiomatic baseline: `这`/`那` appear in about 13–16% of verses
with no article or demonstrative to trigger them. Taking the 8,955 article verses outside
the `הַהוּא` idiom and subtracting that baseline leaves about 1,380 (CUVS) / 1,110
(BOCCB2023S) excess verses, i.e. **at most ~7.5% (CUVS) / ~6% (BOCCB2023S) of the 18,485
article tokens in those verses** render as a demonstrative — an upper bound, since the
excess also includes any other cause of an extra `这`/`那`. So Branch B (no target word,
article secondary) is the large majority (≳92%) outside the idiom, and the recurring
Branch A case is the `הַהוּא` "that day/time" idiom, where a demonstrative appears in
roughly two thirds of verses. This is consistent with zht's qualitative finding but not
with a literal "nearly universal" reading.

**The recurring minority Branch A pattern.** Instances of a supplied demonstrative in the
spot-check were tied to a noun (typically `יוֹם`/`עֵת`, "day"/"time") followed by the
demonstrative הַהוּא ("that"), the fixed "on that day/at that time" construction:

- Gen 28:19 `הַ מָּקוֹם הַ הוּא` ("that place") → CUVS `那地方` — both editions agree
  (BOCCB2023S: `那地方`).
- Isa 10:32 `עוֹד הַ יּוֹם` ("yet this/that day") → CUVS `当那日` (BOCCB2023S: `那时`).
- Amos 8:13 `בַּ יּוֹם הַ הוּא` ("in that day") → CUVS `当那日` — both editions agree.

Every other plain article in the spot-check (bare nouns like `הַמֶּלֶךְ` "the king,"
`הָעִיר` "the city," `הַלְוִיִּם` "the Levites") got no correspondent. Expect the Chinese
demonstrative mainly on the idiom, with a smaller scattering elsewhere.

Example: `הָאֱלֹהִים`/`אֱלֹהִים` → `神` (CUVS) / `上帝` (BOCCB2023S) alone — no secondary
needed beyond the article. The God word is edition-dependent.

---

## CONSTRUCT CHAINS **[zhs]**

A construct chain expresses genitive by word order and construct form (bound/absolute
noun pair) — no preposition token. Spot-checked against 18 randomly sampled
construct-state nouns, cross-checked against BOCCB2023S: **the presence or absence of
的 correlates strongly with whether the possessor is a pronominal suffix or a noun**,
a real, useful refinement over a flat "bare juxtaposition is the default" claim.

### Pronominal-suffix possessor — usually gets 的
When the construct chain's possessor is a pronominal suffix (his/her/their/my/your),
的 is commonly supplied, matching ordinary Mandarin possessive-pronoun marking:

- Gen 24:2 `עַבְדּוֹ...בֵּיתוֹ` ("his servant...his household") → CUVS `他全业最老的仆人`
  ("his entire-estate's oldest servant") — 的 present
- Judg 14:1 `מִבְּנוֹת פְּלִשְׁתִּים` ("of the daughters of the Philistines") → CUVS
  `非利士人的女儿` — 的 present
- 2 Sam 4:12 `יְדֵיהֶם...רַגְלֵיהֶם` ("their hands...their feet") → CUVS `他们的手脚` —
  的 present
- Ps 113:2 `שֵׁם יְהוָה` ("the name of Yahweh," rendered with an implied "his") → CUVS
  `耶和华的名` — 的 present, and note the word order flips (possessor-的-possessed,
  the Chinese order, versus Hebrew's possessed-possessor order)

### Noun-noun construct, especially names/geography/fixed pairs — usually bare
When both elements are full nouns (not a pronominal suffix), especially for
proper/geographic names or lexically fixed pairs, bare juxtaposition with no 的 is far
more common:

- Gen 6:6 `לִבּוֹ` region — CUVS `心中` ("heart-among") — no 的
- Josh 15:7 `עֵמֶק עָכוֹר` ("valley of Achor") → CUVS `亚割谷` — no 的 (place name,
  compound treatment)
- Josh 15:7 `מַעֲלֵה אֲדֻמִּים` ("ascent of Adummim") → CUVS `亚都冥坡` — no 的
- 1 Chr 7:5 `מִשְׁפְּחוֹת יִשָׂשכָר` ("clans of Issachar") → CUVS `以萨迦各族` — no 的
- Ps 135:17 `פִּיהֶם` region — CUVS `口中` — no 的

**Guidance**: default to secondary-的-present for a pronominal-suffix possessor
(matching ordinary Mandarin possessive marking), and default to bare noun-noun
juxtaposition (no 的, closer to the Indonesian/Arabic OT construct-chain finding) for a
full-noun possessor, especially names, geography, and fixed pairs — check the actual
target text either way, since both patterns are real and this is a tendency, not an
absolute rule.

---

## COPULA / VERBLESS CLAUSES **[zhs]**

Hebrew has no overt copula in present-tense nominal/verbless clauses (subject and
predicate simply juxtapose) — contrast Greek, where εἰμί is nearly always present. When
Chinese supplies 是/有/在 with no Hebrew verb token behind it, that supplied copula is
NEQ target. When Hebrew uses הָיָה ("to be," for past/future/emphatic contexts), it
aligns normally — same COPULA STRATEGIES splits as the NT doc (existential 有, identity
是, locative 在).

Example (verbless clause): Ps 23:1 `יְהוָה רֹעִי` ("the LORD [is] my shepherd") → CUVS
`耶和华是我的牧者` — `是` → NEQ target (no Hebrew verb token); `耶和华` primary; `我的
牧者` primary with `的` secondary to the possessive suffix.

---

## PASSIVE VOICE **[zhs]**

**Population.** Every WLCM verb token in a passive-capable stem (Niphal/Pual/Hophal,
`morph[1]` in `N`/`P`/`H`): 5,024 tokens in 4,100 verses (the same population zht used;
reproduced exactly). Each verse was joined to CUVS/BOCCB2023S text and scanned for `被`,
the `为...所` pattern, `受`/`蒙` and `得`. All figures are verse-level: a verse counts as
"marked" if the character appears anywhere in it, even when the verse holds several
verbs or the marker belongs to a different construction. 4,062 (CUVS) and 4,087
(BOCCB2023S) of the 4,100 verses are present.

| Strategy (% of passive-verb verses) | CUVS | BOCCB2023S |
|---|---|---|
| `被` in verse (exact count) | 12.5% (509) | 13.8% (566) |
| `为...所` agentive passive (all 47 regex hits read by hand; raw regex hits 31 / 16) | 0.3% (13) | 0.02% (1) |
| `受`/`蒙` in verse, no `被` (raw) | 5.8% (237) | 6.3% (256) |
| `得` in verse, no `被`/`受`/`蒙` (raw; mostly particle noise) | 8.2% (334) | 6.8% (276) |
| receive-construction after hand-resample (see below) | **~5.3% (3.5–7.4%)** | **~5.9% (4.0–7.9%)** |
| **unmarked / restructured active (remainder)** | **~82% (80–84%)** | **~80% (78–82%)** |

**Two zht headline figures did not hold.** (1) zht called `受`/`得`/`蒙` "genuinely HIGHER
than NT's" at ~20% and the unmarked share ~67%. That came from one 35-verse resample of
the whole non-`被` bucket (8/35). It cannot be right: the characters `受`/`蒙`/`得`
appear at all in only ~17% of passive-verb verses (CUVS), so a ~20% genuine rate is
impossible; the earlier sample was just too small (an 8/35 draw has a 95% interval of
about 12–39%). The re-measured receive-construction rate is ~5–6%, **lower** than the NT
zhs figure (~12–13%), not higher. (2) The unmarked share rises accordingly, to ~80–82%
(zht ~67%; NT zhs ~71–74%). The `被` rate (12.5%/13.8%) reproduces zht exactly.

**Unmarked — the majority default**, for two distinct reasons:
- Inherently non-agentive positional/stative verbs need no marking at all: Gen 24:13
  `נִצָּב` ("standing") → CUVS `站`; Judg 18:17 `נִצָּב` (same verb) → CUVS `站`.
- Restructured fully active, often with a generic/implied agent: Lev 7:6 `יֵאָכֵל`
  ("it will be eaten") → CUVS `要...吃` (recast active, "[they] shall eat"); 1 Sam 5:12
  `הֻכּוּ` ("they were struck") → CUVS `生了痔疮` ("they developed tumors," fully
  recast).

**`被` — real and not rare (12.5% CUVS / 13.8% BOCCB2023S), clustering around
violent/adversative events** (a cleaner pattern than the NT, which has no adversative
restriction): Josh 7:15 `נִּלְכָּד` ("caught") + `יִשָּׂרֵף` ("he will be burned") → CUVS
`被取的人...必被火焚烧` (both `被`-marked); 2 Kgs 25:4 `תִּבָּקַע` ("broken into") →
CUVS `城被攻破`; Jer 13:17 `נִשְׁבָּה` ("taken captive") → CUVS `被掳去了`; Dan 11:4
`תִנָּתֵשׁ` ("plucked up") → CUVS `必被拔出`. Every `被` instance in the original 20-verse
spot-check described capture, destruction, burning, or exile; that clustering was not
re-tested at corpus scale.

**`为...所` — real but rare: 13 of 4,062 CUVS passive-verb verses (0.3%), 1 of 4,087
BOCCB2023S.** The regex returns 31 CUVS and 16 BOCCB2023S verses; every one was read in
context. Genuine agentive `为`+agent+`所`+verb (the agent follows `为`, the patient is the
subject): CUVS Deut 1:13 `为众人所认识`, 1 Sam 13:4 `为非利士人所憎恶`, Ps 48:2
`为全地所喜悦`, Prov 3:32 `为耶和华所憎恶`, Prov 13:19 `为愚昧人所憎恶`, Prov 16:5
`为耶和华所憎恶`, Prov 16:12 `为王所憎恶`, Prov 22:2 `为耶和华所造`, Prov 31:23
`为众人所认识`, Isa 22:3 `为弓箭手所捆绑`, Ezek 36:4 `为…外邦人所占据、所讥刺`, Hos 5:3
`为我所知`, Hos 10:10 `为两样的罪所缠`; BOCCB2023S Gen 21:3 `为撒拉所生` ("born to him
by Sarah"). **The other 18 CUVS and 15 BOCCB2023S hits are not passive:** benefactive/
purposive `为` "for" before a `所`-relative (Judg 2:10 `为以色列人所行的事` "what he did *for*
Israel", 1 Kgs 11:38 `为大卫所立` "built *for* David", Ps 31:19 `为他们所积存的` "stored up
*for* them", Ezra 8:25 `为我们神殿所献的`, Num 7:84/88 `为行献坛之礼所献的`, and in
BOCCB2023S Neh 9:17 and Ps 107:8/15/21/31 `为世人所行的奇事` "wonders done for mankind",
Ps 139:16 `为我所定的年日`), "because of" (`为所起的誓` 2 Chr 15:15), fixed words
(`为圣所` "for the sanctuary", `为所有`, `为避所`, `为安静的居所`, `为所欲为`), or a
purpose clause (`为要成就我怒中所定的` Isa 13:3). Rule: before treating `为` as passive, check
whether it means "by" (agent) or "for" (beneficiary/purpose); only the former is a
passive marker. (This corrects the zht doc's 0.7%/0.4% regex figures, which counted
the benefactive forms.) Not every genuine hit renders the Hebrew passive verb itself —
some render a noun or an active verb in a passive-verb verse (Ps 48:2, Hos 5:3).

**`所`-nominalizer without `为`**: Judg 20:48 `הַנִּמְצָא` ("[that/those] found") →
CUVS `所遇见的` (`所...的` framing the passive-oriented sense, the same construction
found in the NT doc). CUVS Lam 4:2 writes `算为窑匠手所做的瓦瓶` ("reckoned as jars,
the work of a potter's hands") — here `为` belongs to `算为` ("regarded as") and
`窑匠手所做` is a bare agentive `所` relative, not a `为...所` passive.

**Bare `为`+agent: not established.** zht reported a variant, Jer 33:7 `וְנִבְנֽוּ`
"rebuilt" → `这城必为耶和华建造` as "rebuilt BY the LORD". The verse is actually Jer 31:38
`וְנִבְנְתָה הָעִיר לַיהוָה`, and `לַיהוָה` is "for/to the LORD": the `为` is benefactive
("built *for* the LORD"), not an agent marker. No genuine example of bare `为`+agent has
been found, so do not treat it as a strategy.

**`受`/`得`/`蒙` receive-construction — a real minority strategy, ~5–6%.** To correct the
raw rows, 35 verses were drawn at random (fixed seeds) from each pool, in each edition,
and each was classified: does `受`/`蒙`/`得` actually render a Hebrew passive verb as a
receive-construction (`受割礼`, `蒙赦免`, `蒙羞`, `得荣耀`, `得救`, `得到赦免`), or is it
unrelated (`承受`, `享受`, `免得`, `以弗得` "ephod", `得罪`, `吓得`, `不得不`, `得胜`, a
noun like `受膏者`, or a different verb in the same verse)?

| Pool (passive-verb verses) | Edition | Pool | Genuine in 35 | Estimated genuine verses | % of passive verses |
|---|---|---|---|---|---|
| `受`/`蒙`, no `被`/`为所` | CUVS | 237 | 22 (63%; 46–77%) | ~149 | ~3.7% |
| `得`, no `被`/`受`/`蒙`/`为所` | CUVS | 334 | 7 (20%; 10–35%) | ~67 | ~1.6% |
| `受`/`蒙`, no `被`/`为所` | BOCCB2023S | 256 | 20 (57%; 41–72%) | ~146 | ~3.6% |
| `得`, no `被`/`受`/`蒙`/`为所` | BOCCB2023S | 276 | 12 (34%; 21–50%) | ~95 | ~2.3% |
| **receive-construction total** | **CUVS / BOCCB2023S** | | | **~216 / ~241** | **~5.3% / ~5.9%** |

Genuine examples: CUVS Gen 17:11 `受割礼`, Lev 4:20 `蒙赦免`, Num 22:6 `受咒诅`, Ps 112:2
`蒙福`, Isa 45:16 `蒙羞`, Isa 55:12 `蒙引导`, Mic 4:10 `蒙解救`, Exod 14:4 `得荣耀`, Ps 28:7
`得帮助`, Ezek 28:22 `得荣耀`, Mal 3:15 `得建立`; BOCCB2023S `得到赦免` (Lev 5:16/5:18/
19:22), `获得拯救` (Prov 11:9), `得救` (Ps 80:8), `得不着安慰` (Isa 54:11). BOCCB2023S writes
the receive-construction with `得到`/`获得` far more often than CUVS does. Most `得`
hits are noise in both editions (`免得`, `以弗得`, `得罪`), exactly as in the NT.
Borderline calls (counted genuine): Gen 17:17 `得孩子` and Josh 24:33 `所得`; counting them
out lowers CUVS `得` to 5/35. Limits: one reader, one 35-verse sample per pool, verse-level.

**Revised guidance**: as with NT, do not assume any particular marking strategy. `被` is
well-attested in OT narrative and prose — check whether the event described is a
notable/adversative one (capture, destruction, exile) before assuming it will be
unmarked. `受`/`得`/`蒙` is a real option but a small one; check the actual verb, not
just the morphology, and remember `得` is mostly the ordinary complement particle or
part of another word. Treat `为...所` as rare and verify that `为` means "by".

---

## PARTICIPIAL CONSTRUCTIONS **[zhs]**

**Major correction from the earlier alignment-based draft.** That draft claimed
article-adjacent (attributive) participles showed near-zero `的` (1.8%, barely above
the 1.0% baseline for ordinary verbal participles) — a methodological artifact of
checking only whether `的` appeared within the participle's own narrow record span,
missing cases where `的` landed in an adjacent record instead. A 16-verse raw-text
spot-check shows the opposite: **substantive/attributive participles regularly take
的**, either bare-nominalized or paired with an explicit head noun. The real split is
between the participle's *function*, not its article-adjacency:

### Verbal/predicative — no 的, confirmed
A participle functioning as an ordinary clause predicate (an ongoing-action narrative
description) renders as a plain Chinese verb. 2 Kgs 2:12 `רֹאֶה`/`מְצַעֵק` ("was
seeing"/"was crying out") → CUVS `看见...呼叫说`: primary alone, no 的. Ps 37:26
`חוֹנֵן`/`מַלְוֶה` ("showing favor"/"lending," a habitual-description use) → CUVS `恩待
人，借给人`: primary alone.

### Substantive/attributive — 的 (bare-nominalized or with an explicit head noun)
Confirmed regularly present, correcting the earlier draft:
- Bare-nominalized (的 alone, no separate head noun — parallel to the NT's Romans
  12:8-style chain): Ps 145:14 `הַנֹּפְלִים` ("those who fall") → CUVS `凡跌倒的`;
  `הַכְּפוּפִים` ("those bowed down") → CUVS `凡被压下的` (note: combines 被 AND 的
  in one construction). Prov 28:20 `אָץ` ("one hurrying [to be rich]") → CUVS `想要急
  速发财的`.
- With an explicit head noun (的 + noun, an ordinary attributive-linker use): Num
  10:6 `הַחֹנִים` ("those pitched/encamped") → CUVS `南边安的营` ("the south-pitched
  camps"); Ezek 39:14 `הָעֹבְרִים`/`הַנּוֹתָרִים` ("those passing"/"those remaining") →
  CUVS `过路的人`/`剩在地面上的尸首` ("passersby"/"the remaining corpses").
- `所...的` framing, the same pattern found in PASSIVE VOICE and the NT doc: Ezek 3:3
  `נֹתֵן` ("[which] I am giving") → CUVS `所赐给你的`.
- Lexicalized bypass: some substantive participles have fossilized into a plain noun
  that doesn't raise the 的-nominalizer question at all — Lev 25:30 `לַקֹּנֶה`
  ("to the purchaser") → CUVS `买主` ("buyer," a single lexicalized noun).

### A cleft-emphasis strategy for predicative participles, newly surfaced
When the subject is fronted/emphasized in Hebrew, a predicative participle can be
rendered with a 是...的 cleft rather than a bare verb: Lev 21:6 `הֵם מַקְרִיבִם` ("it
is they who present [it]," subject fronted for emphasis) → CUVS `是他们献的`.

**Revised guidance**: check the participle's function (verbal/predicative vs.
substantive/attributive), not article-adjacency, before deciding whether 的 is
expected. Substantive/attributive participles regularly take 的; verbal/predicative
ones do not.

---

## INFINITIVAL CONSTRUCTIONS **[zhs]**

**Independently re-verified**, correcting the earlier "inherited by analogy" status.
A 35-verse random sample drawn from WLCM's full population of infinitive construct
(`morph[2]=c`, 6,606 tokens) and infinitive absolute (`morph[2]=a`, 882 tokens) tokens
was read directly against CUVS. The picture is more differentiated than the inherited
NT-based assumption: infinitive absolute has a real marking strategy (it is NOT simply
a bare verb), and infinitive construct splits into several distinct functional
sub-cases rather than one uniform "plain verb" outcome.

### Infinitive absolute (paired with a finite verb of the same root) — a modal/intensifying adverb, confirmed 4/4 in sample
Contrary to the inherited assumption, this is not unmarked. The emphatic/cognate pairing
renders with a Chinese modal or intensifying adverb (`必`/`必要`/`总要`/
`大大`) placed before the finite verb — secondary to the finite verb, not a separate
lexical item of its own. **Corpus check (zhs, verse-level)**: of 726 verses with an
infinitive absolute, 42% (CUVS) / 31% (BOCCB2023S) contain one of 必/必要/必定/总要/大大/
务必/定要/一定…, against a baseline of 18% / 12% for verses with a finite verb and no
infinitive absolute. So the adverb is clearly enriched (about +24 / +19 points) but is
**not near-categorical** — zht's "4/4 in sample" overstated it, and many infinitive
absolutes get no overt intensifier. Mark the adverb secondary when present; do not hunt
for one when absent.
  Isa 61:10 `שׂוֹשׂ אָשִׂישׂ` ("I will greatly rejoice") → CUVS `我因耶和华大大欢喜`: `大大` secondary to the finite verb, marking the infinitive-absolute intensification
  Gen 18:18 `הָיוֹ יִהְיֶה` ("he will surely become") → CUVS `必要成为`: `必要` secondary
  Exod 23:4 `הָשֵׁב תְּשִׁיבֶנּוּ` ("you shall surely return it") → CUVS `总要牵回来`: `总要` secondary
  2 Kgs 8:10 `חָיֹה תִחְיֶה` / `מוֹת יָמוּת` ("he will surely live" / "he will surely die") → CUVS `必能好` / `必要死`: `必`-family secondary in both

### Infinitive construct — splits by function, not one uniform pattern
- **Quotative `לֵאמֹר` ("saying") after a verb of speech** — near-categorical: renders
  as plain `说`, the redundant "saying" absorbed into the ordinary speech verb, no
  separate marking. Confirmed in 5+ of the sample's instances (2 Chr 33:30, Jer 26:3,
  Ezek 24:13, 1 Sam 9:4, Gen 38:21). Primary alone to the infinitive. **Corpus check
  (zhs)**: of 888 verses with `לֵאמֹר`, `说` appears in 96% (CUVS) / 76% (BOCCB2023S) —
  BOCCB2023S sometimes uses another speech verb or just a colon.
- **Purpose (לְ + infinitive construct, "in order to X")** — real variation: sometimes
  an explicit purpose marker `为`/`为要` is supplied (secondary, framing the verb),
  sometimes the bare verb alone carries the purpose sense with no marker at all. Prov
  17:23 `לְהַטּוֹת` ("to pervert") → CUVS `为要颠倒判断`: `为要` secondary. Esth 9:24
  `לְאַבְּדָם` ("to destroy them") → CUVS `为要杀尽灭绝他们`: `为要` secondary. Isa 20:6
  `לְהִנָּצֵל` purpose-of-escape → CUVS `为脱离亚述王逃往求救的`: `为` secondary. Contrast
  Prov 6:30 `לְמַלֵּא נַפְשׁוֹ` ("to satisfy his hunger") → CUVS `充饥`: no separate
  marker, the purpose sense absorbed into the bare compound verb alone.
- **Temporal (preposition + infinitive construct, "when/after X")** — THREE coexisting
  strategies, not just the single `的时候` pattern documented elsewhere in this doc: 2
  Sam 17:21 `אַחֲרֵי לֶכְתָּם` ("after they had gone") → CUVS `他们走后`: `后` secondary.
  1 Sam 4:18 `כְּהַזְכִּירוֹ` ("as he mentioned") → CUVS `他一提...就`: the `一...就`
  ("as soon as...then") immediate-sequence construction, a third strategy alongside
  `的时候` and `后`. Job 31:13 `בְּרִבָם` ("when they contended") → CUVS `...的时候`:
  confirming the `的时候` pattern already documented elsewhere in this doc extends to
  infinitive-construct temporal clauses too, not just prepositional phrases.
- **Lexicalized noun bypass** — some infinitive constructs have fossilized into a plain
  noun, parallel to the PARTICIPIAL CONSTRUCTIONS section's `לַקֹּנֶה` → `买主` finding.
  1 Kgs 8:39 `שִׁבְתְּךָ` ("your dwelling") → CUVS `你的居所`: `居所` a plain noun, no
  infinitive-marking needed. Ezra 8:1 `הִתְיַחְשָׂם` ("their genealogy") → CUVS
  `他们的家谱`: same pattern.
- **Otherwise (direct object / embedded complement infinitives with no separate
  marking)** — the original baseline case still holds for the remainder: plain Chinese
  verb, primary alone, no separate infinitive-marking word. This remains the correct
  default when none of the above four more specific patterns applies.

**Revised guidance**: do not apply one uniform "infinitive construct → plain verb, no
marker" rule. Check function first — quotative `לֵאמֹר` is near-always `说` with
nothing else; purpose sometimes gets `为`/`为要`, sometimes doesn't; temporal gets one
of three distinct markers depending on the specific preposition/construction; some
infinitives are lexicalized nouns; only the residual case defaults to a bare marker-free
verb. Infinitive absolute is NOT unmarked — expect a modal/intensifying adverb
(`必`/`必要`/`总要`/`大大`) secondary to the paired finite verb.

---

## PRONOMINAL SUFFIXES **[zhs]** — tag: PRONOMINAL_SUFFIX

**Major correction from the earlier alignment-based draft.** That draft claimed
explicit Chinese pronoun marking was "the exception, not the rule" for pronominal
suffixes — based on a crude character-matching check (`我你他她它们`) that missed
common pronoun forms (`它`, `她` for non-masculine/inanimate referents were
under-counted; the earlier check's own methodology notes admit this). A 14-verse
raw-text spot-check, done by careful reading rather than character search, shows the
**opposite: explicit pronoun marking is the majority outcome**, not a minority one:

- Noun-hosted possessive suffixes regularly get 的 + pronoun: Ps 72:19 `כְבוֹדוֹ`
  ("his glory," ×2) → CUVS `他荣耀的名`/`他的荣耀` — 他 present both times. Nah 3:7
  `רֹאַיִךְ` ("those who see you") → CUVS `凡看见你的` — 你 present.
- Verb/preposition-governed object suffixes regularly get an explicit pronoun too: Job
  9:32 `אֶעֱנֶנּוּ` ("I will answer him") → CUVS `我可以回答他` — both 我 and 他 present.
  1 Sam 17:17 `לְאַחֶיךָ` ("to your brothers," ×2) → CUVS `你哥哥们` — 你 present.

**A real minority of suffixes are still dropped/absorbed**, specifically when the
referent is already established in context or the phrase is idiomatic — the same
discourse-driven omission pattern found for NT Chinese pro-drop: Num 1:2
`לְמִשְׁפְּחֹתָם` ("by their families") → CUVS `宗族` (no explicit "their" — the
referent was already the topic of the clause); Ps 145:15 `בְעִתּוֹ` ("in his/its [proper]
time") → CUVS `随时` (idiomatic, no explicit pronoun).

**Revised guidance**: expect an explicit Chinese pronoun correspondent (的+pronoun for
noun hosts, a bare pronoun for verb/preposition-governed objects) as the default for a
pronominal suffix — the reverse of the earlier draft's guidance. Drop it (secondary, no
target word) only when the referent was already named earlier in the same clause/verse,
or the phrase is a recognized fixed idiom.

---

## NEGATION **[zhs]**

Spot-checked against 16 randomly sampled negation-particle verses. **Unlike the earlier
alignment-based draft's claim (98.8% "unaligned" for לֹא), a Chinese negation
correspondent is present in essentially every sampled verse** — this fully confirms
the raw-text spot-check already done during the NT doc's methodology section (which
found the same thing for the equivalent alignment-source issue) and extends it with a
larger, dedicated OT sample:

- **לֹא/לוֹא (ordinary negation)** → 不/没/没有/并无/绝不/不再, consistently present.
  Judg 1:30 `לֹא הוֹרִישׁ` ("did not dispossess") → CUVS `没有赶出`; Eccl 1:9 `אֵין כָּל
  חָדָשׁ` ("there is no new thing") → CUVS `并无新事`.
- **אַל (jussive/prohibitive "do not")** → 不要, the imperative-negation-specific form.
  Gen 21:17 `אַל תִּירְאִי` ("do not be afraid") → CUVS `不要害怕`.
- **אֵין (existential "there is not")** → 没有/并无/没有. Judg 4:27-style "no shepherd"
  constructions and Lam 2:9 `אֵין תּוֹרָה` ("there is no law/instruction") → CUVS `没有
  律法`.
- **לֹא...עוֹד ("no longer")** → discontinuous, matching NT's own finding. Ezek 24:13
  `לֹא תִטְהֲרִי עוֹד` ("you will not be clean again") → CUVS `再不能洁净`.

**Conclusion, matching the NT doc**: treat "unaligned in [any prior] gold alignment
data" as meaningless for negation — the true correspondence rate is close to universal.

---

## Open questions for the next review pass

- **Passive voice — re-measured for zhs.** Receive-construction ~5.3% (CUVS) / ~5.9%
  (BOCCB2023S), unmarked ~80–82%, `被` 12.5%/13.8%, `为...所` 0.3%/0.02%. zht's ~20%
  receive-construction and ~67% unmarked were overstated by an 8/35 sample; the zht OT
  doc should be corrected the same way (not done here). Open: a second reader for the
  four 35-verse resamples; a token-level check of how many genuine `为...所` hits render
  the Hebrew passive verb itself.
- **`被` adversative clustering** (capture/destruction/exile) rests on the zht 20-verse
  spot-check and was not re-tested at corpus scale.
- **Infinitive absolute** — enriched for an intensifying adverb but not categorical
  (42%/31% of verses vs. 18%/12% baseline). Open: which sub-cases get which adverb.
- **Infinitive construct sub-cases, construct chains (的 split by possessor type),
  participle function split, pronominal-suffix explicitness, negation, copula** — all
  inherited from zht's 14–20-verse spot-checks with re-verified examples; none re-sampled
  for zhs. Open: a zhs re-sample of each, starting with pronominal suffixes and construct
  chains (the two with the most guidance weight).
- **Article** — the verse-level figure is an upper bound; token-level attribution would
  need alignment data.
- **Single-reader limitation.** Every hand-classified count here is one reader's
  judgment, from the same model family that drafted the document, so shared blind spots
  are possible. A blind second reader was set aside as out of scope for the NT work and
  has not been done here either.
- **Native-speaker/Mandarin-linguist review** — none has happened and none is available.
  Treat the document as a draft until a Mandarin-literate reviewer has checked at least
  the `为`-passive, receive-construction, and pronominal-suffix guidance.
