# Alignment Principles — Nepali (nep), Old Testament

Guidelines for aligning the Nepali Unlocked Literal Bible (NEPULB) and the Biblica Open
Nepali Contemporary Version (ONCV) against the Hebrew Bible (WLCM).

These are **guidelines, not rules**. Each section gives the usual choice, for consistency.
"Also defensible" marks another choice that is not an error. Anything not covered follows
the base OT guidelines (`alignment-principles-ot.md`). General Nepali behaviour comes from
`alignment-principles-nt.nep.md`.

**Draft.** Written from the Nepali NT work and knowledge of Hebrew, then checked against
both editions joined to WLCM verse by verse. Not reviewed by a native Nepali speaker, and
none is available. The prompt is `refine/prompt/ot/nep.py`.

*Evidence:* notes below give verse-level counts and verses read. Counts match word shapes in
a verse, not aligned words, so they are rough.

## The two editions

They are independent in the OT: across 4,000 shared verses the average word-sequence
similarity is 0.38, and only 17 verses are identical.

| | NEPULB | ONCV |
|---|---|---|
| יהוה | परमप्रभु | याहवेह |
| אֲדֹנָי יהוה | परमप्रभु परमेश्‍वर | प्रभु याहवेह |
| יהוה צְבָאוֹת | सर्वशक्तिमान् परमप्रभु, also सेनाहरूका परमप्रभु | सेनाहरूका याहवेह |
| נְאֻם יהוה | यो परमप्रभुको घोषणा हो | याहवेह घोषणा गर्नुहुन्छ |
| הִנֵּה → हेर | often (56% of verses) | less often (24%) |
| אִם → यदि | seldom (11%) | often (37%) |
| כִּי → किनभने / किनकि | more (52%) | less (38%) |

---

## Core approach

- **Direction:** translation → source.
- **Generous, in both directions.** Extra Nepali words that grammar requires are secondary.
  A Hebrew token whose meaning is carried by a rewording belongs in that group record, even
  if no Nepali word matches it literally. NEQ is for a token that nothing in the Nepali
  carries.
- **One record per token.** A Hebrew or Nepali token appears in only one record. Where
  Nepali repeats a word that Hebrew says once, one record holds both occurrences.

---

## Word parts and fused words

The two languages cut words differently. WLCM splits off the conjunction, prefixed
prepositions, the article and pronominal suffixes. Nepali attaches case endings and
negation to the word. So several Hebrew tokens often share one Nepali token.

- One Nepali word carrying several Hebrew tokens: one record. Tokens with their own meaning
  or morpheme in it are primary; the article is secondary.
- Where the Nepali has separate words, split.

| Hebrew | Nepali | Records |
|---|---|---|
| בְּ רֵאשִׁית | आदिमा | one: both primary |
| אֶל אֶרֶץ הַ מֹּרִיָּה | मोरीयाहको देशमा | אֶל + אֶרֶץ → देशमा; הַ secondary with מֹּרִיָּה → मोरीयाहको |
| בִּנְ ךָ | तेरो छोरो | split: בִּנְ → छोरो, ךָ → तेरो |

---

## Article

Nepali has no article, so הַ is usually **secondary** in its noun's record. It is not NEQ.

- Rendered by a demonstrative (यो, त्यो, ती, त्यस) with **no Hebrew demonstrative** present:
  primary (ती स्‍त्री, त्यस देशका). *Evidence:* about one in eight article + common noun
  pairs checked.
- With a Hebrew demonstrative (הַיּוֹם הַהוּא → त्यही दिन): त्यही is primary to הוּא; both
  articles are secondary.
- **הַיּוֹם** "today" → आज: article and noun in one record, both primary.
- Before a participle rendered with जो / जसले: primary to जो.
- Vocative article with हे: secondary with the noun.
- Supplied एक / एउटा "a": secondary to the noun; primary to אֶחָד.
- Classifiers जना / वटा: secondary to the number or noun.

---

## Direct object marker אֵת

NEQ, as in the base guidelines, even when the object takes -लाई.

**אֵת "with"** is a different word (a preposition in WLCM): it is not NEQ, but goes to
-सँग, -सित, विरुद्ध like any preposition.

---

## Prepositions

- Expressed by a fused ending (-मा, -लाई, -बाट, -सँग, -द्वारा, -को, -भन्दा): one record with the
  noun, both primary.
