import subprocess,re,sqlite3,os
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
def run(*a):
    r=subprocess.run(["python3","scripts/db.py",*a,"--session",STEM],capture_output=True,text=True); o=r.stdout+r.stderr
    ok=r.returncode==0
    m=re.search(r'"extraction_id": (\d+)',o)
    print("OK " if ok else "REF",a[0],a[1:4],(m.group(1) if m else ""),"" if ok else o[-260:].replace("\n"," "))
    return o
c=sqlite3.connect(os.environ['GUIDEBOOK_DB_PATH'])
# F1
run("amend-search","--exec-id","241","--append-note","Adversarial finding F1: the Finlex Swedish payload a12898aa0af77e0a.html DOES carry the decree 241/2017 text inside its script JSON (2 § 2 mom. including fem procent, åtta procent, 500 millimeter). The statement that it carries no statute text was wrong. The decree is already held as REF-01017 and the ministry guidance REF-01047 restates it in boxes.")
# F2 echo
Q="De förpliktande bestämmelserna i MBL och tillgänglighetsförordningen har här samlats i rutor med mörkad bakgrund."
for f,t in ((293,80),(303,80),(294,250)):
    run("relate-extraction","--from",str(f),"--relation","derived_from","--to-extraction",str(t),"--stated","named","--quote",Q,"--cross-source","REF-01047 reproduces decree 241/2017 2 § 2 mom. in its shaded boxes (preface section 1.1); REF-01017 holds the decree itself, so the two rows are one constraint, not two.","--notes","Echo per the owner's presume-an-echo ruling OR-19: count REF-01047 rows 293, 294 and 303 with REF-01017 rows 80 and 250 as one.")
# F7 lens
for e in (283,285,287,300,301,294):
    for (lid,) in c.execute("select link_id from extraction_lens_links where extraction_id=? and icf_code='d445' and retired_at is null",(e,)):
        run("retire-lens-link","--link-id",str(lid),"--reason","Adversarial finding F7: d445 is hand and arm use; the link's own reason names moving around using equipment, which is d465.")
    run("add-lens-link","--extraction-id",str(e),"--icf","d465","--basis","context","--basis-text","ramp","--basis-reason","the clause limits a ramp's run or rise, so it governs moving around using equipment")
for e in (282,284,286,288,289,293,303):
    run("add-lens-link","--extraction-id",str(e),"--needs","A-EFFORT","--basis","context","--basis-text","ramp gradient","--basis-reason","parameter 3's direction rationale ties a steeper gradient to sustained effort; the paired run row already carries A-EFFORT")
# F4 more figures
def ex(ref,par,val,unit,claim,loc,jur,setting,comp,sec,para,bt,reason,icf="d465",need="A-REACH"):
    cmd=["add-extraction","--ref-id",ref,"--parameter-id",str(par),"--identity","MOB","--icf",icf,"--needs",need,"--lens-basis","context","--lens-basis-text",bt,"--lens-basis-reason",reason,"--claim-type","numerical","--claimed-value",val,"--claimed-unit",unit,"--claim-text",claim,"--source-section",loc,"--jurisdiction",jur,"--setting",setting,"--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",comp,"--relation","none","--locator-scheme","section","--loc-section",sec]
    if para: cmd+=["--loc-paragraph",para]
    return run(*cmd)
