SCORE = ["fn_803FCD2C", "fn_803FCD90", "fn_803FCCB4"]
F = """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 30000;
    *unit = rate;
}
"""
INL = """static inline void TcConvSec(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = rate;
}

"""
REPL = {}
REPL["x1"] = [(F, INL + """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvSec(30000, tc, t, unit);
    *unit = rate;
}
""")]
REPL["x2"] = [(F, """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    s32 r = 30000;
    *t = r * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = r;
    *unit = rate;
}
""")]
REPL["x3"] = [(F, """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = 30000 * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = 30000;
    *unit = rate;
}
""")]
REPL["x4"] = [(F, """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->h * 3600 + tc->m * 60 + tc->s) * 30000 + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = 30000;
    *unit = rate;
}
""")]