- A separate postposition or कहाँ, निम्ति, लागि, अगि, पछि, माथि, मुनि, सामु, बीचमा, कारण,
  खातिर, सम्म, जस्तै, झैँ: primary to the Hebrew preposition.
- A postposition with no Hebrew preposition behind it is secondary to the noun.
- **Compound prepositions** rendered as one word (לִפְנֵי → सामु, अगि; מִפְּנֵי → -को कारणले;
  בְּיַד → -द्वारा): all Hebrew parts in one record.
- **Body part kept** (בְּעֵינֵי → -को दृष्‍टिमा; בְּיַד → हातमा): split as usual. Where the whole
  phrase becomes something else (וַיִּיטַב בְּעֵינָיו → सन्तुष्‍ट भए), use one group record.
- **Comparison:** מִן → -भन्दा, fused on the standard. ज्यादै, पनि, बढी with no Hebrew word are
  secondary to the adjective.
- **עַד** → -सम्म, नआएसम्म, -न्जेल: primary, with the verb if fused.

---

## Construct chains

Nepali puts the genitive ending on the **dependent** noun, the second one in Hebrew
(दाऊदको घर). English puts "of" with the first. Here nothing extra is needed: -को is part of
the dependent noun's token, and each noun takes its own record.

- Name chains and compound-like pairs without -को: one record per noun.
- A chain turned into adjective + noun (שִׂפְתֵי חֲלָקוֹת "lips of smoothness" → चाप्लुसी ओठ):
  the adjective word goes to the second noun.
- A chain turned into a -ने phrase (תּוֹכַחַת חַיִּים "reproof of life" → जीवन दिने हप्की): each
  noun keeps its word; दिने is secondary to the second noun.
- A chain rendered as one Nepali word (होमबलि, आकाशमण्डल): one record.
- **Age:** בֶּן מְאַת שָׁנָה → सय वर्षका: number (מְאַת) → सय; בֶּן and שָׁנָה → वर्षका.

---

## Pronominal suffixes

Suffixes have their own tokens. Possessive suffixes are usually rendered, often by आफ्नो.
*Evidence:* in verses with one noun suffix, no pronoun of any kind appears in 5–7%, and
आफ्नो appears in 17% (NEPULB) and 23% (ONCV).

- Rendered by a pronoun (तेरो, उसको, आफ्नो, मलाई): primary.
- Fused with a preposition into one word (मसँग, तिनमा): one record, both primary.
- Not rendered as a separate word: secondary with its host (the noun or verb).
- Rendered by a name: the name is primary to the suffix.
- Honorific and plural forms (उहाँको, तपाईंहरूलाई): align normally.

Two kinds of suffix token are not pronouns:

- **Directional ה** (אַרְצָה "to the ground"): with -तिर, -मा, -पट्टि on the noun's word, one
  record, both primary; otherwise secondary with the noun.
- **Added nun or he** with no meaning of its own (יִרְגָּזוּן): secondary with the verb.

---

## "All", "each", "one another"

- **כֹּל** → सबै, सारा, सम्पूर्ण, हरेक, प्रत्येक, कुनै: primary. In कुनै पनि, पनि is secondary.
- כָּל הַיּוֹם → दिनभरि: one record. सधैँ for the whole phrase: one record.
- כֹּל with no Nepali word: secondary with its noun.
- **אִישׁ** "each" → हरेक, हरेक मानिस: primary. In आ-आफ्नो घर (אִישׁ לְבֵיתוֹ), आ-आफ्नो takes
  אִישׁ and the suffix.
- **אִישׁ אֶל אָחִיו** and similar → एक-अर्का, आपसमा: one idiom record. Rendered word by word
  (हरेकले आफ्नो छिमेकीलाई): align word by word.

---

## Pronouns and question words

- Independent pronouns (אֲנִי, אַתָּה, הוּא): primary to the Nepali pronoun.
- A pronoun serving only as the link in a "X is Y" clause, with no Nepali pronoun for it:
  primary to हो / छ.
- Demonstratives → यो, यी, यिनै, त्यो: primary. A supplied कुरा is secondary.
- Question words (מַה, מִי, לָמָּה, אֵיךְ) → के, को / कसले, किन, कसरी: primary. Exclaiming מַה
  → कति: primary. A closing र or पो is secondary.
- **הוֹי / אוֹי** → धिक्कार, हाय, हे: primary. A supplied तिनीहरूलाई or जो is secondary to the
  participle that follows.

---

## Waw

