# Jurisdiction Philosophy
**Status:** CANONICAL — A8 Session 1
**Phase:** Stage A Phase 8 — Jurisdiction philosophy
**Created:** 2026-04-29 19:30 UTC
**Doctrinal basis:** project-standards Core Doctrine (L20–21) · jurisdiction-tracker SKILL.md · the `base_jurisdictions` table · owner answer OD-04 (2026-11-12)

---

## 1. The jurisdiction scope

### 1.1 The scope is the owner's ruling, not a list kept here

The scope of research, base and page is owner answer OD-04 (2026-11-12, `references/project-standards.md`, "Owner answers 2026-11-12"; find it with `grep -n -F 'OD-04: scope' references/project-standards.md`): *"P1+P2+P3 as recorded; UN out; sub-national counts toward its country"*, amended on 2026-12-02 as to `UN` only: *"in-scope is correct, and we include ISO UN and EU"* ("Owner statements 2026-12-02 — base jurisdictions carry the country name; the in-scope set is confirmed, and ISO, UN and EU are in it"). The scope is held in `base`, on `lang_jur_map.scope_status` (`in-scope` / `scoped-out`; owner-ruled home, OD-112, `grep -n -F 'OD-112 (the in-scope filter)' references/project-standards.md`). No list of codes is typed here (CLAUDE.md rule 8). Derive the jurisdictions in scope with:

```
SELECT DISTINCT jurisdiction FROM lang_jur_map WHERE scope_status = 'in-scope' ORDER BY 1
```

The priority tiers the ruling refers to (P1, P2, P3) are in `workplan/2026-10-30-ramp-spec-pages/HANDOFF.md` §3. The meta-codes ISO, UN and EU hold language pairs like any country, and their scope is set the same way ("Owner answers 2026-12-02 — ISO and UN language pairs are admitted and in scope; the jurisdiction name column goes ahead", and "Owner answers 2026-12-02 — UN stays in scope, ISO is English and French only, Arabic and Russian are ignored"). A pair whose `scope_status` is NULL is owed a scope (`db.py set-pair-scope`).

`UN` is in scope. Its Arabic and Russian pairs are scoped out by the owner ("ignore Arabic and Russian", 2026-12-02), so they owe no coverage; its other pairs do. A sub-national instrument counts toward its country and owes no coverage alone; it carries its own code with the country as `parent_code`.

The table `base_jurisdictions` is the vocabulary of codes a row may carry and is a superset of the scope (it also holds codes admitted for sources the scope does not require, and further meta-codes). Derive its members, with each one's English name, with `SELECT jurisdiction_code, name_en, kind, parent_code FROM base_jurisdictions`. A code is admitted with `db.py add-jurisdiction`, which records the ledger entry that approves it. Membership of the vocabulary does not put a code in scope.

