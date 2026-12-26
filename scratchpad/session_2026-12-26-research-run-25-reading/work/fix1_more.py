GONE.update({7979: "its quote began in the middle of a word; written again", 8036: "its quote covered only the ramps on paths; written again with the whole passage"})
for i in (22, 23): SKIP.add((i, "setting"))   # locked by live answers: recompute.py sets them when the answers are retired
for i in (7970, 7974, 7980, 7991): SKIP.add((i, "english"))