- र, अनि, तर, तब, त्यसपछि, त्यसैले: primary to waw.
- No connector: NEQ. This is the usual case at the start of a narrative verse.
- Carried by a converb (-एर, -ई) joining two verbs: waw is secondary in the record of the
  -एर verb.
- Turned into जब / पछि: secondary with the verb that clause contains.

*Evidence:* of 6,550 verses opening with a wayyiqtol, no connector opens the Nepali in 67%
(NEPULB) and 61% (ONCV).

---

## Verbs

As in the NT guidelines unless noted.

- Verb + copula: lexical word primary, copula secondary.
- Light verbs (विश्वास गर्-): both primary.
- Subject pronoun: secondary when only the verb marks person; primary to an independent
  Hebrew pronoun. A supplied name as subject is secondary to the verb.
- **Stems:** Piel, Hiphil and Hitpael usually come out as ordinary Nepali verbs. Causative
  words (-लगाउ, noun or adjective + बनाउ / तुल्याउ / पार्) all go with the one Hebrew verb
  (हँसिलो बनाउँछ). पिता बने for הוֹלִיד: both primary. आफूलाई expressing a Hitpael is
  secondary.
- **Commands** (जा, गर्‌, गर्नुहोस्, नमान्‍नू): the mood is in the verb ending.
- **"Let me / may he"** (cohortative, jussive: -औँ, -ऊन्, -ओस्): verb primary. Supplied
  -न दिनुहोस् or भन्‍ने मेरो चाहना is secondary to it.
- **Helper verbs** rendered as adverbs (יָסַף, שׁוּב "again" → फेरि; מִהֵר "hurry" → तुरुन्तै):
  the adverb is primary to that verb.

### Infinitive construct

- לְ + infinitive → -न / -नलाई / -नको निम्ति / -न भनी: לְ and the infinitive in one record,
  both primary. निम्ति / लागि / भनी goes to לְ. This is the usual rendering (about 80%).
- בְּ or כְּ + infinitive → जब …, -दा, -एपछि: the marker is primary to the preposition; one
  word means one record.
- **לֵאמֹר** → भनी, भनेर, भन्दै, or यसो / यस्तो with the speech verb: both parts primary to
  those words. Unrendered: join the speech verb as secondary. *Also defensible:* NEQ.
  *Evidence:* no such word in 37% (NEPULB) and 56% (ONCV) of 821 verses.

### Infinitive absolute

- An added word (निश्चय नै, अवश्य, साँच्चै, कदापि, पूर्ण रूपमा, अति नै): primary to the
  infinitive absolute.
- Emphasis fused in the verb (मारिनैपर्छ): one record, both primary.
- Adverbial "kept on …ing" (गर्दै, लगातार): primary to the infinitive absolute.
- Nothing shows it: secondary in the finite verb's record.

*Evidence:* an emphatic word appears in 41% (NEPULB) and 31% (ONCV) of 367 verses with an
infinitive absolute beside its verb.

### Passives (Niphal, Pual, Hophal, passive participle)

Neither edition has one default. Align what the Nepali did:

| Nepali | Example | Records |
|---|---|---|
| -इ- passive | सुम्पिइएको छ, लिइनेछ | verb primary; auxiliary secondary |
| noun + हु- / गरि- / पर्- / पा- | खतना भयो, खतना गरियो | both primary |
| adjective or noun + copula | स्थापित छ | adjective primary; copula secondary |
| ordinary intransitive verb | जन्मिए | verb primary |
| recast as active | अखमिरी रोटी खानुपर्छ, तिमीहरूले ती खानुहुँदैन | verb primary; a supplied "you" or "they" secondary to the verb |
| recast with God as the actor (reflexive Niphal) | आफैलाई प्रकट गर्नुभएको छ | verb words primary; आफैलाई secondary |

- The Hebrew subject goes to its own noun, even where the Nepali makes it the object.
- A supplied name or agent is secondary to the verb.
- A passive turned into a noun (פְּקֻדֵי הֶם → तिनीहरूको … संख्या): the noun is primary to
  the participle.

### Participles