*(Corrected 2026-12-02. This section previously listed 24 countries, "confirmed at A3", with selection criteria (Global South ≥8, population >5 billion) and the claim that the 24 were the scope. The owner's ruling of 2026-11-12 replaced that set: against the earlier 24 it adds BE, ES, FI, IT and PT and leaves BD, BR, EG, ID, IN, KE, NG and ZA out of scope. The retired list is in git history.)*

*(Corrected 2026-12-02, second pass. This section also said `UN` was outside the scope and that ISO had no language pair. Both stopped being true on 2026-12-02: the owner put `UN` in scope and gave `ISO` English and French pairs, recorded in the ledger entries named above. The names come from `base_jurisdictions.name_en`, not from this file.)*

### 1.2 What the scope does NOT do

- **Does not claim these codes are the "best" ones.** The selection is a coverage strategy, not a ranking.
- **Does not exclude other jurisdictions' evidence.** If Tier 1–3 clinical evidence comes from a jurisdiction outside the scope (e.g., Austria, Turkey), it is cited. The scope applies to code/standards research (Tier 4–6), not to clinical evidence.
- **Does not treat every jurisdiction equally.** Per-jurisdiction tier coverage records track what evidence exists for each. Some will have rich standards evidence; others thin or none for specific parameters.

---

## 2. Jurisdiction and evidence tier relationship

### 2.1 Codes are Tier 6

Per Core Doctrine: "Codes are Tier 6: the compliance floor, not the aspiration." This means:

- A code value establishes what the minimum legal standard is in that jurisdiction
- A code value does NOT establish best practice
- Code consensus (many jurisdictions agreeing on the same value) is stronger than a single code but weaker than Tier 4–5 standards or Tier 1–3 clinical evidence
- A BPC best_practice_synthesis derived solely from code consensus is a weak-band (◐ or ○, `tier-system.md` §5) flagged "best practice as currently known" claim — not full strength, not excluded (project-standards L20, amended 2026-07-21 Option A)

### 2.2 Standards are Tier 4–5

International standards (ISO, IEC, EN) with an evidence basis are Tier 4. National beyond-code frameworks (BS 8300-2 Annex G, SINTEF guidelines, NEN/NL WMO-keuken) are Tier 5. Both outrank codes but are below clinical evidence and Co-1/Co-2.

### 2.3 Per-jurisdiction tier coverage

Every BPC entry's jurisdiction-coverage section records the research status for each in-scope jurisdiction (§1.1):

| Field | Values | Meaning |
|---|---|---|
| `status` | SEARCHED, THIN, NO-DATA, NOT-RUN | Research status for this jurisdiction on this parameter |
| `co1_attempted` | bool | Whether Co-1 evidence was searched for this jurisdiction |
| `tier5_attempted` | bool | Whether Tier 5 (beyond-code framework) evidence was searched |
| `tier6_attempted` | bool | Whether Tier 6 (code) evidence was searched |

A BPC entry is PROVISIONAL until the Co-1 pass covers ≥9 languages.

> SUPERSEDED (owner answer OD-13, 2026-11-12, `references/project-standards.md`): the 2026-03-19 "at least nine languages" rule is superseded by the language–jurisdiction pair rulings.

---

## 3. Standards currency

### 3.1 Standards-registry

`references/standards-registry.md` tracks the currency of all cited standards. Each jurisdiction-standard pair has a YAML entry with status: CURRENT, UPDATED, SUPERSEDED, WITHDRAWN.

The jurisdiction-tracker skill (run once per edition) performs the currency check via web search of issuing bodies. The output validator (§5) ensures the entries are well-formed.

### 3.2 Standard supersession handling

| Status | Action |
|---|---|
| CURRENT | No action |
| UPDATED | Check figures still consistent with guidebook values; note newer edition in bibliography |
| SUPERSEDED | Must update citation and check for value changes before publication |
| WITHDRAWN | Author decision: find replacement standard or remove citation with rationale |

### 3.3 UK convention

The project uses `UK` instead of `GB` (ISO 3166-1 alpha-2) per project convention. This is documented here and enforced by two checks: `validate_jurisdiction.py` over the standards-registry and source YAML, and `scripts/audit/jurisdiction_db_vocabulary.py` over the DATABASE.

*(Corrected 2026-09-18. This sentence previously said "enforced by the validator", singular, and that was false of the database: `validate_jurisdiction.py` globs files and never reads a table, so it passed with 0 errors while 27 rows across five tables held the rejected `GB` code — two of them written the same day. A rule stated at ERROR level with no gate on the data is a rule the corpus can violate silently, and this document asserting enforcement is what made it invisible. The second check closes that, derives its tables from the live schema, and parses the rejected spellings out of the table below rather than carrying its own copy.)*

---

## 4. Validator specification

### 4.1 validate_jurisdiction.py scope

| Check | Severity | Description |
|---|---|---|
| Valid code | ERROR | Every jurisdiction code resolves to a `base_jurisdictions` row |
| UK not GB | ERROR | `GB` appearing as a jurisdiction code is rejected; must be `UK` |
| Standards-registry format | ERROR | Each entry in standards-registry.md has all required fields |
| Standards-registry status | WARNING | SUPERSEDED entries flagged for author action |
| BPC jurisdiction coverage | WARNING | BPC files with fewer jurisdiction records than the in-scope set (§1.1) flagged |
| Source-jurisdiction consistency | WARNING | EvidenceSource.jurisdiction resolves to a `base_jurisdictions` row or is null |

### 4.2 convert_jurisdictions.py scope

Converts jurisdiction data from standards-registry.md YAML entries into validated entity records under `data/jurisdictions/`. Each record:

```yaml
jurisdiction: "AU"
standards:
  - standard_cited: "AS 1428.1:2021"
    current_version: "AS 1428.1:2021"
    status: "CURRENT"
    last_checked: "2026-03-18 23:30"
```

---

## 5. Jurisdiction-tracker output validator

Validates output from the jurisdiction-tracker skill before it is committed to standards-registry.md:

| Check | Severity | Description |
|---|---|---|
| Required fields | ERROR | Each entry has jurisdiction, standard_cited, current_version, status, last_checked |
| Status enum | ERROR | Status is one of CURRENT, UPDATED, SUPERSEDED, WITHDRAWN |
| Date format | ERROR | last_checked matches YYYY-MM-DD HH:MM |
| Jurisdiction code | ERROR (a code outside the vocabulary) / WARNING (a full country name, reported as unrecognised) | jurisdiction resolves to a `base_jurisdictions` row; a full country name is not a code and is reported as unrecognised |
| Duplicate detection | WARNING | Same jurisdiction-standard pair appearing twice with different statuses |

---

## 6. Status

| Field | Value |
|---|---|
| Created | 2026-04-29 19:30 UTC |
| Phase | Stage A Phase 8 (Jurisdiction philosophy) — Session 1 |
| Status | CANONICAL |
| Forward dependencies | validate_jurisdiction.py, convert_jurisdictions.py (this session) |

---

**End of A8 governance document.**
