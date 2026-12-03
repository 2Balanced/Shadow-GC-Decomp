import itertools
SCORE = ["fn_803FCD2C"]
OLD = """    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);"""
T = ["tc->m * 1800000", "tc->h * 108000000", "tc->s * 30000", "(tc->f + tc->f_18) * 1000", "tc->half * 500", "(tc->f_18 + tc->f) * 1000"]
REPL = {}
for p in itertools.permutations(range(5)):
    q = [T[i] for i in p]
    REPL["a" + "".join(map(str, p))] = [(OLD, "    *t = " + q[0] + " + (" + " + ".join(q[1:]) + ");")]
    q2 = [T[5] if i == 3 else T[i] for i in p]
    REPL["g" + "".join(map(str, p))] = [(OLD, "    *t = " + " + ".join(q2) + ";")]
