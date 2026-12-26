"""The one direction this run sets. Resumable: direction_ids.json."""
from lib import *
r = Run("direction_ids")
r("p54", "set-parameter-direction", "--parameter-id", 54, "--direction", "contested", "--ref-id", "REF-01264", "--rationale", "For wheelchair users who move over sideways, an Italian association of people with a stoma says that the higher the bowl, the harder the transfer, and that the feet no longer touch the floor (REF-01264, pages 148 to 152). For people who find it hard to sit down and get up it lets the seat be raised, and the British guidance says that some wheelchair users and some disabled people who walk find a seat of standard height difficult to use and asks for 480 mm (REF-00992). The two groups pull opposite ways (CONF-0013).")
r.end()
