"""Quality control of run 13: the corrections, through db.py on the scratch database, and by hand the cells no verb reaches. Resumable: qc_ids.json."""
import sqlite3
from lib import *
from hand import hand
from quotes import *
import load_rows as L
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/g.db")
r = L.r = Run("qc_ids"); SG = "REF-00139"
C = lambda n: f"Critic, pass 37, point {n} of the report: "
ME = ["--translator-kind", "model", "--translator-name", "claude-opus-5-6"]
eid = lambda k: (r.d.get(k) or {}).get("extraction_id")
def issue(k, tool, msg, held):
    p = f"{R}/scratchpad/{S}/issues.jsonl"
    if f'"{k}"' not in open(p, encoding="utf8").read(): subprocess.run([sys.executable, W + "/issue.py", k, tool, msg, tool.split(" ", 1)[1], held], check=True)
def prelim(i, why): r(f"pre{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "preliminary", "--reason", f"Quality control: {why}; to be read again by another instance.")
def setting(i, t, why): hand("setting-not-correctable", "source_value_extractions", "extraction_id", i, "setting", t, why + " No verb changes a setting once written.")
def where(i, t): r(f"loc{i}", "amend-extraction", "--extraction-id", i, "--field", "source_section", "--value", t, "--reason", C(1) + "the sentence, or the figure named, runs on to the next page (second reader).")

# 1: what the second readers had asked for and the tool could not take
REP = ", PDF p. 104 to 105 (report p. 100 to 101)"
L.write(AM, "q", ("rshc", "4.3.6", "power chair and scooter users in our sample. Thus, there is no need to change that dimension.", "highest control within reach to the side with nothing in the way: the 1220 mm of the American standard, which the report would keep; the beginning of the sentence is extraction 4132", "R", "P25", "there is no need to change that dimension", {"echo": "ADA-ABA Accessibility Guidelines", "pg": 105}))
if eid("q.rshc"):
    where(4132, "4.3.6" + REP)
    setting(4132, f"highest control within reach to the side with nothing in the way; reached by 99, 95 and 96 percent of manual wheelchair, powered wheelchair and scooter users, so the report would keep it (its words for that are extraction {eid('q.rshc')}, on the next page). The shares are of the 371 people (235 manual, 110 powered, 26 scooter) of the 495 who could do the reach task at all.", C(1) + "the sentence that makes the figure the report's own stands on the next page.")
    prelim(4132, "its setting and page were changed")
hand("claim-text-not-correctable", "source_value_extractions", "extraction_id", 4162, "claim_text", find(AM, "If the goal is to accommodate the mean seat height|is likely to be more")[0], C(1) + "the quote broke off before its verb. The last word, 'accommodating', stands on the next page (GAP-760). No verb lengthens a quote.")
setting(4162, "seat to which a wheelchair or scooter user moves over, level with the average seat of each kind of device; the report calls this range likely to be more accommodating (the last word stands on the next page) than the American 430 to 485 mm", C(1) + "the end of the sentence is on the next page.")
where(4162, "4.3.2, PDF p. 89 to 90 (report p. 85 to 86)"); prelim(4162, "its quote, setting and page were changed")
where(4135, "3.3.15.3 and figure 3-17, PDF p. 74 to 75 (report p. 70 to 71)"); prelim(4135, "its page was changed")
# passed over by the readers and by the critic
P4137 = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select provision_term_id from source_value_extractions where extraction_id=4137").fetchone()[0]
L.write(AM, "q", ("side", "4.3.6", "Standards developers should consider requiring either side reach access|on which the target is located.", "controls and other things on a wall: put forward for the makers of standards to consider", "R", "T" + P4137[5:], "requiring either side reach access to all targets within the scope of standards or limiting front reach to locations where knee clearance is provided beyond the plane on which the target is located", {}))

# 2: the grade, held low until the owner answers OD-182
r("gr1", "amend-source", "--ref-id", DA, "--field", "evidence_type", "--replacement", "grey", "--tier", 3, "--reason", C(2) + "a first pilot study of three pages in the proceedings of a conference, which do not say that anybody reviewed it. The two sources named as precedent are articles of journals. Held as grey until the owner answers OD-182.")
r("gr2", "amend-source", "--ref-id", DA, "--field", "grey_reason", "--replacement", "Conference proceedings that do not say that the paper was reviewed; graded so until OD-182 is answered.", "--reason", C(2) + "a grey source states why.")
r("gr3", "amend-source", "--ref-id", DA, "--field", "grey_flag", "--replacement", 1, "--reason", C(2) + "follows the grade.")
r("gr4", "amend-source", "--ref-id", DA, "--field", "notes", "--replacement", "A laboratory study: 38 people with cochlear implants and a comparison group of 17 hearing people were tested in a simulated lecture hall, each under every condition of echo. The authors call it a first pilot study; it stands in the proceedings of a yearly conference and does not say that it was reviewed. By its method it would be tier 1; it is held as grey, tier 3, until the owner answers OD-182. The hearing group was much younger (mean 26.7 years against 49.9 to 64.6), so the difference between the groups may not be owed to hearing alone.", "--reason", C(2) + "the note called two journal articles its precedent.")

# 3: harm no larger than the source makes it
r("x4212", "retire-extraction", "--extraction-id", 4212, "--reason", C(3) + "its relation said that the 900 ms of DIN 18041 are not enough. The study tested 350 and 500 ms and says nothing on the limit of the standard.")
L.write(DA, "q", ("dist", "Diskussion", "Für alle Probandengruppen zeigte sich selbst bei geringen|weiter verstärkte.", "simulated empty lecture hall of 3520 m³ with an echo of 350 and 500 ms, against none; cochlear implant users and hearing people alike; no longer echo was tested", "D", "P7", "selbst bei geringen Nachhallzeiten bereits ein störender Effekt auf das Sprachverstehen, der sich mit zunehmender Nachhallzeit weiter verstärkte", {"role": "finding", "par": "instrumented_physical_measurement", "harm": ("the two short echoes tested in the study, 350 and 500 ms", "own_sample", "unnamed")}, "In all groups of participants, even at short reverberation times there was already a disturbing effect on speech understanding, which grew stronger still as the reverberation time increased."))
UN = "Unvorstellbar: Der Feueralarm schrillt – und hörbehinderte Personen hören ihn nicht."
for i, tag, q, sub, val, st, en in ((4245, "alarm", UN, "T013", "hörbehinderte Personen hören ihn nicht", "fire alarm that can only be heard; an example with which the brochure warns, not a report of something that happened", "Unimaginable: the fire alarm shrills – and people with a hearing disability do not hear it."),
 (4247, "lift", "Unvorstellbar: Der Feueralarm|aus dem Lautsprecher kommen.", "T419", "verstehen die Anweisungen nicht, die vom Notdienst aus dem Lautsprecher kommen", "lift that is stuck, with a loudspeaker as the only contact; an example with which the brochure warns, not a report of something that happened", "Unimaginable: the fire alarm shrills – and people with a hearing disability do not hear it. A lift gets stuck, and people with a hearing disability do not understand the instructions of the emergency service that come from the loudspeaker.")):
    r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", C(3) + "the quote left out the first word, 'Unvorstellbar' (unimaginable), which shows that the sentence is a warning example; it stood as something found, with the mark for harm.")
    L.write(DC, "q", (tag, "Notrufe und Alarmierungen für alle", q, st, "D", sub, val, {}, en))

# 4: the merged parameters of run 12
def rename(tag, ref, ph, loc, quote, term, new, ty, why):
    o = r(tag + ".o", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "EN", "--locator", loc, "--context-quote", quote)
    if o:
        r(tag + ".j", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", term, "--rationale", "The source uses the words for the same measure.")
        r(tag + ".a", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "instrument")
        r(tag + ".n", "rename-term", "--term-id", term, "--canonical-en", new, "--from-observation", o["observation_id"], "--judge", "claude-opus-5-6, quality control of run 13", "--reason", C(4) + why)
rename("n87b", "REF-00987", "Grab Bar Height", "PDF p. 173", "Grab Bar Height", "TERM-286", "grab bar height", "SYNONYM", "the old name spoke of toilets only; rails at urinals, in showers and at baths are filed under it.")
rename("n121", "REF-01070", "depth of tactile paving", "PDF p. 49", "the additional depth of tactile paving in the latter two cases is to ensure that", "TERM-414", "depth of tactile paving", "SYNONYM", "the old name spoke of a crossing or a lift; the field before a sign and where guide strips meet is filed under it.")
r("d87", "amend-term", "--term-id", "TERM-286", "--field", "definition", "--replacement", "The height above the floor at which a support rail beside a toilet or urinal, or in a shower or bath, is fixed. Of an upright rail it is the height of the lower end, unless the row says otherwise; how far up such a rail reaches is not filed here.", "--reason", C(4) + "the upper end of an upright rail is another quantity.")
r("d56", "amend-term", "--term-id", "TERM-179", "--field", "definition", "--replacement", "Distance between the two support rails on either side of a toilet or urinal, clear of the rails unless the row says that the source does not say so.", "--reason", C(4) + "the Singapore Code says 'spacing', not clear distance.")
r("x3700", "retire-extraction", "--extraction-id", 3700, "--reason", C(4) + "'at least 1400 mm' is how far up an upright rail reaches. Under the height of a rail it contradicted 'at most 800 mm' for the lower end of the same rail.")
SGT = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select claim_text from source_value_extractions where extraction_id=3700").fetchone()[0]
WK = "Typically concerns people who walk with difficulty or with an aid and need a hold while standing"
r("q.upr", "add-extraction", "--ref-id", SG, "--provision-term-id", "TERM-446", "--claim-type", "qualitative", "--claimed-value", "extend to a minimum height of 1400 mm from the floor level", "--claim-text", SGT, "--setting", "upright rails on both sides of a urinal for people who walk with difficulty: how far up they reach; their lower end is at most 800 mm above the floor (extraction 3699)", "--extraction-method", "full-read", "--figure-role", "claim", "--root-ref-id", SG, "--root-type", "committee_assertion", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--jurisdiction", "SGP", "--source-section", "5.5.2, PDF p. 71", "--locator-scheme", "clause", "--loc-section", "Chapter 5", "--loc-clause", "5.5.2",
  "--identity", "MOB", "--icf", "d450", "--needs", "A-STABLE", "--lens-basis", "context", "--lens-basis-text", "be positioned with the lower point of the grab bars", "--lens-basis-reason", WK, "--relation", "none")
setting(3702, "upright rails on both sides of a urinal for people who walk with difficulty; the Code says spacing and does not say whether it is measured clear of the rails", C(4) + "the parameter speaks of a clear distance.")
prelim(3702, "its setting was changed")
setting(3325, "upright grab rails beside a urinal; the annex does not say to which point of the rail the height is measured", C(4) + "of an upright rail the height alone is not clear.")
prelim(3325, "its setting was changed")

# 5, 6: figures that can mislead when read alone
DIN = "the longest mean reverberation time that the German standard DIN 18041 allows, as the study reports it. It is not a result of the study, which tested 350 and 500 ms and found speech in noise harder to understand already there."
setting(4213, "lecture hall of 3520 m³, for speech and lectures: " + DIN + " For teaching the standard is stricter, 900 ms (extraction 4214)", C(5) + "the row read alone looked like a limit found by the study.")
setting(4214, "lecture hall of 3520 m³, for teaching and communication: " + DIN, C(5) + "the row read alone looked like a limit found by the study.")
setting(4215, "a threshold measured in a test, not a level at which people understand well: how far speech must lie above steady noise of 65 dB for cochlear implant users to understand half of it. The source says 'about'. Averages of four groups (38 users in all), from no echo to an echo of 500 ms in a simulated empty lecture hall; single users needed more or less; hearing people, who were much younger, needed about 4.5 dB less", C(6) + "'etwa' was missing, and the row could be read as a level that serves people.")
for i in (4213, 4214, 4215): prelim(i, "its setting was changed")
L.write(DA, "q", ("diff", "Ergebnisse", "Der Unterschied betrug etwa 4,5 dB.", "how much more speech over steady noise of 65 dB the 38 cochlear implant users needed than 17 hearing people to understand half of it, at every amount of echo tested; the hearing people were much younger (mean 26.7 years against 49.9 to 64.6), so the difference may not be owed to hearing alone", "D", "P107", "etwa 4,5 dB", {"role": "finding", "par": "instrumented_physical_measurement"}, "The difference was about 4.5 dB."))
r("c60", "correct-cell", "--table", "connections", "--row", "CON-0060", "--set", "description=Echo and noise add up for people with cochlear implants. From no echo to an echo of half a second they needed 2 to 3 dB more speech over the noise to understand half of it, about as much more as hearing people did; but at every amount of echo they needed about 4.5 dB more than the hearing people, who were also much younger. A limit for noise and a limit for echo cannot be judged apart.", "--reason", C("2 and 6") + "the ages of the two groups and the like worsening of both were left out.")

# 7
setting(4086, "full turn in the open, no side blocked; largest need among 41 people with powered chairs or scooters in Winnipeg, one of whom most likely had a trailer on the wheelchair; the table on the next page (figure 3-13) gives 3622 mm, not 4200, as the largest value of these people", C(7) + "the contradiction stood in the notes only.")
prelim(4086, "its setting was changed")

# 8
r("pm1", "correct-cell", "--table", "evidence_population_match", "--row", "session_2026-12-24-resea-REF-01194-DEAF", "--set", "sample_size=38", "--set", "mismatch_note=People with implants of one maker; nobody with hearing aids alone. The paper does not say what languages they use or whether any of them signs. The 17 hearing people are the comparison group and are not counted in the sample. A simulated hall and steady noise, not a real room with voices.", "--reason", C(8) + "the sample counted the hearing people, and the note said more than the paper does.")
r("pm2", "correct-cell", "--table", "evidence_population_match", "--row", "session_2026-12-24-resea-REF-01195-DEAF", "--set", "mismatch_note=Published by an organisation of people with hearing loss; it reports no survey. It names one person who supported it and one who revised it, and does not say whether they are disabled. Deaf people who sign are not addressed.", "--reason", C(8) + "the imprint names two people.")

# 9
issue("title-not-correctable", "scripts/db.py correct-source", "correct-source refuses pub_title of a source without a DOI, and no other verb corrects it", "the title of REF-01195 took in the motto of the association, printed as a sign on every page")
hand("title-not-correctable", "evidence_sources", "ref_id", DC, "pub_title", "Öffentliche Räume hörgerecht gestalten", C(9) + "the cover prints this as the title; 'Taub und trotzdem hören' is the association's motto, a sign in the corner of every page (cover looked at as a picture).")
r("ti", "record-translation", "--source-table", "evidence_sources", "--source-column", "pub_title", "--source-row-id", DC, "--target-language", "EN", "--stage", "judgment", "--text", "Making public spaces fit for hearing", *ME, "--supersedes", 2871)
one = lambda q: sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute(q).fetchone()[0]
r("n95", "amend-source", "--ref-id", DC, "--field", "notes", "--replacement", one("select notes from evidence_sources where ref_id='REF-01195'").replace("ASR A3.7", "ASR 3.7"), "--reason", C(9) + "the brochure prints 'ASR 3.7'.")
r("s222", "correct-cell", "--table", "source_scans", "--row", 222, "--set", "notes=" + one("select notes from source_scans where scan_id=222").split(" || ")[0].replace("ASR A3.7", "ASR 3.7"), "--reason", C(9) + "the brochure prints 'ASR 3.7'.")
issue("mining-note-not-correctable", "scripts/db.py log-mining", "no verb corrects the note of a citation mining once written", "the note on REF-01195 wrote ASR A3.7 where the brochure prints ASR 3.7")
hand("mining-note-not-correctable", "citation_mining", "local_ref_id", "DCIG-01", "notes", one("select notes from citation_mining where local_ref_id='DCIG-01'").replace("ASR A3.7", "ASR 3.7"), C(9) + "the brochure prints 'ASR 3.7'.")

# 10
r("cf7", "update-conflict", "--conflict-id", "CONF-0007", "--evidence", "REF-00468, section 4.3.6: most wheelchair and scooter users could reach above 1220 mm to the side, but a higher limit 'may result in limitations for people of small stature'. The authors would keep 1220 mm. The report does not say whether anybody of small stature was among those tested, and gives no figure for them.")
prelim(4133, "its note says that no person of small stature was tested as such; the report does not say whether any was")

# 11
setting(120, "ramp with a run of not more than 6000 mm between level landings; a rise of 175 mm or less may be steeper (Table 4)", C(11) + "Table 4 allows steeper slopes for small rises, and clause 4.6.2.1 sends ramps to it.")
prelim(120, "its setting was changed")
setting(149, "main accessible route of every building not named in the row above it in Table 3; the Code says 'all other uses'", C(11) + "the examples in brackets were not in the Code's table.")
prelim(149, "its setting was changed")

# 12, 13
r("g953", "amend-gap", "--gap-id", "GAP-953", "--append-note", "The six searches used one general web search engine and long strings of words; no German index of scholarly work was asked. They cannot show that nothing exists.")
r("g954", "amend-gap", "--gap-id", "GAP-954", "--append-note", "Thin, not proven absent: the five searches used one general web search engine and long strings of words, were judged from titles, and no German index of scholarly work was asked. The study gives no figure for 350 ms; it says in words that speech was already harder to understand at the short echoes tested (350 and 500 ms), for implant users and hearing people about alike. No echo between none and 350 ms was tested. The study is held as grey until the owner answers OD-182.")
r("gneed", "add-gap", "--category", "ST", "--priority", "P3", "--section", "access_needs", "--description", "The list of access needs has none for sound that can be understood. Figures on echo, noise and speech for people who listen with hearing aids or implants are filed under A-NOSOUND, which says 'Never carry meaning in sound alone', another thing. A page ordered by need would show them in the wrong place. All rows on reverberation time that name a need are filed so, in earlier runs too. A new need is for the owner to approve.")
r.end()
