import itertools
SCORE = ["fn_803FCD2C"]
F = """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 30000;
    *unit = rate;
}
"""
FORMS = {
 "a": ["tc->h * 3600 * r", "tc->m * 60 * r", "tc->s * r", "(tc->f + tc->f_18) * 1000", "tc->half * 500"],
 "b": ["r * 3600 * tc->h", "r * 60 * tc->m", "r * tc->s", "(tc->f + tc->f_18) * 1000", "tc->half * 500"],
 "c": ["tc->h * (r * 3600)", "tc->m * (r * 60)", "tc->s * r", "(tc->f + tc->f_18) * 1000", "tc->half * 500"],
}
REPL = {}
for k, T in FORMS.items():
    for p in itertools.permutations(range(5)):
        e = " + ".join(T[i] for i in p)
        REPL[k + "".join(map(str, p))] = [(F, """static inline void TcConvK(s32 r, SfdTc *tc, s32 *t, s32 *unit) {
    *t = %s;
    *unit = r;
}

void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(30000, tc, t, unit);
    *unit = rate;
}
""" % e)]
