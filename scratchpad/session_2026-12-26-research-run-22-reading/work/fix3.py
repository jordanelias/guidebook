from lib import *
r = Run("fix3_ids"); w = "Put back as it stood before this session: the critic's pass 29, finding 604, had decided it, and this run's second reader says the opposite; the run's adjudicator decides."
r("a", "amend-extraction", "--extraction-id", 1725, "--field", "root_ref_id", "--clear", "--reason", w)
r("b", "amend-extraction", "--extraction-id", 1725, "--field", "echo_of", "--value", "NS 11001-1:2009", "--reason", w)
r("c", "amend-extraction", "--extraction-id", 1725, "--field", "root_type", "--value", "untraced", "--reason", w)
r.end()
