"""Vocabulary of this run through db.py: one NEW provision, and phrases of the three sources that name a held term (the first Portuguese forms, and the first French ones of the European Union). Quotes come from the rows, by tag, or are given in XT. Resumable: term_ids.json."""
from lib import *
from quotes import *
RS = {x[0] if n != "rows_g" else "g." + x[0]: (ref, x[2], x[1]) for n, ref in (("rows_g", GF), ("rows_d", DF), ("rows_p", PT)) for x in rows(n)}
XT = {"x.bp": ("des bandes podotactiles d’éveil de vigilance doivent être installées avant la première marche descendante.", "2.4.3"), "x.dw": ("Les portes doivent avoir une largeur libre utile d’au moins 90 cm", "2.4.5"),
 "x.ch": ("La combinaison de toutes les parties du cheminement libre d’obstacles", "2.4.2"), "x.sl": ("Le caractère antidérapant est un paramètre de la seconde catégorie.", "2.3.6"), "x.hh": ("La hauteur des mains courantes est un paramètre de la 2de catégorie.", "2.4.3"),
 "x.li": ("En l’absence d’ascenseurs, des rampes doivent être installées", "2.4.3"), "x.st": ("Les escaliers situés sur les cheminements libres d’obstacles", "2.4.3"), "x.wc": ("Les caractéristiques d’une toilette accessible en fauteuil roulant sont des paramètres de la 2de catégorie.", "2.4.7"),
 "x.hl": ("un système d’assistance auditive doté d’une boucle inductive", "2.4.9"), "x.co": ("Les caractéristiques d’un bureau accessible sont des paramètres de la 2de catégorie.", "2.4.9"), "x.lr": ("le contraste visuel est une question de valeurs de réflexion lumineuse différentes ou de luminance différente", "2.3.2"),
 "x.gm": ("Les caractéristiques des repérages d’obstacles transparents sont des paramètres de la 2de catégorie.", "2.4.6"), "x.gd": ("équipées de bandes de guidage podotactiles", "2.4.2"), "x.lf": ("doivent avoir un faible pouvoir réfléchissant", "2.4.2"), "x.lt": ("Les niveaux d’éclairage dans les zones décrites sont des paramètres de la 2de catégorie.", "2.4.10")}
