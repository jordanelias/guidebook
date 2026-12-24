"""The two admissions of this run. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); C = ["--url-accessed", "2026-12-24", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "NO", "--lang-detection-method", "native_title_verified", "--metadata-quality", "AUTHOR-TITLE-ONLY", "--jurisdiction", "NOR", "--source-type", "guideline", "--evidence-type", "standard_eb", "--scope", "national"]
r("A", "add-source", *C, "--year", 2012, "--title", "Toalett og bad - detaljer som teller", "--author", "corp|Norges Handikapforbund", "--institution", "Norges Handikapforbund", "--pages", 8, "--url", "https://nhf.no/_service/537469/download/id/1969899/name/Toalett-og-bad-pdf.pdf", "--slug", "accessible-bathroom-and-grab-bar", "--local-ref-id", "NO-01")
r("B", "add-source", *C, "--year", 2024, "--title", "Veileder i universell utforming", "--author", "corp|Norges Døveforbund", "--institution", "Norges Døveforbund", "--pages", 4, "--url", "https://www.doveforbundet.no/content/uploads/2024/01/Veileder-UU_NDF.pdf", "--slug", "deaf-spatial-design", "--local-ref-id", "NO-01")
r.end(); print(r.d)
