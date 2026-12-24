"""The searches of this run in the order they ran. The prior expectation of each is read from the ledger line that planned it, so it is the one written before the search. Resumable: search_ids.json."""
import shlex
from lib import *
from show import results
import os
os.chdir(R); r = Run("search_ids"); L = "retrieval-log/" + S + "/"
plans = {}
for line in open(f"scratchpad/{S}/commands.jsonl", encoding="utf8"):
    c = json.loads(line).get("command") or ""
    for m in re.finditer(r"--query-text '([^']*)' --prior-expectation '([^']*)'", c): plans.setdefault(m.group(1), m.group(2))
B = "https://search.brave.com/search?q="; O = "https://api.openalex.org/works?search="; DE = "&filter=language:de&per-page=25"; D = "https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&recordSchema=oai_dc&maximumRecords=25&query="
R429 = "The engine answered HTTP 429 (too many requests), each time it was asked; no result list came back. The stratum was searched in another index."
Q = [  # key, engine, stratum, query, artefact, note / failure, extra
 ("bing", "web", "co1", 'https://www.bing.com/search?q=Gefälle+Rampe+Rollstuhlfahrer+Selbstvertretung+Erfahrungen+partizipativ+"Menschen+mit+Behinderungen"&setlang=de&cc=DE', None, "FAIL The engine answered with news pages that have nothing to do with the query, as it does to automated clients; no result list for the query came back.", []),
 ("co1", "web", "co1", B + "Gefälle+Rampe+Rollstuhlfahrer+Selbstvertretung+Erfahrungen+partizipativ", "c4b56e6fcfddbe25.html", "As expected in part: 20 pages, nearly all of dealers, advice sites and magazines that repeat 6 percent and contradict one another above it; no co-produced work and no association. One Swiss news item in which a wheelchair user says that portable ramps are not the best solution.", []),
 ("sr0", "openalex", "sr_meta", O + "Gefälle+Rampe+Rollstuhl+Übersichtsarbeit&per-page=25", "e63e222aeb040aac.json", "Nothing. All four words were required, one of them a term of method that German titles seldom carry: a fault of the query, not an absence; asked again with two words.", ["--absence-class", "query_shape_failure"]),
 ("dnbcl", "dnb", "clinical", D + "WOE=Gefälle and WOE=Rollstuhl", "857a40b72fe74cf3.xml", "Nothing in the German national library's catalogue, whose word index covers titles and short descriptions: no book, thesis or report is described by both words.", ["--absence-class", "genuine_absence", "--gap-id", "GAP-676"]),
 ("b_sr", "web", "sr_meta", B + "Gefälle+Rampe+Rollstuhl+systematische+Übersichtsarbeit+Literaturrecherche+Studienlage", None, "FAIL " + R429, []),
 ("sr", "openalex", "sr_meta", O + "Gefälle+Rollstuhl&per-page=25", "90cc18eeda9554b8.json", "As expected: no review. The index searches whole texts, so many of the 139 records name both words in passing; the first page was read. Three Wismar audits of public buildings with ramps, and a Zurich review of pedestrian movement of 1993, were staged.", []),
 ("b_se", "web", "standard_eb", B + "Gefälle+Rampe+Rollstuhl+Forschungsbericht+Untersuchung+Grundlagen+Normung+barrierefreies+Bauen", None, "FAIL " + R429, []),
 ("b_co2", "web", "co2", B + "Gefälle+Rampe+Ergotherapie+Rollstuhlversorgung+Leitlinie+Empfehlung+Rollstuhltraining", None, "FAIL " + R429, []),
 ("b_cl", "web", "clinical", B + "Gefälle+Rollstuhl+Kraftaufwand+Messung+Probanden+Dissertation+Greifreifen+Steigung", None, "FAIL " + R429, []),
 ("b_code", "web", "code", B + "Gefälle+Rampe+höchstens+Landesbauordnung+Barrierefreiheit+Verordnung+Prozent", None, "FAIL " + R429, []),
 ("che", "web", None, "Untersuchungsbericht Rollstuhlsicherheit Bahnperrons in Längsneigung Bundesamt für Verkehr", None, "WebSearch returns one page and no total. The search page gave the old address and the office's page of studies, which holds the report at a new address and an addendum of 2023; both were retrieved from there and admitted.", ["n", 10, "--origin", "incidental"]),
 ("se", "openalex", "standard_eb", O + "Gefälle AND Rampe AND (barrierefrei OR Barrierefreiheit)" + DE, "ba7d87ee2309c6ea.json", "Better than expected: beside theses that restate DIN 18040, a peer-reviewed paper from Bochum on street slopes as barriers, admitted, and a Berlin thesis on libraries with a ramp too steep to use alone, staged.", []),
 ("co2", "openalex", "co2", O + "Gefälle AND Rollstuhl AND (Ergotherapie OR Physiotherapie OR Rollstuhltraining)" + DE, "e99755ad16edb71e.json", "As expected: no professional guideline; 25 records, medical theses and annual reports that hold the words in passing.", []),
 ("cl", "openalex", "clinical", O + "Gefälle AND (Rollstuhlfahrer OR Rollstuhlnutzer OR Handrollstuhl) AND (Kraft OR Kraftaufwand OR Herzfrequenz)" + DE, "740f96176d2cbe5f.json", "No measurement of effort on a slope. Nothing that the earlier pages of this run had not shown, apart from works that hold the words in passing.", ["--gap-id", "GAP-676"]),
 ("sp_code", "startpage", "code", "https://www.startpage.com/do/search?query=Gefälle Rampe höchstens Landesbauordnung Barrierefreiheit Verordnung", None, "FAIL The engine refused access to an automated client; no result list came back.", []),
 ("dnbco1", "dnb", "co1", D + "WOE=Gefälle and WOE=barrierefrei*", "0c9999d56c1fe3c0.xml", "Nothing in the German national library's catalogue under both words.", ["--absence-class", "genuine_absence"]),
 ("code", "openalex", "code", O + 'Gefälle AND Rampe AND (Bauordnung OR Musterbauordnung OR "DIN 18040")' + DE, "675d49a544f8beff.json", "As expected: works that quote DIN 18040 or an Austrian code, no code itself. Nothing new on ramp slope in Germany.", []),
 ("b_code2", "web", "code", B + 'Gefälle+Rampe+Bauordnung+barrierefrei+"nicht+mehr+als+6"', None, "FAIL " + R429, []),
 ("w_code", "web", "code", "Gefälle Rampe höchstens 6 Prozent Landesbauordnung Verordnung barrierefreies Bauen Paragraph", None, "WebSearch returns one page and no total, and leaves no list that can be saved, so this search does not count towards the stopping rule. No ordinance text; Austrian codes, guidance of Lower Saxony and of an accident insurer. The leads for Germany are staged.", ["n", 17]),
 ("w_co1", "web", "co1", "Gefälle zu steil Rampe Rollstuhlfahrer berichten Behindertenbeirat Stellungnahme Prozent", None, "WebSearch returns one page and no total, and leaves no list that can be saved, so this search does not count towards the stopping rule. By its summary, a newspaper reports the disability commissioner of Markdorf unable to climb a ramp signed 13 percent; a flyer of Nuremberg's disability council was also returned. Both staged, neither read.", ["n", 16, "--harm-finding", "1"]),
 ("code2", "openalex", "code", O + "Gefälle AND rollstuhlgerecht AND (Verordnung OR Norm OR Vorschrift)" + DE, "bf3961e7f57520d2.json", "Nothing new: six records, three of them the audits and the thesis already staged.", []),
 ("epmc", "europepmc", "clinical", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(Gefälle OR Steigung OR Rampe) AND Rollstuhl AND LANG:ger&format=json&pageSize=25", "a255f5b25c4b4b76.json", "As expected: three records, none on propulsion or slope.", ["--gap-id", "GAP-676"]),
 ("co12", "openalex", "co1", O + "Gefälle AND Rampe AND Rollstuhl AND (Selbsthilfe OR Mitforschende OR partizipativ OR Selbstvertretung)" + DE, "3fce72b9d8b75227.json", "As expected: two records, both met before, neither about ramps.", []),
]
if __name__ == "__main__":
    for k, eng, st, q, art, note, x in Q:
        fail = note.startswith("FAIL "); found = shown = 0; x = list(x)
        if art: found, o = results(L + art); shown = len(o)
        if "n" in x: i = x.index("n"); found = shown = x[i + 1]; del x[i:i + 2]
        r(k, "log-search", "--parameter", 3, "--language", "DE", "--jurisdiction", "CHE" if k == "che" else "DEU", "--engine", eng, "--depth-method", "scoping", *(["--target-evidence-type", st] if st else []), *(["--form-id", 6] if k != "che" else []),
          "--query-text", q, "--prior-expectation", plans[q], "--results-found", found, "--results-screened", shown, *(["--deferred-reason", note[5:]] if fail else ["--findings-note", note]), *(["--result-artefact", L + art] if art else []), *x)
    r.end()