| Hebrew use | Nepali | Records |
|---|---|---|
| with article, describing or naming | जो / जसले clause | article primary to जो; verb primary |
| with article, describing or naming | -ने / -एको form (बोल्ने ओठहरू) | verb primary; article secondary |
| in praise lines (הַמְשַׁלֵּחַ "who sends") | ordinary verb with उहाँले | article secondary with the verb; उहाँले secondary |
| construct, "doers of" | असल गर्ने, प्रेम गर्नेहरू | all words of the verb form primary; its object keeps its own record |
| used as a noun | शत्रु, सल्लाहकार | one word, primary |
| "whoever does" in law | यदि कसैले … मार्‍यो भने | verb primary; यदि, कसैले, भने secondary |
| predicate | आउँदै छ, राख्छु | verb primary; छ secondary |
| with הָיָה | separate थियो | one record each, both primary |
| with הָיָה | one Nepali verb (जागा रहन्छु) | both Hebrew words in one record |

A suffix on a participle follows its Nepali word: मलाई घृणा गर्नेहरू (मलाई primary to the
suffix), or मेरा शत्रुहरू (मेरा primary to the suffix).

*Evidence:* verses read in both editions for each stem and each use. No counts: word shapes
do not separate these reliably.

---

## "Be", "there is", "have"

- Verbless clause with a supplied हो / छ: NEQ.
- הָיָה: primary where a Nepali verb renders it (साँझ पर्‍यो, बिहान भयो).
- **וַיְהִי** only opening a time clause, with no verb for it: NEQ; its waw takes तब or अनि
  if present.
- **יֵשׁ** → छ, हुन्छ, or कुनै "some" (कुनै बाटो): primary.
- **אֵין** → छैन, हुँदैन: primary. कोही / कुनै … पनि around it is secondary. Fused into an
  adjective (אֵין לֵב → विवेकहीन): one record.
- **Possession with לְ:** the possessor takes -को, -को निम्ति or -लाई; לְ joins that word.
  छ / हुन्छ goes to הָיָה or יֵשׁ, otherwise NEQ. The whole idea is often another verb
  (לֹא יִהְיֶה לְךָ אֱלֹהִים → तैँले देवता नमान्‍नू): the Nepali verb takes לֹא and יִהְיֶה.
- **הָיָה לְ "become"** → बन्-, हु-: verb primary to הָיָה; לְ secondary with its noun.

---

## Relative אֲשֶׁר

Usually absorbed into a participle phrase.

- जो, जुन, जहाँ, जे, जस-: primary.
- Absorbed into a -ने or -एको phrase (तैँले माया गर्ने): secondary with that verb.
- A resuming त्यो, or a resumptive suffix or adverb (שָׁם) with its own Nepali word: aligned
  to its own Hebrew token.
- **כַּאֲשֶׁר** → -जस्तै, -झैँ, बमोजिम: both parts in one record with that word.

*Evidence:* of 3,623 verses with one אֲשֶׁר, a relative word appears in about 30%; most of
the rest have a -ने or -एको form.

---

## כִּי and other particles

- **כִּי:** किनभने, किनकि, -हुनाले "for"; भनी, भन्‍ने, कि "that" (often after the clause); जब
  "when"; भने "if"; तर "but"; निश्‍चय नै "surely". Primary where a word shows it, otherwise
  NEQ.
- **אִם** → यदि … भने (यदि primary, भने secondary), or भने alone. In a question's second
  half → वा, कि, अथवा.
- **כִּי אִם** → बरु, तर, मात्र: one record. Where the two keep separate senses, split.
- **לָכֵן** → यसकारण, त्यसकारण: primary.
- **פֶּן** → नत्र, नत्रता: primary. Recast as a negative purpose or warning (नभन्‍नुहोस्,
  नहोस् भनी): join that verb's record.
- **אַךְ, רַק** → मात्र, केवल, तर, निश्‍चय नै: primary. **גַּם** → पनि, समेत: primary.
  **עוֹד** → अझ, फेरि, अब: primary. **מְאֹד** → धेरै, अति, ज्यादै: primary.
- **הִנֵּה** → हेर, हेर्: primary; unrendered: NEQ. With a suffix: म यहाँ छु (यहाँ → הִנֵּה,
  म → suffix); before a participle, usually only the suffix shows (म … दिँदै छु).
- **נָא** → कृपया, कृपागरी, म बिन्ती गर्छु: primary. Otherwise secondary with the verb.
- **Interrogative הֲ** → के: primary. With only a closing र or त, those words and הֲ join
  the verb record. A closing र after के is secondary to the verb. הֲלֹא keeps its negative.
  *Evidence:* के appears in under half of verses with הֲ.
- **נְאֻם:** घोषणा and its हो / गर्नुहुन्छ go to נְאֻם; यो is secondary.
- **नै, त, चाहिँ:** as in the NT.

