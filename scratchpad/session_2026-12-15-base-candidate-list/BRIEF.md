# Brief: seed vocabulary for the `base` stage from prior-version guidebook text

## What this is for
A database for an accessible-built-environment guidebook has a `base` stage: a registry of terms every later stage
points into. Three kinds of term matter here, in the owner's own definitions:
- ELEMENT: the thing a guidebook page is about, the thing you can point at in a building or site (a ramp, a grab
  bar, a hearing loop, a corridor, a lift car, an accessible bathroom, a door). A page "discusses how best to
  design for the item" through its parameters and provisions.
- PARAMETER: a measured quantity named as a quantity, never a value (a ramp's slope; clear width; operating force).
  Parameters are FLAT and COARSE: one parameter per measured quantity, with every condition (population, room,
  situation) carried elsewhere. Two cases are two parameters only if they cannot be placed on one scale or the
  direction of benefit differs. Do not split "door width for X" from "door width for Y".
- PROVISION: the qualitative or spatial counterpart: how to place, locate, install or arrange something, or
  that it be present at all (a hearing loop at a service counter; no dead-end corridors; back-to-wall seating).
  A provision is never a parameter and is never discarded for lacking a quantity.
- METHOD: a process, policy, assessment or coordination practice (a commissioning procedure, a fragrance-free
  policy). Not an element, parameter or provision.
- SPACE: a room or building type.

## Binding rules (project owner's rulings)
1. WRITE NO VALUE. No number, threshold, unit, range, "min/max", clause number, standard number, citation, author or
   percentage. Names only. The source text states prior-version claims that are unverified; an item NAMED by its
   answer ("Corridor Clear Width (>= N mm)") predisposes every later finding, which is why the prior item layer
   was deleted. Strip every such value from names you write.
2. Do not reproduce or invent item codes (letter-number labels such as "E-08") or category letters. The only
   pointer to the source is the locator `file:Lnn` of the item heading, given in the dump's `===` line.
3. Support every line from the text. Use the source's own words for the name where it names the thing. Do not
   add anything the text does not contain; where you must interpret, say so in a NOTE line. Do not use memory of
   standards to add items; a separate step covers what the sources omit.
4. Every specification line in the item must be accounted for: it yields a PAR or PRV (or EL/MTH), or a NOTE
   `skipped: <reason>` (for example: a statement about which population it applies to; a cross-reference; a
   cost remark).
5. Decompose bundles. A source title such as "Bathroom (anti-scald, bilateral grab bars, one-hand operation)"
   holds several elements (accessible bathroom, anti-scald valve, grab bar, tap/control). Give each its own EL
   and attach PAR/PRV lines to the element they concern.
6. English only; Canadian/British spelling (colour, metre). Singular, lower case, noun phrase, as short as the
   concept allows (not "provision of ..." unless the word is part of the concept).
7. If a concept equals one in `existing_terms.txt` (same thing, a spelling or number variant), use that
   term's exact name and append `=TERM-nnn`. Do not invent a near-synonym of an existing term.
8. Quantity kind for PAR: one of length, gradient, force, time, luminous_reflectance, colour_temperature,
   sound_level, or NEW:<kind> (for example NEW:illuminance, NEW:area, NEW:mass, NEW:angle, NEW:frequency,
   NEW:temperature, NEW:count, NEW:coefficient, NEW:speed, NEW:airflow, NEW:concentration, NEW:ratio,
   NEW:luminance, NEW:percentage). Reuse a NEW kind name consistently within your file.
9. Domain for EL: one of acoustic, bathroom, circulation, communication, fire_safety, hardware, housing,
   lighting, sensory, thermal, wayfinding, or NEW:<domain>. This is a grouping word only, not a category code.

## Output format (plain text, one record per line, pipe-separated; no markdown)
```
SRC <locator>                    one per source item; the lines below it belong to it
EL  | name | domain
PAR | name | kind | element[, element]
PRV | name | element
MTH | name
SP  | name | residential or non-residential
NOTE | text
```
Add `=TERM-nnn` after a name when rule 7 applies. Keep names identical across records when they are the
same concept (the same parameter under two items gets the same name).

## Return
Write the full output to the file path you were given (create it; write nowhere else; change nothing else in the
repository). Reply with at most 120 words: record counts, anything that limits reliance on the file.
