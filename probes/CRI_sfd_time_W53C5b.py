SCORE = ["fn_803FCD2C", "fn_803FCD90", "fn_803FCCB4", "fn_803FCDF4"]
INL = """static inline void TcConvK(s32 r, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 60 * r + tc->h * 3600 * r + tc->s * r + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = r;
}

"""
def F(name, k, a, b):
    return ("""void %s(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * %d + (tc->h * %d + tc->s * %d + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = %d;
    *unit = rate;
}
""" % (name, a, b, k, k), """void %s(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(%d, tc, t, unit);
    *unit = rate;
}
""" % (name, k))
D4 = """void fn_803FCDF4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = rate;
}
"""
base = [(D4, INL + D4), F("fn_803FCD90", 24000, 1440000, 86400000), F("fn_803FCD2C", 30000, 1800000, 108000000), F("fn_803FCCB4", 60000, 3600000, 216000000)]
REPL = {"a": base, "b": base[:1] + [(D4, """void fn_803FCDF4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(rate, tc, t, unit);
}
""")] + base[1:]}
