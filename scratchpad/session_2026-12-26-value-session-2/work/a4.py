"""Turning circle: three figures recorded as exact that are least values by the words of their source. Resumable: a4_ids.json."""
from lib import *
r = Run("a4_ids")
for i, w in ((1584, "'un espace d'usage ... avec un espace de manœuvre de diamètre de 1,50 est conseillé': the toilet room is to hold a free space of that size"), (1593, "'prévoir à l'intérieur de la chambre un espace de manœuvre d'un diamètre de 1m50': the bedroom is to hold a free space of that size"), (1595, "'à l'intérieur de la salle de bain prévoir selon vos besoins un espace de manœuvre ... équivalent à 1m50 de diamètre': the bathroom is to hold a free space of that size")):
    r(f"c{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", ">=", "--reason", "Value session 2: " + w + ", and a larger room holds it too; by the test of the owner's statement of 2026-11-14 the wording sets a floor, not a point and not a ceiling")
r.end()
