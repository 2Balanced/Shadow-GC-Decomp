import itertools
SCORE = ["fn_803FCB28"]
F = """void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * 215892 + (tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}
"""
T = ["tc->h * 215892", "tc->m * 3598", "tc->m / 10 * 2", "tc->s * 60", "tc->f_18", "tc->f"]
REPL = {}
for p in itertools.permutations(range(6)):
    e = " + ".join(T[i] for i in p)
    REPL["p" + "".join(map(str, p))] = [(F, """void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (%s) * 1000 + tc->half * 500;
    *unit = rate;
}
""" % e)]
    REPL["q" + "".join(map(str, p))] = [(F, """void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->half * 500 + (%s) * 1000;
    *unit = rate;
}
""" % e)]