W="REF-01046";F="REF-01047"
r="the clause states a width or space, so moving around using equipment"
ex(W,4,"1.5","m","un cheminement permanent est libre de tout obstacle sur une largeur minimale de 1,5 mètre","RGB art. 415/16, 1°","BE","pavements and public spaces serving the buildings",">=","Article 415/16","1°","largeur minimale",r)
ex(W,4,"1.2","m","la largeur minimale peut être réduite à 1,2 mètre pour autant qu’aucun autre obstacle ne soit présent à moins de 1,5 mètre","RGB art. 415/16, 2°","BE","pavement route at an obstacle no longer than 50 cm",">=","Article 415/16","2°","largeur minimale",r)
ex(W,5,"1.5","m","un palier de repos horizontal pourvu d’une aire de manœuvre de 1,5 mètre est obligatoire","RGB art. 415/1, 4°","BE","rest landing at the end of a sloped section",">=","Article 415/1","4°","aire de manœuvre",r)
ex(W,9,"90","cm","la porte éventuelle, automatique et coulissante, présente un libre passage de 90 centimètres minimum","RGB art. 415/5, 5°","BE","automatic sliding lift door",">=","Article 415/5","5°","libre passage",r)
ex(F,5,"1500","mm","Dessutom ska det i tamburen och köket i bostäder som är avsedda för serviceboende eller för stödboende för personer med nedsatt rörelse- eller funktionsförmåga finnas ett vändutrymme motsvarande en cirkel med en diameter på minst 1 500 millimeter.","Tillgänglighetsförordningen 6 §, 3 mom.","FI","hall and kitchen of a service or supported dwelling",">=","6 §","3 mom.","vändutrymme",r)
# gaps
G=[("AUDT","P2","Batch 2 of session_2026-12-06-ccr-806a116d-ef0v1t: scan 72 for REF-01047 records pages_read 49 of 49 with method full-read while text_scope is partial and the notes say pages 11-24 were read; extractions 293-299 and 303 carry extraction_method full-read. No verb amends a scan or a method. Read pages 1-10 and 25-49 and re-scan; trust the notes, not pages_read.",3),
("AUDT","P2","Batch 2: figures in the read text not extracted: REF-01046 arts 415/15 (90 cm), 415/5 2, 415/11-415/14 (1.5 m rotation), art. 414 par.2 (90 cm, 120 cm); REF-01047 recommended door widths 800/850/900 mm (lines 689-690, 972), lift-door turning 1500 mm (973-974), ramp width 900 mm (447, 533), 1 000 mm total height-difference cap (450), 5 percent outdoor route (439), 'outdoor ramp over 5 percent only if kept as indoors' (453-454). Row 303's setting omits that proviso and the exceptional framing.",None),
("AUDT","P3","Batch 2: harm and insufficiency statements in REF-01047 reached no row: ramp over 5 percent unsuitable above 1 m rise because wheelchair propulsion becomes very heavy (lines 571-573); curved ramp very demanding (534-536); minimum lift car cannot turn a wheelchair (963-965). Needs an insufficient relation or a harm_finding row.",None),
("AUDT","P3","Batch 2: tier and currency. REF-01047 is T5 guidance but every extracted figure is binding decree text (T6); REF-01046 is cited as AGW 25 Feb 1999 though the payload shows 2001 amendments and the 2025 Walloon fiche (3c91dda447956be9.pdf, no candidate row) cites the provisions as the Guide Régional d'Urbanisme under the CoDT; code_currency_status is NULL. Settings on rows 296-298 are truncated or follow the Finnish original (15 m interval) rather than the Swedish text.",None),
("AUDT","P3","Batch 2: observations missing for TERM-091 (longueur maximale, REF-01046), TERM-002 (largeur minimale, REF-01046 and REF-01047), TERM-061 (hauteur minimale); adjudication 117 cites GAP-070 for landing length though GAP-070 concerns rise; adjudication for höjdskillnad names TERM-095 although the same word also names the 1 000 mm total difference; population-match note for REF-01047 says reduced mobility only though the text also names reduced sight. Searches 241-244 priors were written after results; exec 243 rests on an HTTP 429 with no payload.",None)]
for cat,p,d,par in G:
    run("add-gap","--category",cat,"--priority",p,"--description",d,"--skill","run-pipeline","--section","ramp second batch","--jurisdiction","BE" if "REF-01046" in d[:80] else "FI",*(["--parameter",str(par)] if par else []))
