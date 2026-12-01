SCORE = ["fn_803FB4C0"]
A = "    out->t = -1;\n    recs = SFD_PTS(hn, idx).buf;\n"
REPL = {}
REPL["a"] = [(A, "    recs = SFD_PTS(hn, idx).buf;\n    out->t = -1;\n")]
REPL["b"] = [(A, "    out->t = -1LL;\n    recs = SFD_PTS(hn, idx).buf;\n")]
REPL["c"] = [(A, "    out->t = (s64)-1;\n    recs = SFD_PTS(hn, idx).buf;\n")]
REPL["d"] = [(A, "    *(s64 *)out = -1;\n    recs = SFD_PTS(hn, idx).buf;\n")]
