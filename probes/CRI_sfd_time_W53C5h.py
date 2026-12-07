import itertools
SCORE = ["fn_803FCB28"]
OLD = "    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +\n         tc->half * 500;\n"
T = ["tc->h * (3600 * r - 108)", "tc->m * (60 * r - 2)", "tc->m / 10 * 2", "tc->s * r", "tc->f_18", "tc->f"]
REPL = {}
for p in itertools.permutations(range(6)):
    q = [T[i] for i in p]
    for k in (2, 3, 4, 5):
        # group a prefix of length k in parentheses, then the rest
        e = "(" + " + ".join(q[:k]) + ") + " + " + ".join(q[k:])
        REPL["g%d_" % k + "".join(map(str, p))] = [(OLD, "    *t = (%s) * 1000 + tc->half * 500;\n" % e)]
        e2 = " + ".join(q[:6-k]) + " + (" + " + ".join(q[6-k:]) + ")"
        REPL["s%d_" % k + "".join(map(str, p))] = [(OLD, "    *t = (%s) * 1000 + tc->half * 500;\n" % e2)]