## Oaths

- Formula (חַי יְהוָה → जस्तो परमप्रभु जीवित हुनुहुन्छ; जीवित याहवेहलाई साक्षी राखेर): supplied
  words such as साक्षी राखेर म भन्दछु are secondary to חַי.
- **אִם meaning "will not"** (אִם יוּמָת → मारिनेछैन): אִם joins the negated verb.
- **אִם לֹא meaning "surely will"** (אִם לֹא … אֶמְלוֹךְ → राज्य गर्नेछु): both join the
  affirmative verb as secondary, or take निश्चय नै as primary if present.
  *Also defensible:* NEQ.
- **"May God do so to me and more"** (כֹּה יַעֲשֶׂה … וְכֹה יוֹסִף) → a literal यसै … त्योभन्दा
  बढी गरून् aligns word by word; कठोर व्यवहार गरून् is one idiom record.

---

## Negation

- לֹא and אַל are often inside the verb (नमान्‍नू, गर्दैन): one record with the verb.
- Separate होइन, छैन, न: primary to the negator.
- A positive rewording (עַל פָּנָיַ … "except me"): the negator stays in the group record
  that carries the meaning.
- אַיִן, בְּלִי "without": बिना, -रहित, नभएको, अभावले: primary, with the noun if fused.
- **טֶרֶם** "before" → -नुअगि, -भन्दा पहिले: one record with the verb.

---

## Divine names, numbers, repetition

- **יהוה** → परमप्रभु / याहवेह: primary.
- אֲדֹנָי יהוה, יהוה צְבָאוֹת: one record per Hebrew word where the words pair up, in either
  order (प्रभु → אֲדֹנָי; सेनाहरूका or सर्वशक्तिमान् → צְבָאוֹת). The suffix in אֲדֹנָי is
  secondary with it. Where only one Nepali name appears, all are in one record.
- **שַׁדַּי** → सर्वशक्तिमान्: primary.
- **הַלְלוּ יָהּ** → परमप्रभुको प्रशंसा गर: प्रशंसा गर → הַלְלוּ, the name → יָהּ.
- Compound numbers written as one Nepali word: one record.
- Hebrew repetition kept in Nepali (पवित्र, पवित्र, पवित्र): one record each, in order.

## Speech formulas

- **כֹּה אָמַר** → यसो / यस्तो भन्‍नुहुन्छ: כֹּה → यसो / यस्तो, אָמַר → भन्‍नुहुन्छ.

**"Answered and said":**

- Both rendered (जवाफ दिए र भने; जवाफ दिएर भने): one record per verb.
- One rendered (जवाफ दिए): the other verb joins it as secondary.

---

## Poetry

Base OT §15 applies: each line aligns on its own. Nepali often fills out Hebrew's compact
lines.

- **Gapped word restated.** כֹּפֶר once, प्रायश्‍चित्त हुन्छ in both lines (Prov 21:18): one
  record with both occurrences, both primary. This follows the repeated-words practice;
  base §15 would make the second occurrence secondary.
- **Gapped negator.** Where a second Nepali verb is also negated inside the word, that word
  simply goes to its own verb. Two separate negative words for one לֹא share its record.
- **Pair merged.** Two Hebrew synonyms or prepositions covered by one Nepali word or ending
  share the record. A preposition shown only on the second noun leaves the first one
  secondary with its noun.
- **Verbless line given a verb** (मेरो सहायता याहवेहबाट आउँछ): आउँछ is secondary to the
  predicate (here, the "from" phrase). A bare हो / छ stays NEQ.
- **Supplied in a later line:** pronouns (तपाईं, उहाँ), हे before a vocative, and -जस्तो
  where Hebrew states an image without כְּ are secondary to their word.
- **Reordered lines.** Follow the meaning, not the position. Discontinuous records are fine.
- **סֶלָה** → सेला: primary; unrendered: NEQ.

---

## Idioms

No Nepali-specific guidance: base OT §14.

---

## Aramaic (Daniel, Ezra)

The same guidance applies. Two differences:

- The article is a **suffix** א: treat it like הַ.
- **דִּי** has several jobs. Genitive (דִּי פַרְזֶל → फलामका): one record with the noun, both
  primary. Relative: as אֲשֶׁר. Purpose or content (ताकि, कि): primary.

---

## Still open

- Converbs: how well "waw secondary with the -एर verb" works in trial alignments.
