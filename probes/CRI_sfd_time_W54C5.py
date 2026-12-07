import itertools
SCORE = ["fn_803FCC30", "fn_803FCBAC", "fn_803FCB28"]
OLD = "    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +\n         tc->half * 500;\n"
T = ["tc->h * (3600 * r - 108)", "tc->m * (60 * r - 2)", "tc->m / 10 * 2", "tc->s * r", "tc->f_18", "tc->f"]
REPL = {"base": []}
for p in itertools.permutations(range(6)):
    body = "    s32 v;\n    v = %s;\n" % T[p[0]] + "".join("    v += %s;\n" % T[i] for i in p[1:])
    REPL["a" + "".join(map(str, p))] = [(OLD, body + "    *t = v * 1000 + tc->half * 500;\n")]
