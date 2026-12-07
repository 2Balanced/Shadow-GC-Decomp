SCORE = ["fn_803FCB28", "fn_803FCBAC", "fn_803FCC30"]
def OLD(n, a, b, c):
    return """void %s(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * %d + (tc->m * %d + tc->m / 10 * 2 + tc->s * %d) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}
""" % (n, a, b, c)
INL = """static inline void TcConvD(s32 r, SfdTc *tc, s32 *t) {
    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +
         tc->half * 500;
}

"""
FS = [("fn_803FCC30", 86292, 1438, 24), ("fn_803FCBAC", 107892, 1798, 30), ("fn_803FCB28", 215892, 3598, 60)]
REPL = {"dir": [], "inl": []}
for n, a, b, c in FS:
    o = OLD(n, a, b, c)
    REPL["dir"].append((o, """void %s(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->m * %d + tc->f_18 + tc->h * %d + tc->m / 10 * 2 + tc->s * %d + tc->f) * 1000 + tc->half * 500;
    *unit = rate;
}
""" % (n, b, a, c)))
    REPL["inl"].append((o, ("" if n != "fn_803FCC30" else INL) + """void %s(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvD(%d, tc, t);
    *unit = rate;
}
""" % (n, c)))
REPL["base"] = [("void fn_803FCB28(", "void fn_803FCB28(")]
