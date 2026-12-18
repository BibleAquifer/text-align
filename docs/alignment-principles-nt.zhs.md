# Alignment Principles — Mandarin Chinese, Simplified script (zhs), New Testament

**STATUS: STEP 1 + STEP 3 DRAFT — examples converted and verified; corpus counts re-run
on the Simplified files (see "Step 3 results" below); prose reconciled for the re-run sections.**
Derived from `alignment-principles-nt.zht.md` (itself built from raw text + reasoning,
no alignment data). Step 1 converted every worked example to Simplified and checked each
quoted string against the real zhs target text. Step 3 re-ran the corpus-scale counts
(articles, `将`/`把`, reflexive `自己`, passive strategies). **The per-section prose
has been rewritten around the re-measured figures** for articles, `将`/`把`, reflexive
`自己`, and passive voice; any counts quoted in passing in other
sections are still zht's and are labelled as such. Pro-drop was re-sampled
(two 40-verse samples, one reader), `将`/`把` hand-read, and the `得`/`受`/`蒙` receive-construction
hand-resampled for both editions. Example verse attribution was checked and
about a dozen inherited citations corrected. Not reviewed by a native Mandarin speaker.

Guidelines used by `refine-alignment` when aligning Bible translations into Simplified
Chinese against the Greek New Testament (SBLGNT) source.

Sections marked **[zhs]** contain Chinese-specific rules or examples. Unmarked sections
are shared with the English guidelines (`alignment-principles-nt.md` and
`prompt/nt/eng.py`).

Source files (not yet written): `src/text_align/refine/prompt/nt/zhs.py`

---

## Methodology

**No alignment data is used anywhere in this document.** Same method as the zht
document: raw-text spot-checks plus whole-corpus character counts and general
Mandarin/Koine Greek linguistic knowledge. Target texts, from
`~/git/BN-Content/aquifer-pipeline/output/zhs/`:

- **CUVS** — Chinese Union Version, Simplified (`CUVS/token/token_CUVS.tsv`; 726,781
  tokens, books 01–66). Primary edition; the counterpart of zht's CUV.
- **BOCCB2023S** — Biblica Open Chinese Contemporary Bible 2023, Simplified
  (`BOCCB2023S/token/token_BOCCB2023S.tsv`; 680,504 tokens). Independent modern
  cross-check; the counterpart of BOCCB2023T. Gen 1:1: CUVS `起初，神创造天地` vs.
  BOCCB2023S `太初，上帝创造了天地`.

Do not use Biblica's `alignments-cmn` data (CUVMPS, CU2010T) as evidence: it was rejected
for zht (see that document's methodology) and has no Simplified CUV/BOCCB counterpart.

**How examples were converted (step 1).** The zht text was converted t2s with OpenCC,
then every backticked Chinese string (146 checked) was searched, punctuation and spaces
removed, in the NT text of CUVS and BOCCB2023S. 138 matched verbatim. The other 8 were
fixed or flagged: CUV-attributed quotes containing `上帝` were changed to CUVS's `神`
(1 Cor 3:16, Rom 1:7); 1 Cor 8:3 is not a `为...所` instance in either zhs edition;
Matt 6:29 had a mis-excerpted `他`; and two illustrations (`永生的道`/`圣洁的恩典`) and
the Mark 6:22 `她父亲` example were replaced after a verse-attribution check (below).
A string matching the corpus proves the quote is real, not that it sits at the cited
verse or illustrates the claimed construction, so a second pass checked attribution:
each Chinese quote was searched at its cited verse, and Greek quotes were matched to the
cited verse in SBLGNT. About a dozen zht citations were wrong (Acts 23:7→Luke 23:7,
John 4:19→Luke 17:16, John 5:35→Luke 3:15, John 8:58→John 18:5-8, John 17:5→John 16:4,
Acts 4:5→Acts 5:12, Acts 22:24→Acts 21:35, 1 Cor 4:9→2 Cor 6:9, John 8:33→John 7:47,
2 Pet 2:12→Jude 10, Matt 26:75→Matt 3:6/3:16, and `自相纷争`→Matt 12:26) and were
corrected; the zht doc should get the same fixes.

---

## Script and edition facts **[zhs]** (re-measured on NT text, 2026-12-18)

| | CUVS | BOCCB2023S |
|---|---|---|
| `神` | 1,527 | 121 |
| `帝` | 1 | 1,674 (`上帝`) |
| `着` | 1,212 | 802 |
| `著` | 0 | 0 |
| `里` (all uses, incl. non-locative) | 1,787 | 1,370 |
| `后` | 318 | 742 |

- **Word for God differs by edition.** CUVS is the 神 edition; BOCCB2023S uses `上帝`.
  zht's CUV used `上帝`, so every "God" example had to be re-quoted, and the God word
  cannot be assumed from the Greek `θεός` alone — it depends on the edition. Check
  whether the target tokenization keeps the full-width space before `神` as its own token
  (CUVS verse text has `　神`).
- **`着` in both editions.** Unlike zht (CUV `着` vs. BOCCB2023T `著`), both Simplified
  editions use `着`; `著` never occurs. The zht orthographic-divergence note does not
  apply.
- **`里`** is the single Simplified form for zht's `裏`/`裡` split. It is also used in
  non-locative words, so its count is not comparable to zht's `裏`/`裡` totals.

---
## Step 3 results **[zhs]** (re-run 2026-12-18 on CUVS / BOCCB2023S NT text)

Method: SBLGNT `lemma`/`pos`/`morph` joined by verse id (`BBCCCVVV`) to the verse and
token TSVs in `aquifer-pipeline/output/zhs/`. Verse-level or pattern-level proxies, not
token alignment — same limits as the zht document. Verse coverage: 7,939 SBLGNT verses;
CUVS matches 7,931, BOCCB2023S 7,911 (per-population n below is after that join).

**Articles** — 19,795 article tokens and 1,630 οὗτος/ἐκεῖνος tokens (identical to zht).

| | CUVS | BOCCB2023S |
|---|---|---|
| `这` / `那` (NT characters) | 2,097 / 1,852 | 1,790 / 1,529 |
| naive upper bound (all `这`+`那` ÷ articles) | 19.9% | 16.8% |
| minus demonstrative-pronoun tokens | 11.7% | 8.5% |
| control verses (no article, no demonstrative) | 842 | 839 |
| `这`/`那` characters in control | 169 | 177 |
| control verses containing `这`/`那` | 17.8% | 19.2% |
| idiom-corrected article-driven estimate | **~3.7%** | **~0.1%** |

Same shape as zht (CUV ~3–4%; BOCCB2023T slightly negative). The CUVS estimate holds at
a small single-digit minority; the BOCCB2023S figure is effectively zero, so the same
caveat applies — the correction's assumptions (100% demonstrative rendering, uniform
idiomatic base rate), not the claim, are the weak point.

**`将`/`把` standalone tokens** (the TSV's own tokenization; punctuation tokens skipped
when finding the next token). Tokenization differs from the zht files, so counts
differ (CUVS `将` 345 vs. zht CUV 308).

| | CUVS `将` | CUVS `把` | BOCCB2023S `将` | BOCCB2023S `把` |
|---|---|---|---|---|
| count | 345 | 562 | 311 | 762 |
| followed by `被` | 1 | 0 | 32 (10.3%) | 2 |
| top followers | 自己 23, 到 21, 我 15, 这 15, 他 14, 神 11 | 他 81, 他们 29, 耶稣 26, 你们 25, 我 24, 那 21 | 被 32, 把 7, 我 7, 有 7, 荣耀 7, 碗 7 | 他 51, 祂 48, 耶稣 34, 我 31, 它 29 |

