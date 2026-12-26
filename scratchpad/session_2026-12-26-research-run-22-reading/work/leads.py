from lib import *
r = Run("lead_ids"); ex = json.load(open(W + "/search_ids.json")); JM = "jurisdiction-matrix-accessibility-standards"
def cand(k, s, title, loc, tier, notes):
    r(k, "add-candidate", "--exec-id", ex[s]["exec_id"], "--found-under-slug", JM, "--suggested-slug", JM, "--disposition", "PENDING-VERIFICATION", "--title", title, "--locator", loc, "--locator-status", "UNVERIFIED", "--tier-guess", tier, "--notes", notes, "--surfaced-in", ex[s]["art"], "--surfaced-quote", loc)
cand("n1", "i1", "Submission of the International Disability Alliance on accessibility, 2010 (title from the address)", "https://www.bayefsky.com/general/crpd_dod_access_ida_2010.pdf", 2, "Not read. By its address, a paper for the United Nations committee's day of discussion on the right to access, 2010.")
cand("n2", "i2", "Article 10.5014/ajot.2022.76S3001 of the American Journal of Occupational Therapy (the list gives no title)", "https://sage.cnpereading.com/doi/10.5014/ajot.2022.76S3001", 5, "Not read. Perhaps an official document of the American association of occupational therapists: by its number it stands in a supplement of 2022.")
cand("n3", "i3", "ISO 21542:2021, free sample", "https://cdn.standards.iteh.ai/samples/iso/iso-21542-2021/670ac0c973f048e2a5f02355c8d93ffc/iso-21542-2021.pdf", 4, "Not read. A sample of the edition in force; the whole standard is sold. The same list names a file of the edition of 2011 on a university's site, which is superseded and was not opened.")
r.end()
