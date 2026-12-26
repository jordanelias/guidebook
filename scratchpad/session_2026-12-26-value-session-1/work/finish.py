from lib import *
r = Run("finish_ids"); m = "scripts/migrations/data_20261226080237_2026-12-26-value-session-1.sql"
for f in (1004, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015): r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "REPAIRED", "--ref", m)
for f in (1005, 1006): r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "PROVISIONAL-DISPUTED", "--reason", "Accepted, not disputed, and not mended here: the engine takes the figure from the strongest kind of source alone, no value may be typed, and code is not changed in a session of rows. It stands in the register as GAP-1137, and beside each answer shown in plain words")
r("close", "close-adversarial-pass", "--pass-id", 48); r.end()