The zht finding reproduces: BOCCB2023S `将`+`被`+verb is a real future-passive pattern
(32 of 311, 10.3%; zht 27 of 277, 9.7%), absent from CUVS (1 instance). A follow-up
hand-read (see the `将`/`把` section) found 42 of 345 CUVS `将` (12%) and about 155 of 311
BOCCB2023S `将` (~50%) are the future auxiliary, not disposal — all 21 CUVS `将到` read as
the auxiliary — while `把` was clean in both editions.

**Reflexive `自己`** — 903 reflexive-pronoun tokens, 5,067 αὐτός tokens (zht: 4,982;
SBLGNT lemma counts differ slightly from the zht run's filter). % of verses containing
`自己`:

| Population | CUVS | BOCCB2023S |
|---|---|---|
| genuine reflexive pronoun (n=819 / 819) | 27.0% | 20.9% |
| plain αὐτός, no reflexive (n=3,142 / 3,136) | 5.5% | 5.5% |
| neither (n=3,970 / 3,956) | 2.4% | 3.3% |
| net plain-αὐτός substitution above baseline | ~3.1% | ~2.2% |

Matches zht to within a point. Conclusion stands: `自己` is narrow.

**Passive voice** — population here is every SBLGNT token with morph voice `P`
(`V-?P…`): **3,014 tokens in 2,374 verses**. The zht document reported 2,012 tokens /
1,662 verses and its filter could not be reproduced, so **the passive rates below are
not directly comparable to the zht table** (a different, larger population).

| Strategy | CUVS (n=2,373 verses) | BOCCB2023S (n=2,367) |
|---|---|---|
| `被` anywhere in verse | 13.3% (315) | 15.8% (373) |
| `为...所` agentive passive (regex hits manually reviewed) | 0.2% (5) | 0% (0) |
| `受`/`蒙` anywhere in verse (raw, uncorrected) | 12.2% (289) | 14.5% (344) |
| `得` anywhere in verse (raw — mostly complement-particle noise) | 17.2% (409) | 14.5% (344) |

Whole-NT sanity check: `被` occurs 464 times in CUVS (identical to the zht CUV count)
and 597 in BOCCB2023S. `为...所` regex hits across the whole NT: 33 CUVS /
23 BOCCB2023S verses (exclusion list `以为`/`称为`/`叫为`/`名为`/`认为`/`作为`/`成为`/`行为`/`为何`,
no `因为`, `为止`, `所以`). **Every hit was then read manually** (see PASSIVE VOICE): only
11 CUVS verses (5 inside passive-verb verses) and 0 BOCCB2023S verses are a genuine
agentive passive; the rest are benefactive/purposive `为` or character coincidences. The `受`/`蒙`/`得` rows are raw character presence; a 35-verse
hand-resample per pool and edition (see PASSIVE VOICE) corrects them to a receive-construction
rate of ~12% (CUVS) / ~13% (BOCCB2023S) and an unmarked remainder of ~74% / ~71%. Direction matches zht: `被` is a real second-tier strategy, `为...所` the
rarest, BOCCB2023S somewhat more explicit than CUVS.

**Hand-read since:** pro-drop (two 40-verse samples, 27/34 = 79.4% same-subject continuation
dropped; see PRO-DROP) and the `将`/`把` non-disposal check (see BA/JIANG). The `得`/`受`/`蒙`
hand-resample (both editions) and verse attribution were also done. **Not available in this
setting:** a second reader (a fresh agent classifying the same items blind was declined
as out of scope) and native-speaker review — every hand-classified count in this
document is one reader's judgment.

---

## ALIGNMENT DIRECTION

Alignments map translation → source: each record asks what Greek word(s) are behind
this translation word.

---

## ALIGNMENT PHILOSOPHY **[zhs]**

Alignments are generous: include case-implied prepositions, grammatically-implied
particles, and construction-required markers (disposal `将`/`把`, aspect `了`/`着`/`过`,
nominalizer/relativizer `的`) even where Greek has no separate corresponding word for
them, so long as the target word exists *because of* a grammatical or syntactic feature
carried by a specific Greek token.

Prefer one record per source token — split rather than group. Combine into N:M records
only when tokens form an inseparable semantic/idiomatic unit or the target text cannot
otherwise assign words to individual source tokens.

Grammar-required translation words with no independent lexical content of their own
(structural `的`, aspect particles, the disposal marker, reflexive substitution for a
coreferential possessor) are secondary to the source token whose grammar/discourse
context requires them — not NEQ. NEQ is reserved for words with no source-language
anchor at all.

---

## TOKEN ROLES **[zhs]**

- **primary** — direct lexical or semantic connection to the Greek token
- **secondary** — exists only because of a grammatical or syntactic feature of the
  Greek token (case, aspect, voice, coreference, subordination); no independent Greek
  word backs it
- correspondence to a different Greek token → separate record

**Structural constraints:** every record ≥1 primary per populated side; a lone token on
a side cannot be secondary; each target token ID in exactly one record per verse.

---

## ARTICLES **[zhs]**

Chinese has no article system at all. The overwhelming majority of Greek articles
have **no target correspondent**: the noun stands bare. (The original zht pass was a
20-verse spot-check, 40+ article tokens, cross-checked against the independent edition;
it was not repeated for zhs, only the corpus counts below.)

**Corpus quantification (zhs, re-run).** SBLGNT tags 19,795 genuine article tokens
(`pos=det`, lemma `ὁ`) and 1,630 οὗτος/ἐκεῖνος tokens. Whole-NT `这`/`那` counts: CUVS
2,097 + 1,852 = 3,949; BOCCB2023S 1,790 + 1,529 = 3,319. Attributing every `这`/`那` to
an article gives an **upper bound of 19.9% (CUVS) / 16.8% (BOCCB2023S)**; subtracting the
demonstrative-pronoun tokens (assuming ~100% render as `这`/`那`, unverified) tightens it
to **11.7% / 8.5%**.

That is still too high. A control check on the verses with **neither** an article nor a
demonstrative pronoun in the Greek (842 CUVS verses, 839 BOCCB2023S) found `这`/`那` in
17.8% / 19.2% of them (169 / 177 characters) — idiomatic, untriggered supply (`那时候`,
`这样`, etc.). Subtracting that base rate across the corpus puts the article-driven
estimate at **~3.7% for CUVS**. For BOCCB2023S the same arithmetic gives **~0.1%**,
effectively zero (zht's BOCCB2023T went slightly negative). That near-zero result
shows the correction's assumptions (demonstratives render at ~100%; the idiomatic rate
is uniform across verse types) are too coarse for a precise point estimate; it does not
show the true rate is literally zero.

**Conclusion**: demonstrative rendering of a bare article is a real but small
single-digit-percent minority phenomenon, well below the naive 19.9%/11.7% bounds a bare
`这`/`那` count would suggest. This is the best estimate available without alignment
data, which would allow exact token-level attribution.

Example: `ὁ θεὸς` → `神` alone (CUVS; BOCCB2023S writes `上帝`) — no secondary needed, no NEQ needed.

The minority branch that *can* supply a target word is demonstrative/anaphoric
reference (`这`/`那`), confirmed in the sample:

- Luke 23:7 `ἐν ταύταις ταῖς ἡμέραις` ("in those days") → CUVS `那时` — both editions
  agree (BOCCB2023S: `那时`).
- Acts 25:7 `οἱ ἀπὸ Ἱεροσολύμων καταβεβηκότες Ἰουδαῖοι` ("the Jews who had come down
  from Jerusalem") → CUVS `那些从耶路撒冷下来的犹太人` — both editions agree (BOCCB2023S:
  `那些从耶路撒冷下来的犹太人`).
- 2 Cor 10:12 `τῶν ἑαυτοὺς συνιστανόντων` ("those who commend themselves") → CUVS
  `那自荐的人` — both editions agree (BOCCB2023S: `那些自我推荐的人`).
- Acts 13:32 `τὴν... ἐπαγγελίαν` ("the promise") → CUVS `那应许祖宗的话` (demonstrative
  present) vs. BOCCB2023S `上帝给我们祖先的应许` (no demonstrative, restructured) — a
  real editorial divergence on the SAME Greek article, showing this choice is a real
  translator decision, not a mechanical rule.

---

## COPULA / "TO BE" (εἰμί) STRATEGIES **[zhs]**

Greek's single verb εἰμί splits across several distinct Chinese verbs depending on what
kind of clause it is heading — confirmed against a 20-verse spot-check spanning
Matthew, Mark, Luke, John, Acts, 1–2 Corinthians, and Philippians/1 Thessalonians:

1. **Predicate-nominal identity "was X"** — `是` is the clear majority default.
   Examples: Matt 14:26 `Φάντασμά ἐστιν` → `是个鬼怪`; Luke 17:16 `αὐτὸς ἦν Σαμαρίτης` →
   `这人是撒马利亚人`; 1 Cor 3:16 `ναὸς θεοῦ ἐστε` → `你们是神的殿`.
2. **Emphatic identity `就是`** — real and not rare, and critically, **independently
   confirmed in BOTH editions at different verses**, directly refuting an earlier
   (retracted) claim that `就是` was CUVMPS-specific: Luke 3:15 (`μήποτε αὐτὸς εἴη ὁ
   χριστός`, "whether he might be the Christ") → BOCCB2023S `也许约翰就是基督` (CUVS uses
   plain `是` here — the *opposite* direction of the earlier retracted claim); John
   14:21 (`ἐκεῖνός ἐστιν ὁ ἀγαπῶν με`) → both editions independently use `就是` (CUVS
   `这人就是爱我的`; BOCCB2023S `就是爱我的人`); John 18:5-8 (`Ἐγώ εἰμι`, the divine
   self-declaration) → both editions independently use `我就是` (CUVS and BOCCB2023S
   both at 18:5/18:6/18:8; at John 8:58 neither does — CUVS `就有了我`, BOCCB2023S `我就已经存在了`); 1 Cor 3:16 →
   BOCCB2023S adds `就是` (`你们就是上帝的殿`) where CUVS uses plain `是`. The pattern:
   `就是` tends to appear on a fronted/marked/emphatic predicate-nominal construction in
   the Greek, but which specific instances get it is a real per-translator, per-verse
   choice — not a fixed rule, and not limited to either edition.
3. **Comitative "was with"** — a compound verb, not bare copula + preposition. Mark
   2:19 / John 16:4 (`ἦν ... μετ' αὐτῶν` / `ἤμην ... μεθ' ὑμῶν`) → CUVS consistently uses
   `同在` (`同在的时候`, `我与你们同在`); BOCCB2023S consistently uses a different
   surface form for the same strategy, `在一起` (`还在一起`, `跟你们在一起`) — same
   underlying comitative-copula strategy, different lexical realization per edition.
4. **Existential "there is/was"** — `有`. John 1:1 `ἦν ὁ λόγος` → `太初有道`; John 5:26
   (a "having life in himself" construction) similarly uses `有`.
5. **Locative "to be at"** — `在`. Acts 5:12 (people "were" together at a place) → `在所罗门的廊下`;
   Acts 2:44 → `都在一处`.

---

## 的 (DE) — MULTI-FUNCTION PARTICLE **[zhs]**

`的` is the single hardest-working function word in Mandarin, observed across every
sample pulled for this document performing at least four distinct roles:

1. **Possessive/genitive marker** — secondary to the genitive-case Greek noun/pronoun.
   Matt 18:23 `τῶν δούλων αὐτοῦ` → `他仆人` (CUVS; the fuller `他的仆人` is also attested,
   e.g. Matt 8:13, depending on phrasing).
2. **Attributive-adjective linker** — secondary to the adjective it links; seen
   e.g. 1 Pet 2:9 `ἔθνος ἅγιον` → CUVS `圣洁的国度`, 1 Pet 2:5 `ἱεράτευμα ἅγιον` → `圣洁的祭司`.
3. **Nominalizer for substantive participles** — always secondary to the participle it
   nominalizes. Confirmed repeatedly: John 3:16-style `ὁ πιστεύων` constructions and
   Rom 12:8-style lists of substantive participles (`ὁ παρακαλῶν... ὁ μεταδιδοὺς... ὁ
   προϊστάμενος... ὁ ἐλεῶν`) → CUVS `劝化的...施舍的...治理的...怜悯人的` — a chain of
   bare `的`-nominalized verbs with no separate pronoun/head-noun needed, matching
   Indonesian's "yang" and French/Spanish "qui/que."
4. **Related nominalizer `所`** — a second, more literary nominalizing strategy
   surfaced repeatedly alongside `的`, especially for passive/patient-oriented senses
   (see PASSIVE below): Acts 10:17 `τὸ ὅραμα ὃ εἶδεν` ("the vision which he saw") → CUVS
   `所看见的异象` (`所` + verb + `的` + noun, a discontinuous nominalizing frame around
   the verb). This wasn't isolated as a separate pattern in the earlier alignment-based
   draft — worth its own attention alongside `的`.

---

## BA/JIANG DISPOSAL CONSTRUCTION (将/把) **[zhs]**

Mandarin has a dedicated "disposal construction" that fronts a definite/specific direct
object before the verb, marked by `将` (literary/written register — dominant in CUVS) or
`把` (colloquial). The marker itself is a pure grammatical device with **no independent
lexical content** — secondary to the direct-object noun phrase it fronts, not to the
verb.

**Disambiguation, corpus-level token check (zhs, re-run).** A bare character search for
`将` overcounts: it is polysemous ("about to," the noun `将来`, etc.). Counting only the
standalone single-character token from the target TSV's own tokenization removes most of
that margin, because the tokenizer keeps the adverbial/lexicalized uses (`将要`, `将来`,
`必将`, `将近`, `把手`, `火把`, `把柄`, `一把`/`两把`, `把守`, `把握`, …) as separate compound
tokens. (The zht pass also listed `将到` as fused; in the zhs tokenization it is **not**
reliably fused — see below.)

| | CUVS `将` | CUVS `把` | BOCCB2023S `将` | BOCCB2023S `把` |
|---|---|---|---|---|
| standalone count | 345 | 562 | 311 | 762 |
| followed by `被` | 1 | 0 | 32 (10.3%) | 2 |

Disposal requires a definite NP after the marker, not a bare verb. Top followers:
CUVS `把` — `他` 81, `他们` 29, `耶稣` 26, `你们` 25, `我` 24, `那` 21; BOCCB2023S `把` — `他` 51,
`祂` 48, `耶稣` 34, `我` 31, `它` 29.

**Hand-read of the non-obvious followers (zhs, 2026-12-18).** Every `将`/`把` instance
whose next token was not an obvious pronoun/name/noun was printed in context and
classified as disposal (the next material is the fronted object NP, including relative-
clause-headed NPs like `将所看见的…`, `把刚才看见的…`) or non-disposal (`将` is an
auxiliary/adverb, i.e. the next material is a verb, predicate, or preposition).
Followers that were plainly nouns, pronouns or names (the large majority) were not
printed and are counted as disposal. This is one reader's classification of follower
tokens in context, not a re-check of each verse's Greek, so counts are approximate.

| | CUVS `将` | CUVS `把` | BOCCB2023S `将` | BOCCB2023S `把` |
|---|---|---|---|---|
| standalone count | 345 | 562 | 311 | 762 |
| non-obvious followers read | 71 | 36 | 187 | 61 |
| non-disposal | **42 (12%)** | 0 | **~155 (~50%)** | 0 |

- **CUVS `将` 42 non-disposal.** 21 are `将到` — all 21 read as the auxiliary "about to /
  will come" (`日子将到` "the days are coming," `时候将到`, `黑夜将到`, `他将到四十岁`,
  `将到大马士革` "about to arrive at Damascus"), none disposal. The other 21 are `将`+predicate
  forms: `将有` ×8 ("there will be"), `称为`, `晚`/`亮` (`天将晚`/`天将亮`), `尽`, `成`, `满`,
  `完`, `行尽`, `为大`, `废`, `宰`, `比` (`将比这更大的事`). Everything else read as disposal
  (e.g. `将自己…`, `将所看见的告诉人`, `将荣耀归给…`). The zht ~2.3% verb-initial figure
  cannot be carried over: zht's tokenizer fused `将到` and similar forms into single
  tokens, the zhs tokenizer does not.