RS.update({k: (GF, *v) for k, v in XT.items()})
LG = {PT: "PT", DF: "EN", GF: "FR"}; AT = {PT: "instrument", DF: "other_source", GF: "other_source"}
D0 = "A provision, present or absent or described by how it is made; it is not one quantity."
NEW = [("dog", "dog", "relief areas", "relief areas", "V", "A place outdoors, near a station or other building, where an assistance dog can relieve itself.", "circulation", "No term held is about the needs of an assistance dog; the additional space for aids and assistance (TERM-142) is floor beside a person.", ["TERM-142"])]
S1, NW, BR = "SYNONYM", "NARROWER", "BROADER"
EX = [ # tag, phrase, term, type
 ("netd", "percurso acessível", 48, NW), ("scw", "largura dos corredores", 2, S1), ("drw", "largura útil", 21, S1), ("rise6", "inclinação", 1, BR), ("rise6", "desnível", 95, S1), ("rise6", "projecção horizontal", 91, BR), ("rlen", "plataformas horizontais de descanso", 92, S1), ("rhr", "corrimãos", 134, S1), ("sthh", "altura dos corrimãos", 115, S1),
 ("rdi", "diâmetro ou largura das superfícies de preensão", 174, S1), ("hbr", "barras de apoio", 8, S1), ("stw", "escadas", 198, S1), ("stw", "largura dos lanços", 208, S1), ("stri", "espelho", 207, S1), ("sttr", "cobertor", 206, S1), ("ckey", "ascensores", 14, S1), ("ckey", "plataformas elevatórias", 481, S1), ("sgn", "lugares de estacionamento reservados para pessoas com mobilidade condicionada", 27, S1),
 ("pks", "faixa de acesso lateral", 359, S1), ("sgn", "instalações sanitárias de utilização geral acessíveis", 9, S1), ("wch", "altura do piso ao bordo superior do assento da sanita", 177, S1), ("wbh", "altura do piso ao bordo superior do lavatório", 365, S1), ("shw", "bases de duche acessíveis", 189, BR), ("bts", "assento na banheira", 445, S1), ("mrf", "base inferior da superfície reflectora", 369, S1), ("alh", "sistema de aviso", 417, S1),
 ("tap", "monocomando", 191, S1), ("rf", "Alcance frontal", 108, NW), ("rs", "Alcance lateral", 108, NW), ("hd", "altura livre de obstruções", 61, S1), ("grt", "grelhas", 138, S1), ("drt", "ressaltos de piso", 402, S1), ("drt", "soleiras", 107, BR), ("drr", "portas giratórias", 129, S1), ("drr", "torniquetes", 136, S1), ("drd", "portas com duas folhas", 387, S1), ("drb", "barra horizontal fixa", 131, S1),
 ("drf", "força necessária para operar", 5, S1), ("gls", "marcas de segurança", 253, S1), ("cls", "dispositivos de fecho automático", 132, S1), ("aud", "portas de movimento automático", 130, S1), ("lcur", "cortina de luz", 382, NW), ("drg", "dispositivos de operação das portas", 167, NW), ("xtac", "sinalização táctil", 10, S1), ("kerb", "altura do lancil", 172, NW), ("auc", "lugar especialmente destinado a pessoas em cadeiras de rodas", 364, S1), ("auc", "lugar para acompanhante", 385, S1),
 ("hen", "zona de manobra para rotação de 360o", 3, S1), ("fz", "Zona livre", 168, BR), ("pool", "acesso à água", 384, S1), ("pools", "antiderrapante", 263, S1), ("atk", "braille", 221, S1), ("sgn", "sinalização", 28, BR), ("flr", "reflectância", 244, S1), ("upsa", "rampas alternativas", 140, NW), ("shw", "pessoa em cadeira de rodas", 16, S1),
 ("g.cat", "valeur des rampes", 1, S1), ("g.gua", "inscriptions tactiles", 499, S1), ("g.gua", "cartes Braille", 222, S1), ("g.gln", "mains courantes", 134, S1), ("g.hol", "système d’interphone", 497, NW), ("g.glb", "balustrades vitrées", 411, NW), ("x.bp", "bandes podotactiles d’éveil de vigilance", 10, NW), ("x.gd", "bandes de guidage podotactiles", 10, NW), ("x.dw", "largeur libre utile", 21, S1), ("x.ch", "cheminement libre d’obstacles", 48, NW),
 ("x.sl", "antidérapant", 263, S1), ("x.hh", "hauteur des mains courantes", 115, S1), ("x.li", "ascenseurs", 14, S1), ("x.li", "rampes", 89, S1), ("x.st", "escaliers", 198, S1), ("x.wc", "toilette accessible en fauteuil roulant", 9, S1), ("x.hl", "boucle inductive", 6, S1), ("x.co", "bureau accessible", 226, S1), ("x.lr", "contraste visuel", 11, S1), ("x.gm", "repérages d’obstacles transparents", 253, S1), ("x.lf", "faible pouvoir réfléchissant", 139, S1), ("x.lt", "niveaux d’éclairage", 213, S1),
 ("inf", "two-senses principle", 128, S1), ("qui", "quiet rooms", 74, NW), ("seap", "Ischiatic support bench", 52, NW), ("lifz", "platform lift", 481, NW), ("twp", "Tactile walking surface indicators", 10, S1), ("trn", "non-turnstile access point", 136, BR)]
if __name__ == "__main__":
    r = Run("term_ids")
    def obs(key, tag, ph):
        ref, qq, cl = RS[tag]; q, p = find(ref, qq)
        assert ph in q, (tag, ph, q[:200])
        return ref, q, cl, p, r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LG[ref], "--locator", f"{'Anexo, ' if ref == PT else ''}{cl}, PDF p. {p}", "--context-quote", q)
    for key, tag, ph, name, kind, de, dom, why, dis in NEW:
        ref, q, cl, p, o = obs(key, tag, ph)
        if not o: continue
        t = r(key + ".term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", AT[ref], *[y for d in dis for y in ("--distinct-from", d)])
        if t: r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", D0)
    for tag, ph, tgt, ty in EX:
        tgt = f"TERM-{tgt:03d}"; k = f"{tag} {ph}"; ref, q, cl, p, o = obs(k, tag, ph)
        if o and r(k + ".adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ty == S1 else f"; the phrase is {ty.lower()} in sense than the term.")):
            r(k + ".alias", "add-alias", "--term-id", tgt, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", AT[ref])
    r.end()
