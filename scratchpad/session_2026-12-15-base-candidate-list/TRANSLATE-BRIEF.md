# Brief: in-language equivalents of base concepts, one language per agent

## Purpose
A database for an accessible-built-environment guidebook holds a registry of concepts (`base`) and, for each concept,
its forms in each in-scope language and jurisdiction. The project owner reads only English, so every form must be
traceable and honestly labelled. You supply, for ONE language, the forms of every concept in your input file.

## Binding rules
1. NO BACK-TRANSLATION. Derive each form from how the concept is actually named in your language's building,
   accessibility or disability-sector usage. Never translate English word-for-word when the profession says
   something else; never copy a form from another language's work; never go English -> X -> back to English to
   "check" it.
2. SOURCE OR LABEL. A form is `other_source` or `instrument` only if you OPENED a document in that language in this
   session (WebFetch, WebSearch result you read, or a file) and found the form used there. Then give the exact URL you
   opened and a locator (article, clause, section heading or page). NEVER invent, reconstruct or recall a URL or
   locator. Everything else is `model_seed` with empty source fields; mark it `[UNVERIFIED-TERMS]` in the notes column.
   Honest `model_seed` is acceptable; a false source is the worst failure available here.
3. NO EQUIVALENT is an answer. If the language has no established term, write `NO-EQUIVALENT` as the form and give a
   descriptive gloss in notes (a paraphrase, not a coined term). Do not coin terms.
4. EFFICIENT SOURCING. Per jurisdiction listed for your language, find two to four authoritative in-language public
   sources (the national accessibility regulation or standard, a ministry or agency guide, a disability-organisation
   glossary or guide, an official terminology database), open them, and harvest every concept they use; then name
   the rest as `model_seed`. If a publisher blocks you, try the Internet Archive form
   `https://web.archive.org/web/<timestamp>if_/<original URL>`; if that also fails, say so in your reply. Paywalled
   standards (DIN, NF, UNI, JIS, KS, GB, SS and similar): use only what a public page actually shows.
5. JURISDICTIONS. Your language is used in the in-scope jurisdictions listed in your assignment. Give one form for
   the language and list the jurisdictions in which it is used. Where a jurisdiction uses a different word
   (for example Canadian vs European French, Swiss vs German German, Traditional vs Simplified Chinese terms of art),
   add a separate line for that jurisdiction with `usage_type` = regional_variant.
6. MULTIPLE FORMS. Give the established form first. A second line may carry a recognised synonym
   (alias_type SYNONYM). Do not pad with weak variants.
7. CONCEPTS ARE NAMES ONLY. Provisions are noun phrases naming a provision; translate them as phrases a
   practitioner would use. Do not add values, thresholds, standards numbers or advice.
8. Keep proper nouns, product names and acronyms as used in the language (for example Auracast, Changing Places),
   with `usage_type` product_name.
9. Write the form in the language's own script (Japanese, Korean, Chinese as native text). Chinese: say in notes
   whether the form is Simplified (CN, SG) or Traditional (TW).

## Output (plain text, pipe-separated, one form per line; no markdown) to the path you were given
Header line first: `# <LANG> | translator: model | date: 2026-12-15`
```
concept_en | type | jurisdictions | form | alias_type | usage_type | attestation | source_url | locator | notes
```
- concept_en: copy exactly from your input file
- type: copy from your input file (element, parameter, provision, method, space, existing)
- jurisdictions: comma-separated codes from your assignment
- alias_type: TRANSLATION for the principal form, SYNONYM for another
- usage_type: code_term (the word a code, standard or regulation uses), colloquial, outdated_or_disfavoured,
  product_name, regional_variant
- attestation: other_source, instrument, or model_seed
- source_url, locator: empty unless rule 2 is met
- notes: `[UNVERIFIED-TERMS]` for every model_seed line; anything else limiting reliance

Cover every line of the input. Write nothing else in the repository. Reply with at most 150 words: lines written,
how many lines carry a retrieved source, which sources you opened, what blocked you.

## Working method (added)
- Write the output file in several appends of about 60 lines so that partial work survives; the header line comes first.
- Budget: open at most about ten source documents in total; harvest each for many concepts at once. Do not spend a fetch on one concept.
- The input file's third column, `in_base_now`, holds a term id where the concept already exists in the registry; still give the form (the file has already left out concepts whose language coverage exists).
- English-language task (only if your assignment says English): the registry's canonical English is the form in your input. Write ONLY lines where English in a listed jurisdiction differs from that canonical form (for example lift / elevator, kerb / curb, WC / washroom / restroom, storey / story, grab rail / grab bar, dropped kerb / curb cut), as `regional_variant` lines with that jurisdiction code; write nothing for concepts that do not differ. Ground the variant in that jurisdiction's national accessibility standard, building code or agency guide as above.