- **BOCCB2023S `将` ≈ half non-disposal.** The 32 `将被` instances are only part of
  it. The rest of the ~155 are `将`+verb/predicate: `将有` ×7, `将成为` ×5, `将比` ×5,
  `将在那里` ×5, `将为/为了/因/凭` ×~8, `将攻打` ×6, `将到` ×4, `将临` ×3, `将破晓` ×3,
  `将出现` ×3, `将是` ×3, `将与` ×3, plus ~15 single-verb cases (`将复活`, `将杀害`,
  `将传遍天下`, `将得饱足`, `将受审判`, `将教导你们`, `将遭人迫害`, …), and `将把` ×7
  (future `将` + disposal marker `把` — here `将` is the auxiliary and `把` the disposal
  marker). BOCCB2023S uses `将` as an ordinary future-tense auxiliary far more than CUVS
  does; its disposal marker is `把` (762 vs. 311 `将`, and `将` is disposal only about
  half the time).
- **`把` is clean in both editions.** The 36 CUVS and 61 BOCCB2023S non-obvious
  followers were all NP-initial: adjective/numeral-modified nouns (`把新布`, `把大磨石`,
  `把好东西`, `把两只船`) or relative/participial-headed NPs (`把刚才看见的告诉别人`,
  `把生来是瞎子的眼睛`, `把从祂那里听到的`). None read as a non-disposal `把`. (BOCCB2023S
  `把被` ×2 is `把被鬼附身的人…`, an NP headed by a passive participle, still disposal.)

