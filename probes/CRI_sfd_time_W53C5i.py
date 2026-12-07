import itertools
SCORE = ["fn_803FCB28"]
OLD = "    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +\n         tc->half * 500;\n"
T = ["tc->h * (3600 * r - 108)", "tc->m * (60 * r - 2)", "tc->m / 10 * 2", "tc->s * r", "tc->f_18", "tc->f"]
def trees(xs):
    if len(xs) == 1:
        yield xs[0]; return
    for i in range(1, len(xs)):
        for a in trees(xs[:i]):
            for b in trees(xs[i:]):
                yield "(" + a + " + " + b + ")"
REPL = {}
for p in itertools.permutations(range(6)):
    q = [T[i] for i in p]
    for j, e in enumerate(trees(q)):
        REPL["t%02d_" % j + "".join(map(str, p))] = [(OLD, "    *t = %s * 1000 + tc->half * 500;\n" % e)]
