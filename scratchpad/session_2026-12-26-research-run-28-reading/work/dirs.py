"""Two directions that the guide states. Resumable: dir_ids.json."""
from lib import *
r = Run("dir_ids"); d = ["--dry-run"] if sys.argv[1:] == ["dry"] else []
for p, why in ((48, "The guide says that the dimensions of the clear passage and of the manoeuvring spaces must be increased because of the space that a wheelchair and its operation take up (page 13), and says the same for people who walk with an aid and people who do not see: more room serves more people."),
               (96, "The guide says that wheelchair users need a wider or longer parking place than normal, because they put the wheelchair beside the driver's seat or ride into the car from behind (page 51).")):
    a = ["set-parameter-direction", "--parameter-id", p, "--direction", "higher_is_better", "--ref-id", "REF-01254", "--rationale", why]
    if d: print(p, *call([*map(str, a), "--session", S, "--dry-run"]))
    else: r(p and str(p), *a)
if not d: r.end()