**A BOCCB2023S-specific pattern, reproducing the zht finding**: standalone `将` +
`被` + verb is a future-tense/prospective adverb fronting an explicit passive clause
("will be [verb]ed"), not disposal — 32 of 311 BOCCB2023S `将` (10.3%; zht BOCCB2023T
was 27 of 277, 9.7%). Examples: Matt 9:15 `将被带走` ("will be taken away"), Matt 10:17
`将被送上法庭`, Matt 24:40 `一个将被接去，一个将被撇下`, Matt 17:22/20:18 `人子将被交在人手中`
/`将被交给祭司长`. CUVS has 1 such instance across its whole NT `将` set — a real
cross-edition difference in how the two translations mark future passive voice. (The
examples above are the converted zht examples, verified as strings in BOCCB2023S; the 32
zhs instances were counted, not individually re-read.)
**Guidance**: when scanning `将` (not `把`) for disposal candidates, look at what follows.
A fronted object NP (pronoun, name, noun phrase, or a `…的` relative-headed NP) means
disposal, and `将` is secondary to that NP. A verb, predicate, `被`, or a preposition
means `将` is the future/prospective auxiliary — not disposal — and the record should
treat `将` as secondary to the verb it modifies (tense/aspect marking), with `被`
handled under PASSIVE VOICE below. This matters far more for BOCCB2023S (about half of
all `将`) than for CUVS (about 12%, mostly `将到` and `将有`).

Genuine disposal-construction examples, spanning Matthew, Acts, and Revelation:

- Matt 5:24 `καὶ ἄφες ἐκεῖ τὸ δῶρόν σου` (restructured with a supplied "leave") → CUVS
  `就把礼物留在坛前`
- Acts 18:16 `ἀπήλασεν αὐτοὺς ἀπὸ τοῦ βήματος` ("drove them from the tribunal") → CUVS
  `就把他们撵出公堂`
- Rev 6:16 (people asking the mountains to hide them) → CUVS `把我们藏起来`

Object aligns overwhelmingly to a noun or pronoun as expected; the marker itself is
secondary, never NEQ.

---

## REFLEXIVE 自己 **[zhs]**

The original zht pass spot-checked 15 verses containing αὐτός and was then scaled to
the corpus; the corpus step was re-run for zhs. Using SBLGNT's lemma tags: genuine Greek
reflexive pronouns (ἑαυτοῦ/σεαυτοῦ/ἐμαυτοῦ, 903 tokens) vs. plain αὐτός (5,067 tokens),
each joined to CUVS/BOCCB2023S verse text, plus a zero-trigger control population
(verses with neither) for the baseline idiomatic rate of `自己`.

**Corpus results (zhs)** (percentage of verses containing `自己` anywhere):

| Population | CUVS | BOCCB2023S |
|---|---|---|
| Contains a genuine reflexive pronoun (n=819) | 27.0% | 20.9% |
| Contains plain `αὐτός`, no reflexive (n=3,142 / 3,136) | 5.5% | 5.5% |
| Contains neither (control/baseline, n=3,970 / 3,956) | 2.4% | 3.3% |

**Two findings.**

