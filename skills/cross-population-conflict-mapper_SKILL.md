---
name: cross-population-conflict-mapper
description: >
  Systematically identify and map where population-specific accessibility guidelines
  produce opposing specifications when applied to the same space. Searches by
  CONFLICT DOMAIN (environmental parameter) rather than population pair. Retrieves
  resolution evidence from fragmented single-population literatures that do not
  cross-reference each other. Outputs a conflict matrix with resolution status
  and evidence quality. ALWAYS use this skill when: determining a parameter for a shared
  space (Universal Mode or Tier 1); a determination run meets a parameter that more
  than one population's evidence pulls in opposite directions; any
  specification mentions "adjustable", "zoned", or "user-controlled" without documenting
  which populations conflict. Trigger on: "cross-population conflict", "competing
  access needs", "accommodation conflict", "which populations conflict here",
  "do these specs oppose", "conflict matrix", "resolution evidence for conflict",
  "opposing requirements", "conflicting disability needs". Phase 2B–3 skill.
---

**Model:** Sonnet-class (retrieval/collation) · Opus-class or above (resolution synthesis; a determination's contextual choice per `CLAUDE.md` §6)
**Input:** Environmental parameter(s) (`base_parameters`), a determination under review, or a room type
**Keyed on the parameter.** `conflicts.parameter_id` (migration 122) is the key and `add-conflict --parameter-id` is required; the domain label in the matrix below is prose that describes the parameter, not the key. The item layer is deleted (CLAUDE.md §7): treat any `[A-Z]-NN` code as prior-version content, never as a target. Each side of a conflict is a group in the three disability lenses (owner ruling 2026-08-28; migration 174): `--identity-a`, `--icf-a`, `--needs-a` and the same with `-b`, at least one per side (`base_taxonomy_identity.identity_code`, `base_icf.icf_code`, `access_needs.need_code`). `add-conflict` **refuses** a code its table lacks, naming the flag you typed, a side that names no group, `ALL` (a scope marker, not a group: name a side not restricted by identity by its ICF code or access need) and a blank `--domain`; the pair is unordered and the writer orders it. **The matrix below is prior-version content:** its population descriptors (VIS, DBL, OFS, SENS, NEU, IntD, POTS, MCAS, "fibro") are not identity codes, and most of its domains are not yet `base_parameters` rows. Derive the live codes (`select identity_code, display_name from base_taxonomy_identity`); choose the code whose name and description fit, and where none does, put the proposal to the owner. Never coin a code (OR-17). Which descriptors become codes, and whether the matrix stays as a seed list, is open owner question 1 of the 2026-11-06 round-3 adjudication (`workplan/2026-11-06-run-pipeline-round-3-adjudication.md`).
**Output:** Conflict domain matrix + resolution evidence register + unresolved gap flags
**Chunk ceiling:** ≤3 conflict domains per run

---

## 1. Conflict Domains

The finite set of environmental parameters where cross-population conflicts occur.
Search by domain — not by population pair.

| Domain | Parameter | Pop A need | Pop B need | Opposition |
|---|---|---|---|---|
| LIGHT-INT | Illuminance (lux) | DEM: bright circadian (≥300 lux task) | NDV/AUT, NEU, PAIN, OFS: dim, controllable (≤200 lux ambient) | Direct |
| LIGHT-QUAL | Flicker, colour temp | NDV/AUT: no flicker, warm (≤3000K) | DEM: cool daylight simulation (≥4000K) | Direct |
| VIS-COMPLEX | Signage density, pattern | DEM, IntD: high redundancy, pictograms, colour coding | NDV/SENS: minimal visual clutter, muted palette | Direct |
| SPATIAL-OPEN | Sightlines, enclosure | DEAF: open, transparent, 360° visual reach | NDV/AUT: compartmentalised, enclosed, predictable | Direct |
| ACOUSTIC-LVL | Background noise, amplification | DEAF: amplified speech, hearing loops, low reverberation | NDV/SENS, NEU: quiet, low stimulation, no amplification | Direct |
| SURFACE-TEXT | Floor/path texture | VIS, DBL: tactile differentiation, detectable warnings | MOB: smooth traversal, minimal resistance | Partial (resolved: truncated dome sizing) |
| MOVE-FREE | Autonomous movement | DEM: wandering, freedom of circulation | MOB (fall risk): supervised, contained paths | Partial |
| CORRIDOR-W | Corridor/path width | DEAF: wide (≥2400 mm for signing pairs) | NDV/AUT: narrow (reduced sensory exposure) | Partial |
| COLOUR-CONT | LRV contrast levels | VIS, DEM: high contrast (≥30 LRV diff) everywhere | NDV/SENS: muted, low contrast | Partial |
| TEMP-RANGE | Temperature (°C) | OFS/POTS: cool (18–20°C); NEU/MS: cool (Uhthoff's) | PAIN/fibro: warm (22–24°C); MOB (spasticity): warm | Direct |
| PREDICT | Spatial predictability | NDV/AUT, DEM: fixed layout, no reconfiguration | MOB: flexible, reconfigurable for equipment access | Tension |
| FRAGRANCE | Chemical/olfactory | NDV/SENS, OFS/MCAS: zero fragrance | DEM (olfactory therapy): scented cues for orientation | Tension |

---

## 2. Execution Protocol

### Step 1: Identify active domains

From the input (determination, room type, or explicit domain list):
- List all population codes the space must serve
- For each domain in §1, check if ≥2 populations with opposing needs are present
- Active domains = those with ≥1 opposition

### Step 2: Search for resolution evidence

For each active domain, search in this order:

**Priority 1 — Existing project evidence:**
- the parameter's extractions and live determination (`source_value_extractions`, `specifications`), read per lens code: a figure's from `v_live_lens_links`, a determination's from its own lens columns
- SQLite `connections` table for PENDING connections: `python3 scripts/db.py connections --status PENDING`

**Priority 2 — Aged care / dementia facility POEs:**
Aged care populations co-occur DEM + MOB + VIS + DEAF by default.
Search: `{domain parameter} dementia care facility evaluation conflict`

**Priority 3 — Single-population design guidelines:**
Retrieve opposing specifications from each population's guideline set.
Key sources per population:
- DEM: Dementia Services Development Centre (Stirling); HBN/HTM; Hogeweyk evaluations
- DEAF: Gallaudet DeafSpace Guidelines (2010); PAS 6463:2022
- NDV/AUT: ASPECTSS (Mostafa 2014); PAS 6463:2022; Enabling Spaces
- VIS: RNIB guidance; ISO 21542; ADAAG detectable warnings
- MOB: ISO 21542; BS 8300; ADAAG
- OFS: limited — functional deficit research primary source
- PAIN: limited — OT CPGs primary source

**Priority 4 — Built project case studies:**
Search: `{domain parameter} post-occupancy evaluation disability accommodation`
Weight: dementia villages > neurodivergent housing > inclusive schools > public buildings

### Step 3: Classify resolution status

For each active conflict:

| Status | Definition |
|---|---|
| RESOLVED-EVIDENCE | Published resolution with outcome data (e.g., truncated dome sizing) |
| RESOLVED-CONSENSUS | Expert/standards consensus without outcome data (e.g., zoned lighting) |
| PROPOSED | Resolution exists in guidelines but untested (e.g., adjustable everything) |
| UNRESOLVED | No resolution found at population scale. Covers both "no resolution yet" and "irreconcilable here — requires individual co-design". Where it is the latter, say so in the CONF gap's description (what the OT assessment turns on); no column of `conflicts` holds the Person-Mode handoff |
| CLOSED | Finished without an evidence resolution — the question was withdrawn, or infrastructure settled it |
| DEFERRED | Deliberately not addressed this pass. Distinct from UNRESOLVED: nobody worked it |
| ACTIVE | Live, in hand, not yet closed or resolved |
| RETIRED | Removed from force without a successor |
| SUPERSEDED | Replaced by a NAMED successor — distinct from RETIRED, which names none |

### Step 4: Log to SQLite

Do NOT write to `gap_register.md` or `connection-register.md` (both archived).
All output goes to the tracking DB via db.py CLI.

**For each conflict (all statuses):** log to the `conflicts` table:

```bash
# Get next CONF-ID
python3 scripts/db.py next-id conflicts

# Log conflict. Give at least one lens per side and leave out the ones that do not apply.
# The writer orders the pair; the id is computed when --conflict-id is omitted.
python3 scripts/db.py add-conflict \
  --parameter-id [base_parameters.parameter_id, active] \
  --domain [the domain label, prose] \
  --identity-a [identity_code] --icf-a [icf_code] --needs-a [need_code] \
  --identity-b [identity_code] --icf-b [icf_code] --needs-b [need_code] \
  --status [conflicts.status, from the CHECK: python3 scripts/db.py add-conflict --help] \
  --resolution "[mechanism if resolved]" \
  --evidence "[source citation if resolved]" \
  --session [session stem]
```
One conflict per (parameter, pair): a second is refused, naming the first (`update-conflict` changes it).
`update-conflict --gap-id` and `--status` are checked the same way; an unknown gap or conflict is refused by
name. `python3 scripts/db.py conflicts --parameter-id N` reads the key back.

**For UNRESOLVED conflicts only:** also log a gap, then link:

```bash
# Log gap first
python3 scripts/db.py add-gap \
  --category CONF \
  --priority P1 \
  --description "[domain]: [side a] vs [side b] — [why unresolved, what research is needed]" \
  --skill cross-population-conflict-mapper \
  --section "parameter [parameter_id]" \
  --session [session stem]

# Then update the conflict with gap_id (use GAP-NNN returned above)
python3 scripts/db.py update-conflict \
  --conflict-id CONF-XXXX \
  --gap-id GAP-NNN \
  --session [session stem]
```

**For RESOLVED conflicts:** no gap needed. The `conflicts` table record is the full output.

**For multi-run sessions (>3 active domains):** the wrapper re-invokes conflict-mapper
with already-resolved domains as context to skip. Query before each run:

```bash
python3 scripts/db.py conflicts --domain [domain] --summary
```

### Step 5: Output conflict matrix (inline)

```markdown
## Cross-Population Conflict Matrix — [scope]
**Date:** YYYY-MM-DD HH:MM
**Space / parameter:** [identifier, parameter_id]
**Populations served:** [codes]

### Active Conflicts

| Domain | Pop A | Pop B | A spec | B spec | Resolution | Status | Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | ● ◐ ○ ⚠ |

### Resolution Evidence Register

For each RESOLVED or PROPOSED conflict:
- Source(s) with citation
- Resolution mechanism
- Outcome data (if any)
- Guidebook implication (Universal Mode default, Tier 1 range, Tier 2 requirement)
- CONF-ID logged

### Unresolved Conflicts

For each UNRESOLVED conflict:
- CONF-ID (tracking DB)
- GAP-ID (tracking DB, category CONF)
- Populations affected
- Specification implication
- Research needed
```

---

## 3. Resolution Patterns

Known resolution archetypes (apply where evidence supports):

| Pattern | Mechanism | Applicable when |
|---|---|---|
| **Zoning** | Spatial separation of conflicting parameters | Space is large enough to differentiate zones |
| **Adjustable** | User-controlled parameter | Individual can operate controls; not DEM or IntD without support |
| **Temporal** | Time-based alternation | Populations use space at different times |
| **Graduated** | Transition zones between opposing states | Adjacent spaces with gradual parameter change |
| **Layered** | Multiple modalities serving same function | Information via visual + tactile + auditory redundantly |
| **Tier escalation** | Irreconcilable at Universal Mode; resolved at Tier 1–2 | Populations identified; co-design available |
| **Dimensional** | Parameter optimised at intersection of acceptable ranges | Ranges overlap even if optima differ |

**CRITICAL:** "Adjustable" is not a universal resolution. It fails when:
- The user cannot operate controls (DEM late stage, IntD without support)
- The parameter is shared ambient (you cannot dim lights for one person in an open room)
- Adjustment requires disclosure of disability

---

## 4. Interdependencies

**Feeds FROM:**
- the determination run (a parameter whose evidence is population-contested)
- `connection-discovery` (cross-population tensions discovered — replaces connection-scout)
- `content-gap-analyzer` (population coverage revealing conflict)
- `multilingual-research` / `functional-deficit-researcher` (population-specific evidence)

**Feeds INTO:**
- the determination run (`scripts/assess/assess_cell.py`), by one typed input only: a parameter's `contested` direction
  (`set-parameter-direction`)
- SQLite `conflicts` table (all conflicts via `db.py add-conflict`). No code reads it yet: its reader is the operator at the
  adversarial pass. The owner has answered that the determination works from syntheses (OD-147, `grep -n -F "Owner
  answers 2026-12-14 (fourth)" references/project-standards.md`); the engine reading conflicts is a tooling change not
  built while the table is empty (`run-pipeline` section 5)
- SQLite `gaps` table (UNRESOLVED only via `db.py add-gap --category CONF`)

**Do NOT write to:**
- `gap_register.md` (archived — use `db.py add-gap`)
- `connection-register.md` (archived — use `db.py add-conflict`)
- `references/connection-register-active.md` (archived)

**Preceded by:** population-specific extractions for the parameter
**Followed by:** the determination. Where the conflict is irreducible, `set-parameter-direction --direction contested` records it, naming with `--ref-id` the admitted source that says the opposite for some group, and both groups and both sources in `--rationale` (owner 2026-12-26, OD-187). A conflict recorded on a parameter and not RETIRED or SUPERSEDED also stops the project saying a direction for it itself (`--our-judgment`): file one only where the groups do need opposite things

---

## 5. Model Assignment

- **Sonnet:** All retrieval, collation, search, and matrix assembly
- **Opus:** Resolution synthesis — determining whether a proposed resolution genuinely serves both populations or merely privileges one. Opus adjudicates when "adjustable" is a real resolution vs. a handwave. All `Resolution` column content in the conflict matrix requires Opus determination.

---

## 6. Constraints

1. Never assume "adjustable" resolves a conflict without evidence that both populations can operate the adjustment
2. Never delete a conflict because one population is smaller — all populations have equal standing per CRPD Art. 4.3
3. Always check whether a proposed resolution for Pop A creates a NEW conflict for Pop C
4. SURFACE-TEXT (VIS ↔ MOB) is the only domain with a fully evidence-based resolution (truncated dome sizing per JIS/ISO). All other domains have weaker evidence.
5. Dementia village literature is the richest source for cross-population conflict evidence because residents co-occur DEM + MOB + VIS + DEAF
6. Do not search by population pair. Search by conflict domain (the matrix in §1).
