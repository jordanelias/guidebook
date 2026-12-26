"""Writes the adjudicator's hand-back files: qc_dispositions.json, qc_rows.json, qc_rows_links.json."""
from export import *
D = {
1130: ("REPAIRED", "Right. The ten answers are withdrawn on the working copy with the others, and all are worked out again after this control, so that each accounts for every figure held."),
1131: ("REPAIRED", "Right. Both sources now record that no DOI is to be had for them (a public body's documents whose own pages name none)."),
1132: ("REPAIRED", "Right. Each quantity was read against the American study. For 45 figures it says nothing of the thing (among them edge protection, floor slope, parking, changes in level, showers without a rim, revolving and sliding doors): their links now stand without a source and with a reason of their own. The study measured the floor space, turning, reach and knee room of wheelchairs and the use of doors, and speaks of corridors, landings, lifts and counters; for those it stays. One link of a cross slope lost the Norwegian test, which was made on slopes along the way."),
1133: ("PROVISIONAL-DISPUTED", "The setting of the 900 mm says that it is a toilet door, and the question beside the answer says so first. A condition was tried on a trial copy: the software then shows at least 860 mm, a narrower door that its own source shows to stop the widest wheelchairs. Nothing held says that a wheelchair needs less room at a toilet door than at another. The Brussels guide itself gives entrance and inside doors different widths; the Norwegian drawing makes no such difference. That 900 mm also shows as a most value is a fault of the software (GAP-1138)."),
1134: ("REJECTED", "As findings 1050, 1063, 1078 and 1100. The mark speaks of the sources that govern the value, and the critic found all of them verified. The study of 2009 stands openly in the question beside the answer. The hand change is logged; that the software sets the mark again is GAP-1144."),
1135: ("REPAIRED", "Right in part. The working paper of the Belgian Disability Forum is now a lead, with the dead address and the Internet Archive's empty answer. The note on the Leuven sheet no longer gives the number of sources as its reason: the sheet holds no measure. The rule on what to search first asks for the searches, and those were run before anything was admitted."),
1136: ("REPAIRED", "Right. The note on search 678 now says that the empty result shows little and that the council is to be asked for by name."),
1137: ("REJECTED", "The record does not rest on the new attempt. It rests on the seven routes that failed in September and the owner's ruling of 2026-09-25 to give up for now what cannot be had from anywhere; the new attempt is told as it was."),
1138: ("REPAIRED", "Right. The setting of 988 now ties the limit of 20 people to the narrowing at doors and names the limit of 5 people for fittings. The figure stands."),
1139: ("REPAIRED", "Right. Question 18 is closed and asked again as question 21 with both results: pushing 44 against 6 percent, pulling 18 against 11."),
1140: ("REPAIRED", "Right. The title is now the heading of the saved page, and the cell for pages is empty; both by hand, since no verb does it. The English title was written again."),
1141: ("REPAIRED", "Right for all three; they are now narrower than their terms. So is a fourth, the vertical platform lift."),
1142: ("REPAIRED", "Right. The rule of West Flanders has a relation of its own (1116)."),
}
json.dump({str(k): dict(disposition=a, reason=b) for k, (a, b) in D.items()}, open(W + "/qc_dispositions.json", "w"), ensure_ascii=False, indent=1)
still = [x[0] for x in c.execute("select extraction_id from source_value_extractions where created_by_session=? and retired_at is null and extraction_status='preliminary'", (S,))]
rows = sorted({*still, 988, 8560, 8690, 8716}); json.dump({"rows": [one(i) for i in rows]}, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=0)
ln = sorted({int(k[2:].split(".")[0]) for k in json.load(open(W + "/qc_ids.json")) if k.startswith("nl")}); json.dump({"rows": [one(i) for i in ln]}, open(W + "/qc_rows_links.json", "w"), ensure_ascii=False, indent=0)
print("still preliminary", still, "rows", rows, "links", len(ln))
