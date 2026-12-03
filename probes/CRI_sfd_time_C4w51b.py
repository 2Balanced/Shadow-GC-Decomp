import itertools
SCORE = ["fn_803FCD2C"]
OLD = """    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);"""
T = ["tc->m * 1800000", "tc->h * 108000000", "tc->s * 30000", "(tc->f + tc->f_18) * 1000", "tc->half * 500"]
REPL = {}
for p in itertools.permutations(range(5)):
    REPL["f" + "".join(map(str, p))] = [(OLD, "    *t = " + " + ".join(T[i] for i in p) + ";")]