*Even a genuine Greek reflexive pronoun renders as `自己` only a minority of the time* —
27.0% / 20.9%, not a near-default. The zht pass read a 20-verse sample of the
non-`自己` majority and found a small reciprocal branch (`彼此` / `自相`, ~6.6% of those
cases — e.g. Acts 15:39's mutual separation `彼此分开`, or Matt 12:26 `ἐφ᾽ ἑαυτὸν` "against
himself" rendered `自相纷争`) and a much larger plain-pronoun/no-marker branch (~93%) where a reflexive
possessive or object renders as an ordinary pronoun with no distinct reflexivity marking.
**That hand-read split was done on the zht text and has not been repeated for zhs**; the
qualitative reading is expected to carry over (same Mandarin grammar) but the percentages
are zht's. Clear plain-pronoun/no-marker case: Matt 9:21 `ἔλεγεν γὰρ ἐν ἑαυτῇ` → CUVS `因为她心里说`,
BOCCB2023S `因为她心想` (no `自己` in either; the zht Mark 6:22 `她父亲` example was a
miscitation and has been dropped). Chinese frequently doesn't mark reflexive
possession when the antecedent is already the clause's subject and no ambiguity results.

*Plain-`αὐτός` substitution is genuinely narrow.* Comparing the plain-`αὐτός` population
(5.5%) against the zero-trigger baseline (2.4% / 3.3%) isolates the reflexive-for-plain
effect at roughly **~3.1% (CUVS) / ~2.2% (BOCCB2023S) net above baseline** — small but
real, confirming "conditioned on subject-coreference" rather than a general
pronoun-rendering strategy. The zht results (27.0%/20.9%; 5.5%/5.5%; 2.4%/3.2%) agree
with these to within a point, so the script change did not move this finding. This
supersedes the retracted draft's ~49%/~32% split.

---

## PASSIVE VOICE **[zhs]**

The original zht pass spot-checked 25 randomly sampled Greek passive-stem verbs and was
then scaled to the corpus; the corpus step was re-run for zhs. Every SBLGNT verb token
whose morph voice is passive (Robinson `V-?P…`) — **3,014 tokens in 2,374 verses** — was
matched to its CUVS/BOCCB2023S verse text and scanned for `被`, `为...所`, `受`/`蒙`, and
`得`. **This population is larger than the zht pass's (2,012 tokens / 1,662 verses),
whose filter could not be reproduced, so the zhs percentages are not directly
comparable to the zht table.** All figures are verse-level: a verse counts as
"marked" if the character/pattern appears anywhere in it, even when the Greek verse
holds several verbs or the marker belongs to a different construction.

**Corpus results (zhs)** (percentage of passive-verb verses; n = 2,373 CUVS / 2,367
BOCCB2023S):

| Strategy | CUVS | BOCCB2023S |
|---|---|---|
| `被` in verse | 13.3% (315) | 15.8% (373) |
| `为...所` agentive passive (all regex hits read manually; raw regex hits 12 / 10) | 0.2% (5) | 0% (0) |
| `受`/`蒙` in verse (raw, uncorrected) | 12.2% (289) | 14.5% (344) |
| `得` in verse (raw; mostly complement-particle noise) | 17.2% (409) | 14.5% (344) |
| verses with none of `被`/`受`/`蒙`/`为...所` | ~76% | ~71% |
| verses with none of the above nor `得` (floor for unmarked) | ≥ ~63% | ≥ ~61% |

**Hand-resample (2026-12-18).** To correct the raw `受`/`蒙`/`得` rows, 35 verses were drawn at
random (fixed seeds) from each pool, in each edition, and every Greek passive verb in them
was read against the Chinese: does `受`/`蒙`/`得` actually render that passive verb as a
receive-construction (`受洗`, `蒙召`, `得救`, `得到赦免`), or is it unrelated (`承受`, `蒙着头`,
`害怕得很`, `免得`, `得胜`, `变得昏暗`, `看得见`)?

| Pool (passive-verb verses) | Edition | Pool size | Genuine in 35-verse sample | Estimated genuine verses | % of passive verses |
|---|---|---|---|---|---|
| `受`/`蒙` present, no `被` | CUVS | 235 | 26 (74%; ~57–86%) | ~175 (134–202) | ~7.4% (5.6–8.5%) |
| | BOCCB2023S | 298 | 19 (54%; ~38–70%) | ~162 (114–207) | ~6.8% (4.8–8.8%) |
| `得` present, no `被`/`受`/`蒙`/`为...所` | CUVS | 308 | 12 (34%; ~21–51%) | ~105 (65–157) | ~4.4% (2.7–6.6%) |
| | BOCCB2023S | 254 | 21 (60%; ~44–74%) | ~152 (111–189) | ~6.4% (4.7–8.0%) |
| **receive-construction total** | **CUVS** | | | **~280** | **~11.8% (8.3–15.1%)** |
| | **BOCCB2023S** | | | **~314** | **~13.3% (9.5–16.7%)** |

The two editions differ mainly in how `得` is used. CUVS `得` is mostly noise
(`害怕得很`, `免得`, `得胜`); BOCCB2023S writes the receive-construction with `得到` far
more often (`得到赦免`, `得到释放`, `得到了安慰`, `得到权柄`) and `得救` is shared. Its `受`/`蒙`
pool is noisier, with fewer genuine passive renderings (`享受`, `受苦` for non-passive
verbs, `蒙头`). The raw rows (CUVS `受`/`蒙` 12.2%, `得` 17.2%; BOCCB2023S 14.5%, 14.5%)
thus correct to a receive-construction rate of **~12% (8–15%) for CUVS and ~13% (9–17%)
for BOCCB2023S**, both agreeing with zht's ~9–11% within the intervals. With `被`
(13.3% / 15.8%) and `为...所` (0.2% / 0%), the **unmarked/restructured-active remainder
is ~74% (71–78%) for CUVS and ~71% (67–74%) for BOCCB2023S** — in line with zht's
~75–77% / ~72–75% and inside the earlier bounds. BOCCB2023S is somewhat more explicit
on both `被` and receive-construction, as zht found. Limits: one reader, one sample per
pool, verse-level (a verse counts once however many passive verbs it holds), and the
ambiguous `得` cases (e.g. `变得强健` for `ἐκραταιοῦτο`, `得知` for `μηνυθείσης`) are
judgment calls — `得知` was counted as genuine, `变得…` as not. Whole-NT sanity check: `被`
occurs 464 times in CUVS (identical to the zht CUV count) and 597 in BOCCB2023S.

Confirming the direction of the original spot-check with corpus numbers: the
Greek passive verb is most often rendered with a plain Chinese verb carrying no passive
morphology, or the whole clause is restructured as active voice. Examples: Acts 22:28
`γεγέννημαι` ("I have been born [a citizen]") → CUVS `我生来就是` (both editions
identical); Rev 11:13 `ἀπεκτάνθησαν` ("were killed") → CUVS `因地震而死的` ("died
because of the earthquake" — the agent-demoting passive recast as an intransitive
death-event); Luke 24:47 `κηρυχθῆναι` ("[a message] is to be proclaimed") → CUVS
`人要...传...道` (recast fully active, "people will proclaim..."); 2 Pet 1:3
`δεδωρημένης` ("having been given") → CUVS `已将...赐给我们` (recast fully active with
God as subject, using the BA-construction to front the gift); 40027003 `κατακρίνω`
("condemned") → CUVS `已经定了罪` (unmarked-active), vs. BOCCB2023S `耶稣被定了罪`
(`被`-marked) — same Greek verb, same verse, genuinely different strategy per edition,
underscoring that this is a real translator choice, not a fixed rule.

**A genuinely new finding from this raw-text pass, now confirmed and scaled to the
full corpus**: a classical/literary passive-marking construction, `为`+agent+`所`+verb
(distinct from `被`), first surfaced from only 2 instances in one verse (2 Cor 6:9):
`ἀγνοούμενοι` ("unknown") → CUVS `不为人所知` ("not known by people"); the parallel
clause `ἐπιγινωσκόμενοι` ("well known") → CUVS `人所共知的` ("commonly known by
people"). A full-corpus pattern search (`为` not preceded by `因` — excludes the
unrelated conjunction `因为` "because" — followed within a few characters by `所` not
immediately followed by `以` — excludes `所以` "therefore") finds this construction is
**a real but small construction in CUVS and absent from BOCCB2023S**. The zhs regex
returned 33 CUVS and 23 BOCCB2023S verses NT-wide (12 / 10 inside passive-verb verses)
after an automatic exclusion list (`以为`, `称为`, `叫为`, `名为`, `认为`, `作为`, `成为`, `行为`,
`为何`). **Every hit was then read manually (2026-12-18).**

*CUVS — 11 genuine verses (12 instances) of 33.* Genuine agentive `为`+agent+`所`+verb:
Matt 24:45 `为主人所派`, Acts 10:22 `为犹太通国所称赞`, Acts 10:35 `为主所悦纳`, Rom 1:7
`为神所爱`, Rom 12:21 `为恶所胜`, Rom 14:18 `为神所喜悦，又为人所称许` (two), 1 Cor 6:2
`为你们所审`, 2 Cor 6:9 `不为人所知`, Gal 4:4 `为女子所生`, Eph 5:10 `为主所喜悦的事`, Phil
4:18 `为神所收纳、所喜悦的祭物`. Only 5 of these sit in verses SBLGNT tags with a passive
verb (Acts 10:22, Rom 12:21, 1 Cor 6:2, 2 Cor 6:9, Phil 4:18) — **so 0.2% of passive-verb
verses, not the 0.5% the regex implied.** The other six render a Greek *adjective or
deponent/active form* (`ἀγαπητοῖς` "beloved," `εὐάρεστος` "pleasing," `δεκτός`,
`γενόμενον` "born," and Matt 24:45's active `καταστήσει`) as a Chinese passive: `为...所`
is a literary way to say "X-ed by Y" regardless of the Greek voice. The remaining 22
CUVS hits are not passive. Categories, all of which share the character sequence:
- benefactive/purposive `为` "for/on behalf of" + a `所`-relative: Matt 25:34 `为你们所预备的国`
  ("prepared *for* you"), Matt 25:41, Mark 5:19 `为你所做的事`, John 6:51, John 17:9,
  1 Cor 2:9 `为爱他的人所预备的`, 2 Cor 1:7 `为你们所存的盼望`, Eph 3:13, Col 1:25, Phlm 10,
  Phlm 13, Heb 6:10; Rom 15:31 `为耶路撒冷所办的捐项`;
- "because of/about" `为`: Acts 4:21, Acts 15:2, Acts 28:20 (`为以色列人所指望的`), 2 Cor 1:11,
  Phil 1:27;
- a fixed word containing `为`: Mark 7:6 `假冒为善之人所说`;
- a different word containing `所`: Acts 7:46 `居所`, Acts 25:26 `有所陈奏`;
- Heb 2:10 `为万物所属、为万物所本` ("for whom/through whom") — not agentive.

*BOCCB2023S — 0 genuine of 23.* Every hit is `为` "for/about" (`为你所行的奇事`,
`为万人所流`, `为基督所受的凌辱`, `为自己所犯的…悔改`), a fixed word (`为人处世`, `为所有的`), or `称…为`
(`称他们为‘我所爱的’`). The earlier ~0.4% was all false positives. BOCCB2023S writes the
same passive sense with a bare `所`, no `为` (`上帝所爱`, `上帝所认识的`, cf. Rom 1:7 and
1 Cor 8:3), which this regex does not capture and which was not counted.

The zht document's "~27 CUV / ~18 BOCCB2023T genuine" figures are likely inflated by the
same benefactive `为…所` forms: they came from a pattern search with a manual exclusion
list that does not name the benefactive category. **Treat `为`+agent+`所`+verb as a real
but rare literary passive in CUVS (~11 verses NT-wide) and effectively absent from
BOCCB2023S**; zht's "moderately common" framing does not carry over. Before marking `为`
as passive, check whether it means "by" (the agent follows `为`, the patient is the
clause's subject) or "for" (a beneficiary or purpose).

**`受`/`得`/`蒙` receive-construction** — a real second-tier minority strategy: after a CUVS
hand-resample (35 verses per pool), about 12% of passive-verb verses (plausibly 8–15%;
raw `受`/`蒙` 12.2% and `得` 17.2% overcount because of non-passive uses) — see the
table above; zht's corrected estimate was ~9–11%. Corrected BOCCB2023S rate ~13%. This corrects the original zht 25-verse sample (1 clear instance,
called "genuinely rare") and an earlier nine-verse over-generalization from baptism-specific examples. Genuine
hits (zht resample examples verified as strings in the zhs text; the zhs resample
added `受逼迫`, `受冤屈`, `受了伤`, `受审问`, `受割礼`, `蒙恩`, `蒙召`, `蒙了光照`, `得安慰`, `得赦免`,
`得救`, `得荣耀`, `得了释放`): Matt 3:6/3:16
`ἐβαπτίζοντο`/`βαπτισθεὶς` → `受他的洗`/`受了洗` (baptism, both editions); John 7:47
`πεπλάνησθε` ("you are deceived") → CUVS `你们也受了迷惑`; Mark 10:38-39
`βαπτίζομαι`/`βαπτισθῆναι` → CUVS `我所受的洗，你们能受吗`; Luke 16:25's
`ὀδυνᾶσαι`/`παρακαλεῖται` in the same verse → CUVS `也受过苦...如今他在这里得安慰，你倒
受痛苦` (both `受` and `得` in one verse). `得` specifically requires hand-verification
per instance — it is also the ordinary verb-complement particle (`害怕得很` "very
afraid") with no passive sense at all, and that noise is *not* filtered out by a bare
character search.

**`被`** — the second most common marked strategy, not rare: 13.3% of CUVS's and 15.8% of
BOCCB2023S's passive-verb verses (315 / 373 verses, verse-level presence — see table
above), correcting the zht 25-verse sample's "zero instances, genuinely rare" finding,
which was too small a sample to land on a representative rate. BOCCB2023S uses `被` at a
moderately higher rate than CUVS, consistent with its higher rate of explicit passive
marking generally (see the `将`+`被` future-passive finding under BA/JIANG above). The
two editions still frequently diverge on the *same* verse (1 Cor 8:5 `λεγόμενοι`
"so-called" → BOCCB2023S `被称为神明的` vs. CUVS's unmarked `称为神的`; Rom 10:10
`πιστεύεται` "believes/is believed" → BOCCB2023S `被称为义人` vs. CUVS's active-restructured
`心里相信就可以称义`) — `被` is a live option for either editor, but which verses get it is a
per-translator choice, not predictable from the Greek voice morphology alone.

**A reflexive/self-directed conversion, also new to this pass**: Jude 10
`φθείρονται` ("are destroyed/corrupted") → CUVS `败坏了自己` ("ruin themselves") —
Greek passive recast as an active verb with a reflexive object, a fourth distinct
restructuring strategy alongside unmarked/`为...所`/`受`-construction.

**Revised guidance**: do not assume any particular marking strategy for a passive verb.
The unmarked/restructured-active outcome is clearly the most common in this sample;
`被`, `受`/`得`/`蒙`, and `为...所`/`所...的` are all real but minority strategies, and
which one (if any) appears for a given verse is not predictable from the Greek voice
morphology alone — check the actual target text.

---

## ASPECT PARTICLES (了/着/过) **[zhs]** — tag: VERBAL_ASPECT

Mandarin marks verbal aspect (not tense) with post-verbal particles rather than
inflection. Spot-checked against 12 randomly sampled Greek perfect-tense verbs:

- **`了` (perfective/completed action)** — the default for telic/punctual completed
  events. Matt 26:56 `γέγονεν` ("has taken place") → CUVS `成就了`; John 17:6
  `τετήρηκαν` ("have kept") → CUVS `遵守了`.
- **`过` (experiential, "have ever...")** — for anterior/experiential-reference
  perfects, especially recalling a past event's occurrence rather than its completed
  result. John 5:37 `μεμαρτύρηκεν` ("has testified") → CUVS `作过见证`; Rom 9:29
  `προείρηκεν` ("said before/predicted") → CUVS `先前说过`.
- **No particle at all — stative verbs are the systematic exception.** Every sampled
  instance of the "know" family (οἶδα/οἴδαμεν/οἴδατε) — John 4:25, 7:27, 13:17-18,
  20:2 — rendered as bare `知道` with no `了`/`过` at all, in both editions, every time.
  Stative verbs describing an ongoing state of knowledge do not take an aspect
  particle the way telic/punctual events do.
- **`过` is not obligatory even for negated perfects** — a real correction to an
  over-generalization risk: John 5:37's negated perfects `ἀκηκόατε`/`ἑωράκατε` ("you
  have never heard... never seen") → CUVS `从来没有听见...也没有看见`, with **no** `过`
  at all, despite matching the same "negated perfect" shape that earlier examples
  (Matt 12:3 `没有念过吗`) did take `过` on. Whether `过` appears on a negated perfect
  is real per-instance variation, not a fixed rule — check the specific verb and verse.
- **`着` (durative)** — both editions use `着` (CUVS 1,212, BOCCB2023S 802 in the NT;
  `著` 0 in both). Unlike zht, there is no orthographic difference between editions to
  note. Grammatical behavior of `着` itself was not re-verified for zhs.

---

## LIGHT VERB / RESULTATIVE-DIRECTIONAL COMPOUNDS **[zhs]**

Chinese verb compounds routinely fuse a main verb with a resultative or directional
complement into what surfaces as a single multi-character word, where Greek expresses
the same event with one plain verb. Treat the head morpheme as primary and the
result/direction morpheme as secondary to the same Greek verb, unless the compound is
itself a lexicalized idiom.

Confirmed repeatedly across samples pulled for other sections: Acts 16:24 (jailer
action) → CUVS `把他们下在内监里` uses a directional `下` ("put down/into"); Acts 18:16
→ `撵出` ("drive-out"); Acts 21:35 (soldiers) → `抬起来` ("lift-up"); Matt 1:21 →
`救出来` ("save-out"). All show the same primary-head + secondary-directional-
complement pattern.

---

## PRO-DROP / TOPIC CONTINUITY **[zhs]**

Like Indonesian, Mandarin subject-pronoun use is discourse-driven, not
grammar-driven — visible throughout every sample pulled for this document. A pronoun
tends to be supplied when a clause introduces or re-establishes a subject/topic, and
dropped when a coordinate clause continues the same topic. Example: Acts 5:12's `ἦσαν
ὁμοθυμαδὸν ἅπαντες ἐν τῇ Στοᾷ Σολομῶντος` → CUVS `他们都同心合意地在所罗门的廊下` (subject
supplied once, continuing from the prior clause's established topic).

**Scaled up to a 40-verse hand-read sample, with an important scope clarification.**
There is no morphological trigger in SBLGNT to filter on directly — pro-drop is about
an *absent* pronoun, not a tagged one — so this uses a proxy population: NT verses
containing ≥2 finite 3rd-person indicative verb tokens (regex `V-\d?[A-Z]{2}I-3[SP]`
on SBLGNT `morph`; **3,440 verses, 8,837 verb tokens** — the verse count matches the
zht pass exactly, the token count does not, 11,382 there). A random sample of 40 verses
(seed 20261218) was read in full against CUVS and every clause classified as either
(a) introducing/re-establishing a subject (a subject shift, or a return to a topic after
an interruption) or (b) continuing the immediately preceding clause's same subject.
Only (b) is the pro-drop-relevant case. A first draw from this sample was discarded
because its regex missed second-aorist/second-tense forms (e.g. `ἔπεσαν`), shrinking the
population to 2,568 verses; the numbers below are from the corrected population only.

**Result, isolating the continuation case.** Same-subject continuation slots were
counted within the verse, by Greek subject identity, and each slot classified by what CUVS
does: **D** = pronoun/noun dropped, **P** = pronoun supplied, **N** = noun repeated.
Greek participle + finite verb pairs rendered as two coordinate Chinese predicates (e.g.
`彼得想起…，就对他说`) count as slots; where the Chinese restructures the subject so the
referent changes, the slot is excluded (42009039 `κράζει`).

| Slot set | n | D (dropped) | P (pronoun) | N (noun repeated) |
|---|---|---|---|---|
| finite-verb pairs only | 10 | 8 (80%) | 1 | 1 |
| plus participle→finite coordinate predicates | 15 | **13 (86.7%)** | 1 | 1 |

(Wilson 95% interval on 13/15: roughly 62–96%.) The one P is a poetic parallelism
(Matt 12:20 `压伤的芦苇，他不折断；将残的灯火，他不吹灭` — `他` repeated for balance); the one
N is a discourse restructuring (Luke 9:39 `他被鬼抓住就忽然喊叫；鬼又叫他抽风` — the Chinese
shifts the subject from the boy to the demon where Greek keeps the demon throughout, so a
noun is needed). Representative D examples: Mark 2:12 `那人就起来，立刻拿着褥子，当众人面前出去了`
(subject stated once); Luke 7:44 `这女人用眼泪湿了我的脚，用头发擦干`; John 11:11 `耶稣说了这话，
随后对他们说`; Acts 16:4 `他们经过各城，把…条规交给门徒遵守`; Rev 11:13 `其余的都恐惧，归荣耀给
天上的神`; Rev 13:12 `它在头一个兽面前，施行…权柄，并且叫地和…的人拜…`.

The introduction/re-establishment case came out as the zht sample found it: every
re-established or newly introduced subject in the sample was explicit (about 10 slots,
e.g. Mark 2:12 `那人`, Luke 8:25 `他们`, Luke 9:51 `他就定意`, John 13:31 `耶稣就说`, Acts
13:13 `约翰就离开他们`, Rev 11:13 `其余的`), none dropped. Verse-initial clauses whose
subject is carried from the *previous verse* (e.g. Acts 3:10 `认得他是…`) were not counted
as slots, since the sample is read verse by verse.

**Second sample (extension).** A further 40 verses (seed 20261221, disjoint from the
first), same method, gave 19 slots: **14 D, 5 P, 0 N** (73.7% dropped). Combined with the
first sample: **27 of 34 dropped (79.4%; Wilson 95% ~63–90%), 6 P, 1 N.**

| Sample | n slots | D (dropped) | P (pronoun) | N (noun repeated) |
|---|---|---|---|---|
| first 40 verses | 15 | 13 | 1 | 1 |
| second 40 verses | 19 | 14 | 5 | 0 |
| **combined** | **34** | **27 (79.4%)** | 6 | 1 |

The extra sample surfaced something the first did not: most of the supplied pronouns
(4 of the 5 new P slots) follow a clause whose subject is a head-final nominalized or
relative-clause NP, i.e. a topic-like subject — `吃的人是为主吃的，因**他**感谢神` (Rom
14:6), `凡从神生的，就不犯罪…**他**也不能犯罪，因为**他**是由神生的` (1 John 3:9, two P),
and `**他**必提醒你们` after `他在主里面，是我所亲爱…的儿子` (1 Cor 4:17). The fifth, `他怎样显现记在
下面` (John 21:1), is a narrative aside. Plain coordinate narrative continuation
(`看见，走后，随即忘了他的相貌如何` Jas 1:24; `耶稣拉着瞎子的手，领他到村外…问他说` Mark 8:23)
stayed dropped. One counterexample inside the pattern: Rom 14:6's second pair
(`不吃的人是为主不吃的，也感谢神`) dropped it. Five slots was a hypothesis, and it was
then tested (below).

**Targeted test of the nominalized-subject hypothesis (2026-12-18).** Population: NT
verses with a nominative `ὁ`+participle subject and at least one later finite 3rd-person
indicative verb (226 verses); 30 drawn at random (seed 20261222) and read in CUVS. Eleven
same-subject continuation slots after such a subject: **9 dropped, 2 supplied** (82%) —
plain narrative `放猪的看见这事就逃跑了，去告诉城里和乡下的人` (Luke 8:34), `凡听见的人都惊奇，说`
(Acts 9:21), `人若批评弟兄，论断弟兄，就是批评律法，论断律法` (Jas 4:11, two), `人听了道…被…挤住了，
便结不出成熟的子粒来` (Luke 8:14, two); supplied: `它被摔在地上` (Rev 12:9), `他审判，争战`
(Rev 19:11, first verb). So on its own this sample does **not** show a strong `他` effect:
82% dropped is close to the 90% (26/29) for all other slots. Pooling it with the five
original nominalized/relative slots gives 10 dropped / 6 supplied (62.5%) against 26 / 3
(90%) elsewhere — a difference that is suggestive but partly circular, since the
hypothesis was formed from those five slots. **Verdict: not established.** Treat
explicit `他` after a nominalized or relative subject as possible, especially in
Pauline/Johannine argument prose (Rom 14:6, 1 John 3:9), not as a rule.

**Comparison with zht.** The zht figure was ~94% (33/35); combined zhs is 79.4% (27/34).
The 95% intervals (~63–90% vs. roughly 81–99%) overlap only slightly, so the zhs rate
may genuinely be somewhat lower, but both samples are small, one reader classified
both, and the zhs reading counts slots within a verse by Greek subject identity (which
admits participle-to-finite pairs and relative-clause subjects the zht method may have
treated differently). Treat **roughly 80–95% pronoun-drop for same-subject continuation**
as the working range (possibly lower after a nominalized/relative subject — a pattern
the targeted test did not establish) and the introduction/re-establishment case as reliably near-100% explicit. Still one
reader and no full-corpus count: clause-boundary classification needs reading judgment
that doesn't reduce to a token filter. (The zht note that the retracted 76% figure
probably mixed introduction and continuation populations still stands as a likely
explanation of that older number.)

---

## LOCATIVE POSTPOSITIONS (里/上/中/内) **[zhs]**

Mandarin places location words *after* the noun they modify (postpositional), unlike
Greek's prepositions. Confirmed throughout every sample: Acts 21:35 `ἐπὶ τοὺς ἀναβαθμούς`
("to the steps") → CUVS `到了台阶上`; Mark 1:5 `ἐν τῷ Ἰορδάνῃ ποταμῷ` → `在约旦
河里`. **Orthography:** Simplified uses `里` for both zht `裏` and `裡` (see "Script and edition
facts" above). Each locative
has its own dominant sense (containment `里`, surface `上`, "amid/among" `中`) —
not interchangeable defaults, though this rebuild did not have the volume to re-derive
precise preposition-pairing rates without alignment data.

---

## CLASSIFIERS / MEASURE WORDS **[zhs]**

Greek has no classifier system at all, so every Mandarin numeral+classifier+noun
sequence is one Greek numeral/quantifier word rendered as three Chinese words, with the
classifier secondary to the counted noun, sharing its record. Confirmed in the original
sample: Matt 1:21 `υἱὸν` ("a son") → CUVS `一个儿子` (`个` secondary); Matt 2:6
`ἡγούμενος` ("ruler") → CUVS `一位君王` (`位` secondary, selected for a person of
status — the classifier choice itself carries no independent translatable content, but
its *selection* is noun-class-sensitive).

---

## TEMPORAL 的时候 **[zhs]**

A temporal preposition phrase (ἐν/ἐπί/ἐφ᾽) is regularly rendered as `...的时候` ("the
time when..."), with both `的` and `时候` secondary to the governing preposition.
Example: Matt 1:11 `ἐπὶ τῆς μετοικεσίας Βαβυλῶνος` ("at the deportation of Babylon") →
CUVS `百姓被迁到巴比伦的时候` (note: this example also shows a genuine `被`-marked
passive — `被迁到`, "were moved to" — inside the same clause, a useful reminder that
`被` does occur, just not as the default). Example: Matt 6:29 `ἐν πάσῃ τῇ δόξῃ αὐτοῦ`
("in all his glory") → CUVS `所罗门极荣华的时候` (Matt 6:29; the zht quote `他极荣华的时候` was a mis-excerpt — CUVS reads `所罗门极荣华的时候`, no `他`).

---

## Open questions for the next review pass

Corpus counts below were re-run on CUVS/BOCCB2023S (2026-12-18); hand-read samples and
manual reviews were not.

- **Pro-drop — re-sampled for zhs, two 40-verse samples.** Combined 27 of 34
  same-subject continuation slots dropped (79.4%, Wilson ~63–90%) against zht's 33 of 35
  (~94%); the zhs rate may be somewhat lower, possibly driven by explicit `他` after
  nominalized/relative subjects (5 slots; a targeted 11-slot test found 9 dropped, 2
  supplied — not established). Working range ~80–95%. Introduction/
  re-establishment slots were explicit in every sampled case. Open: a larger
  targeted sample, if the pattern matters for the prompt.
- **Reflexive `自己` — re-run, agrees with zht.** Genuine reflexive 27.0% / 20.9%, plain
  αὐτός 5.5% / 5.5%, baseline 2.4% / 3.3%; net substitution for plain αὐτός ~3.1% /
  ~2.2%. Open: the reciprocal-vs-plain-pronoun split of the non-`自己` majority is still
  zht's 20-verse hand-read; the Mark 6:22 illustration was replaced (Matt 9:21).
- **Articles — re-run, agrees with zht.** Upper bound 19.9% / 16.8%, minus
  demonstratives 11.7% / 8.5%, idiom-corrected ~3.7% (CUVS) / ~0.1% (BOCCB2023S). The
  near-zero BOCCB2023S result again flags the correction method's assumptions
  (demonstratives ~100%; uniform idiomatic base rate), not a true rate of zero.
- **Passive voice — re-run on a larger population, hand-resampled for both editions.**
  3,014 passive tokens / 2,374 verses (zht used 2,012 / 1,662 and the filter couldn't be
  reproduced): `被` 13.3% / 15.8%, `为...所` 0.2% / 0% (all hits read manually); receive-construction ~12%
  (8–15%) CUVS and ~13% (9–17%) BOCCB2023S; unmarked ~74% (71–78%) and ~71% (67–74%)
  after a 35-verse-per-pool resample in each edition. Open: none beyond the document-wide limits (one reader, no native review).
- **BA-construction — re-run and hand-read.** Standalone counts (CUVS 345 `将` / 562
  `把`; BOCCB2023S 311 / 762) and the BOCCB2023S `将`+`被` future-passive pattern (32 of
  311, 10.3%) reproduce zht. The non-disposal read found `将` is the future auxiliary in
  42 of 345 CUVS instances (12%; 21 are `将到`) and ~155 of 311 BOCCB2023S instances
  (~50%), while `把` was clean in both. The zht ~1–2% tail does not carry over (zht's
  tokenizer fused these forms). Open: the BOCCB2023S ~155 is an approximate hand-count
  of follower tokens in context, not a verse-by-verse Greek check.
- **Example verse attribution — checked.** Every Chinese quote with a cited verse was
  searched at that verse in CUVS/BOCCB2023S and every adjacent Greek quote matched in
  SBLGNT; about a dozen inherited zht miscitations were corrected (see Methodology).
  Two zht illustrations that could not be placed anywhere (`永生的道`/`圣洁的恩典`, Mark 6:22
  `她父亲`) were replaced with verified examples; 1 Cor 8:3 was demoted to a non-example.
  Not checked: that each example is the best illustration of its claim, and
  glosses/translations in the English parentheticals.
- **Single-reader limitation.** Every hand-classified count (pro-drop, `将`/`把`
  non-disposal, `受`/`蒙`/`得` resamples, `为...所` hits) is one reader's judgment, and
  that reader is the same model family that drafted the doc, so shared blind spots are
  possible. A blind second reader was considered and set aside as out of scope here.
- **Native-speaker/Mandarin-linguist review** — no native-speaker review has happened
  for any finding in this document, and none is available in this setting. The doc
  should be treated as a draft until a Mandarin-literate reviewer has checked at least
  the pro-drop, `将`/`把`, `为`-passive and `受`/`蒙`/`得` calls.
