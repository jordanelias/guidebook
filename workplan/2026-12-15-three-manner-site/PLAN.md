# The three-manner site: investigation and plan

Status: a plan, 2026-12-15. Builds nothing. Written against the owner's entries "Owner statements 2026-12-15 (eighth)" and
"Owner answers 2026-12-15 (eighth, reply)" in `references/project-standards.md`. Every figure below was measured on
2026-12-15 at schema version 176; the commands are in the appendix. Re-run them rather than trusting the figures.

## 1. Verdict

**The direction can be built, but not yet and not as the recorder's notes describe it.** Three things are missing first:
- No item exists as a database row. The thing every manner sorts has no home.
- No live determination exists.
- No page renderer exists.

Once those exist, the smallest shape needs **no new table at all for manner (a)**, **two small vocabulary tables plus
typed figure circumstances for manner (b)**, which the owner ruled on 2026-08-27 and OD-49 already prescribes, and
**one vocabulary plus one warranted link for manner (c)**. Every item's place in a manner, and its neighbours, is then
derived from facts recorded at the finest grain the evidence speaks to. No item-level membership list is kept by hand.

| Object | Holds | What reads it |
|---|---|---|
| item = an existing `terms` row for a building element (e.g. `ramp`), linked to its parameters and provisions by the existing `term_relations` kinds `element has parameter` / `element has provision`, each with a source | what each page is about, and which measurements and provisions it gathers | all three directories; the item page |
| category = `terms.domain`, cleaned (or derived from the item's parameters, if OD-169 says an item may sit in several) | manner (a) | directory (a); the code letter (when ruled) |
| `base_building_types`, `base_room_types`: each row points at a term, has a parent within its own level and a source phrase (ruling of 2026-08-27, "5 is three"; OD-49) | the vocabulary of manner (b) | the figure circumstances; directory (b) |
| a figure's building use (one column) and its rooms (a link table, because one clause can name several), set at judgment from the source's own `setting` words | where a figure holds | determination branches (OD-49); directory (b) membership, derived |
| a project-phase vocabulary and a parameter-or-provision-by-phase link, each link carrying either a source locator or a named adjudicator and reason | manner (c) | directory (c) membership, derived |
| the renderer's own filter and sort code | the four settings | the reader |

`base_elements` (the third level ruled on 2026-08-27) is **not** built: the item term already is the element, and OD-49
(b2) builds an element row "when a reader needs it". `rooms` is retired (§5, step 3).

## 2. What exists today

- **The site, physically: nothing.** No specification renderer exists (`scripts/generate/` holds only the owner's
  review-page builder, the context map and a hook). The ramp and corridor pages in
  `workplan/2026-10-30-ramp-spec-pages/reference-pages/` are static design references from a deleted generator. They are
  not the site.
- **What is ruled about how it is built:**
  - "the entire pipeline is dynamic rendering on site" and "do not rely on artifacts for rendering the site"
    (ledger, the `ren_items` withdrawal entry, quoting migration 046).
  - "i want it to be coming from database directly in ideal world" (2026-10-30).
  - "the filters have to precede the information" (2026-10-30).
  - The static build was deleted on 2026-10-14.
  - OD-12, a delegated resolution: page text is assembled from templates, and the render table is a build product kept
    outside the database.
- **Not settled:**
  - OD-104 (i), whether a page built from the database on request is allowed, still reads REFERRED BACK. His new
    "website is dynamically coded to filter and sort" (OD-167) reads as answering it yes [reading, unratified].
  - Hosting and deployment have no owner words at all.
  - `governance/pipeline-contract.yaml`'s render stage has no check (`register-invariants`: `check: null`).
- **Manner (a), category:**
  - No column holds an item's category. `terms.domain` has no CHECK, and its values mix three things: topic areas
    (circulation, wayfinding), a room ("bathroom", on *grab bar* and *accessible bathroom*), a typology ("housing"), and
    non-specification classes (medical, methodology, economics, functional_axis).
  - The active parameters fall under five domains, plus one with none.
  - `term_relations`, which would link an item to its parameters, holds 0 rows. Its writer (`db.py add-term-relation`)
    therefore has never been proven by a real batch.
  - The term `ramp` exists and is not a parameter: it is the natural item.
- **Manner (b), typology and room:**
  - `rooms` holds 17 rows, loaded on 2026-08-02 by a session. They have no source, no term pointer and no building type,
    and nothing reads them or writes to them in `scripts/`. Their names include "Accessible WC" and both "Corridor and
    Circulation" and "Hallway and Circulation".
  - No building-type table exists. One was created on speculation in migration 042 and dropped the next day by 043:
    "Add either when there is data that cannot be expressed without it."
  - The evidence that manner (b) needs already exists as text. Most live figures carry the source's own `setting` words,
    for example "corridors and passageways, buildings other than dwellings", "hall and kitchen of a dwelling",
    "door openings in a dwelling suite", "classrooms for deaf and hard-of-hearing students".
  - Those settings show that values differ by building use and by room.
- **Manner (c), project phase:**
  - Nothing is held. The only phase vocabulary in the repository is prior-version content, which is retired and must not
    be reused as a container (`CLAUDE.md` §7). Examples: `_archived/parts/88_to_90/part04`, `part06` and `part08` (SD, DD,
    CD, RFO; "Stage sequencing is non-negotiable"), and the Room page's "Design stage sequence" in
    `architecture/navigation-modes.md`.
- **The four settings:**
  - Reader type is stored nowhere. The glossary's **reader-lens** list is open (glossary §7 item 35).
  - Each disability-lens already has two levels in the database: identity by `base_taxonomy_identity.category`, ICF by
    `base_icf.parent_code`, access need by `access_needs.family`.
  - `base_taxonomy_identity.parent_code` is NULL on every row, so the nesting the recorder's reading 8 relies on does not
    exist in that column.
- **Determinations:** none are live. Every `specifications` row is retired; `v_best_practice` and
  `v_determination_provenance` return 0 rows.
- **Dependencies between items:**
  - Source-stated cross-parameter edges exist: `extraction_relations`, mostly `condition_on`, such as a slope that holds
    only given a run length.
  - The judged synthesis links (`connections` with `CROSS-PARAMETER`) hold 0 rows, and no code reads them.

## 3. Conflicts with the record (i)

1. **"(a) is already ruled" (eighth entry, reading 2) is wrong.**
   - The glossary marks **category** open, at §7 item 22. The 2026-11-17 words, ratified through OD-69 on 2026-11-19 and
     repeated on 2026-11-28, put the category over *parameters*. The 2026-12-07 example puts it over *items*.
   - `terms.domain` as the category is a reading, unratified (glossary **domain**: OWNER DECISION NEEDED).
2. **OD-165 ("item can belong multiple places") against the code scheme.**
   - The 2026-12-07 second and twelfth entries say each item in a category "has a number assigned to it" and that the
     number "is the item's position in its category".
   - An item in two categories therefore has two positions and two codes. The recorder's reading 1 of OD-165 extends
     "multiple places" to category ("he named no exception"); that is the over-reading pattern P4. This becomes OD-169.
3. **"(b) and (c) have no data" (reading 3) leaves out two rulings on (b):**
   - The 2026-08-27 ruling: `base_building` is three levels (building type, room type, construction element), "5 is
     three" tables, the levels do not nest, links across levels are junctions, and `base_room_types` comes from `rooms`.
   - OD-49 (delegated, confirmed): building use is a typed circumstance on the figure, shown as branches within one
     determination, never a key. The 2026-11-14 thirteenth set narrows it to building use and interior or exterior.
   - Together they answer "are typology and room one vocabulary or two" (two levels, many-to-many) and "is room a key"
     (no: a circumstance that branches; the reversal condition is the owner wanting it in the key).
4. **Reading 8 ("disability type" = `parent_code`) rests on an empty column.**
   - The owner's own pattern of 2026-10-30 fits better: "Filter the page by one of three lenses … then … pills pop up with
     the more specific case". It works on every lens, from columns that are already populated.
   - Identity's `category` includes `general`, which holds ALL, TALL, LPA and BAR. That is not a disability type, so the
     renderer must not present it as one.
5. **The four settings drop design scale.** On 2026-12-02 the owner named "universal versus population versus individual"
   as a page organiser. Nothing removes it; keep it rather than lose it silently.
6. **"phase" is an open word.** Glossary **phase** is OWNER DECISION NEEDED (§7 item 45) because the pipeline also uses
   it. Write **project-phase** (the hyphenated-relationship rule, 2026-12-07 eleventh).
7. **Reader-type "filtering" against two rulings.** The 2026-12-04 reading 3 says a reader role sets order and register,
   "never the values shown". T9 says lenses are never effaced. So reader type may sort and re-word but never hide.
8. **`rooms` is prior-version content.** Seeding `base_room_types` from it would break OR-17 (no model-coined names) and
   OD-49 (mint from instruments' phrases). It would also recreate a container ("Accessible WC") that predisposes findings
   (T10).

## 4. Hidden premises (ii), and what the record already answers

- **What is an item in data?**
  - Unanswered (glossary §7 item 7). Everything downstream depends on it.
  - The record leans to "a building element whose page gathers its parameters and provisions" (OR-14; "ramps are an item
    … under the circulation category"; the term `ramp`).
  - What his own word means is outside the OD-79 grant, so this becomes OD-168.
- **Where does membership live?**
  - At the grain the evidence speaks to, not at the item:
    - a figure holds in a room or a building use (the source says so);
    - a parameter is a decision made at a project-phase;
    - a parameter belongs to a category.
  - The item's places are the union over its parameters and figures. That gives multiple membership (OD-165) for free,
    and a membership is never written as a page container.
- **Who judges?**
  - Room and building use: judgment, reading the source's `setting` words and recording the clause as the warrant. A
    contextual choice needs the Opus-class floor (`CLAUDE.md` §6).
  - Category and the three vocabularies: an Opus-class adjudication for the owner's vetting (the eighth entry's ACTION;
    OD-69 "extended by data with a warrant").
  - Project-phase: a source where one states it; otherwise an Opus-class adjudication with its reason recorded. This
    applies by analogy "Use identity-need-ICF to propose links. I will correct it if need be later." (2026-12-14)
    [reading, unratified; logged for vetting, not asked].
- **Is phase a property of the item, the decision, or the reader's task?**
  - Of the decision, which is a parameter or provision: a ramp's footprint is fixed early and its handrail finish late.
  - The item therefore sits in several phases.
  - A phase shown on the page states who placed it there (a source or the adjudication). It is never "must be decided by"
    (T3: present, never prescribe).
- **Does the same provision take different values in different rooms?**
  - Yes. The settings show it for dwellings against public buildings.
  - That is OD-49's branch within one determination, not a new key.
  - A figure whose source names no room is not evidence that it holds nowhere. It places the item in no room.
- **Which phase names?**
  - His list ("schematic, design development, tender") is the North American and Commonwealth sequence. Other
    jurisdictions name their stages differently (for example, Germany's HOAI service phases). Choosing one list is an
    English-bias risk (T11).
  - The vocabulary is proposed by an Opus-class adjudication: one English list for the directory, with each
    jurisdiction's own stage names recorded as aliases from the published plans of work, and vetted by the owner.

## 5. Order of work, when it is taken up

**Gate before step 1:** one item page renders from the database (OD-12, OD-104) and at least one determination is live.
The directories index pages; with no pages there is nothing to index.

Each step is its own PR. Tooling PRs merge before the data PRs that use them (rule 10).

**Step 0: governance only, now, no code.**
- Record §3's findings as a ledger correction to the eighth entry's readings 2, 3 and 8, and add **project-phase** to the
  glossary.
- Verify: the agreement script of the glossary (`agree_check.py`) prints nothing.
- If omitted: the next session builds from "(a) is ruled" and "(b) has no data", and re-asks or overrides 2026-08-27 and
  OD-49.

**Step 1: data PR, manner (a). No tooling: the verbs exist.**
- Depends on OD-168 and OD-169.
- An Opus-class pass names the item terms and writes `element has parameter` and `element has provision` rows through
  `add-term-relation`, each with its source locator. It refiles the domains that name a room or a typology (`amend-term`).
- Sweep: none (no rename).
- Verify: a query listing every active parameter with no item. It must print the list, not 0 by vacuity, and it is the
  "unplaced" list the directory shows. `term_relations` gets its first rows, so its writer is proven on real data.
- If omitted: no item exists, and categories are typed into page code by hand.
- If OD-169 allows several categories, the item's categories are derived from its parameters' domains. Otherwise a link
  table is needed, which is a step-1a tooling PR.

**Step 2: read-only measurement on a scratch copy (OD-49 ACTION 3).**
- Count the figures whose `setting` names a building use or a room. Count the headlines that branching would empty
  (OR-2). Count the items that would be placed in no room.
- Shown to the owner before step 3.
- If omitted: the schema is built on speculation, which is the 042/043 failure.

**Step 3: tooling PR, manner (b).**
- Schema migration: `base_building_types` and `base_room_types`. Each row has a term pointer, a within-level parent and
  a source phrase plus locator.
- Add `building_type` on `source_value_extractions`, and a figure-by-room link table.
- One `db.py` verb per table, each refusing a row with no source.
- `rooms` is dropped: it has no reader, no writer and no source, and only the baseline migration inserts into it (§8,
  deletion needs evidence, not permission).
- Sweep (rule 4):
  - `sqlite_master`, `scripts/`, skills, `governance/check-registry.yaml`;
  - `governance/stage-map.yaml` and `governance/context-map.yaml` (both name `rooms`);
  - prose callers: `architecture/navigation-modes.md`, `architecture/page-templates.md`, `governance/conceptual-model.md`.
- Verify:
  - `migrate_db.py --rebuild`;
  - `run_checks.py --selftest`, then `--changed-from origin/main`;
  - the §4 UNWRITABLE derivation: the new link table is expected to be unwritable until step 4 mints a room. Show this,
    do not hide it;
  - one refused call per verb, shown in the PR.
  - These could fail on a polymorphic parent, on a list in one cell, or on a writer that accepts an unsourced name.
- If omitted: a figure written for dwellings is shown as if it held in every building, and rooms get typed into the page.

**Step 4: data PR, manner (b).**
- An Opus-class judgment pass over live figures:
  - mint building and room types from the instruments' own phrases, in their own language, with an English rendering
    reviewed per OD-30;
  - record each figure's circumstances with the clause as warrant;
  - run the antagonist pass (T13).
- Verify, all derived:
  - figures with `setting` text and no circumstance (unjudged);
  - types with no figure, which the writer should not have admitted;
  - the unplaced-item list.
- If omitted: directory (b) is empty, or filled by a model's guess.

**Step 5: tooling PR, manner (c).**
- A project-phase vocabulary (name, sequence, term pointer, the source plan of work).
- A parameter-or-provision-by-phase link that requires either a source locator or an adjudicator and reason.
- Leaner, if step 2's equivalent count shows sources state phases often: a new `term_relations` kind, with no new table.
  That route admits sourced links only, so choose it only if adjudicated phases are not wanted.
- Sweep and verification as in step 3.
- If omitted: phases are asserted with no warrant and read as the guidebook's prescription.

**Step 6: data PR, manner (c).** The phases and the links, from sources first and adjudicated second, every adjudicated
link marked as such for the owner's vetting.

**Step 7: tooling PR, the directories and settings, in the renderer. No new data tables.**
- Three directories: category to item, building type to room to item, project-phase to item.
- Neighbours under a manner are a query over shared membership, never stored.
- Dependencies are the source-stated cross-parameter `extraction_relations` edges, then the synthesis `connections`
  once they hold rows.
- Settings:
  - reader-lens orders and re-words only;
  - disability type, then the specific code, per lens, from the existing columns;
  - the manner is the reader's choice;
  - design scale is kept.
- Verify:
  - a test that every live item appears in each directory, or in that directory's "not yet placed" list (the two counts
    sum to the item count);
  - a test that a disability filter shows how many figures it set aside, and shows ALL-keyed rows always;
  - WCAG 2.2 AA tests named and dated, never self-certified.
- If omitted: an unplaced item silently disappears; a filter hides another group's evidence.

**Step 8 (may never be needed): per-manner discussion prose.**
- Synthesis text at the Opus-class floor, reviewed before display (OD-12 correction, OD-30).
- Build only if the owner, reading the step-7 pages, finds neighbours and dependencies are not enough.

## 6. Machinery the goal does not need (iii)

| Tempting addition | Leaner course |
|---|---|
| Item-by-category, item-by-room, item-by-phase tables | Derive the item's places from parameter- and figure-level facts |
| A "related items" table | A query over shared membership |
| `base_elements` | The item's term is the element, until a reader needs more (OD-49 b2) |
| A reader-type table, or per-reader content | A fixed list in the renderer that changes order and register, once the list is ruled (glossary item 35) |
| A stored per-manner discussion | Neighbours plus source-stated dependencies first; prose only if he asks |
| Building (b) and (c) now | "Eventually": wait for pages and determinations |
| A render manifest or committed pages | Ruled out ("do not rely on artifacts") |

## 7. Failure modes (iv) and the guard each needs

- **An item with no membership vanishes from a directory.** Guard: each directory ends with a derived "not yet placed"
  list, and step 7's count test.
- **Empty directories and branches** (building types with no figure; phases with no item). Guard: the writer refuses an
  unsourced type; the renderer omits empty nodes, as with the empty card ruling (2026-10-30, PS:4845), and lists them
  under Gaps.
- **A filter hides another group's evidence** (T9; "All evidence … in context of all people", 2026-12-14). Guard: a
  filter narrows the first screen only, says what it set aside, and never hides ALL-keyed rows.
- **Membership written by a model without a warrant.** Guard: every link carries a source locator, or a named
  adjudicator and reason, at the writer. The antagonist pass and the owner's vetting follow (T13, T2).
- **Prior-version containers re-enter** (archived stage tables, room pages, `rooms`). Guard: mint only from instruments'
  phrases. Treat any SD/DD/CD tag or `R-` code met in `_archived/` as prior-version content (§7, T10).
- **Negated scopes** ("buildings other than dwellings"). One building-type cell cannot hold "all except". Guard: judgment
  records the clause and leaves the type empty with a gap, rather than guess. Decide this in step 3's design.

## 8. Questions for the owner

Searched first in `governance/owner-rulings-guide.md` (§2c, §2e, §4, §5a) and the glossary. Only these two are not
settled by his record. The highest number held is OD-167, on this branch only; `origin/main` holds up to OD-164.

- **OD-168. What is one item page about?** On the ramp: is the item the thing you build (a ramp, a door, a sign), with its
  page gathering every measurement (slope, run length, landing) and every placement rule for that thing? If yes, the
  three directories all list the same set of things, and nothing new is built for the category directory. If no, say what
  else an item can be (a room feature, a system such as a hearing loop), because each directory has to list it.
- **OD-169. Can one item sit in two categories?** You said an item can belong in several places. For rooms and
  project-phases that changes nothing you have ruled. For categories it does: each item gets a number by its position in
  its category (C-04), so an item in two categories would carry two codes. Options:
  - (a) one home category and one code, shown as a cross-reference in the others;
  - (b) a code in each category it sits in.

Not asked, applied from the record and logged for vetting:
- room is a circumstance that branches the figure, not a key (OD-49);
- typology and room are separate levels (2026-08-27);
- the vocabularies and memberships are proposed by Opus (2026-11-12, 2026-12-14);
- reader type never hides values (2026-12-04);
- "disability type" follows the lens-then-specific pattern (2026-10-30).

**Asked only when step 7 starts:** the reader-role list (glossary §7 item 35).

## 9. What waits, and the first thing

Everything in §5 from step 1 onward waits: the owner said "eventually", the content is barely started, and no
determination is live. The first thing worth doing needs no machinery:
1. Merge step 0's corrections, so the record stops saying (a) is ruled and (b) is unruled.
2. Put OD-168 and OD-169 to the owner at his leisure.
3. Keep researching. Each judgment batch already keeps the source's `setting` words verbatim, which is the evidence
   manner (b) will be built from.

## 10. Checks run and not run

- **Run:**
  - read-only `sqlite3` queries on `data/guidebook.db` (`mode=ro`), importing `scripts/dbcore.py` for `check_values`;
  - `git grep` across the tree, including the `.ignore`d `_archived/`;
  - `git fetch origin main` and a scan for the highest OD number.
- **Not run:**
  - `ensure-deps.sh`, `run_checks.py` and `preflight.sh`: no code changed;
  - the step-2 measurement;
  - any test of `add-term-relation` on a scratch copy.
- [GAP: `term_relations` and `connections` hold 0 rows, so whether their writers accept the rows planned here is unproven.]
- [ASSUMPTION: "directories" means three browsable indexes, not filesystem folders.]
- [UNVERIFIED: whether sources state project-phases often enough for an evidence-only directory (c).]
- [NULL: no owner words on hosting or deployment.]
- [GAP: OD-165 to OD-167 are on this branch, not yet on `origin/main`.]

## Appendix: re-derive the figures (do not trust the prose)

```
python3 - <<'PY'
import sqlite3; c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); q=lambda s:c.execute(s).fetchall()
print('schema', q('pragma user_version'))
print('rooms rows, with category', q('select count(*),count(category) from rooms'))
print('live determinations', q('select count(*) from specifications where retired_at is null'))
print('term_relations, connections', q('select (select count(*) from term_relations),(select count(*) from connections)'))
print('parameter domains', q('select t.domain,count(*) from base_parameters b join terms t using(term_id) where b.status="active" group by 1'))
print('identity parent_code set', q('select count(parent_code),count(*) from base_taxonomy_identity'))
print('live figures with setting text', q('select count(setting),count(*) from source_value_extractions where retired_at is null'))
print('cross-parameter source edges', q('select count(*) from extraction_relations r join source_value_extractions a on a.extraction_id=r.from_extraction_id join source_value_extractions b on b.extraction_id=r.to_extraction_id where a.parameter_id<>b.parameter_id'))
PY
grep -n "rooms" governance/stage-map.yaml governance/context-map.yaml
```
