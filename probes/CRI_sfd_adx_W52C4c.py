SCORE = ["fn_803EDD18"]
A = "    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
REPL = {}
REPL["base"] = []
REPL["r1"] = [(A, "    work->adxt = adxt;\n    work->sj = sj;\n    hn->cb = &hn->cbtab;\n")]
REPL["r2"] = [(A, "    work->sj = sj;\n    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n")]
REPL["r3"] = [(A, "    hn->cb = &hn->cbtab;\n    work->adxt = adxt;\n    work->sj = sj;\n")]
