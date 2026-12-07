"""Drop-frame converters: the frame count as a named local kept by opt_propagation off (wave 55, C5)."""
import itertools
SCORE = ["fn_803FCC30", "fn_803FCBAC", "fn_803FCB28", "fn_803FCD90", "fn_803FCDF4"]
OLD = "    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +\n         tc->half * 500;\n"
H = "tc->h * (3600 * r - 108)"
M = "tc->m * (60 * r - 2)"
D = "tc->m / 10 * 2"
S = "tc->s * r"
F0 = "void fn_803FCC30(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {\n"
F1 = "void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {\n    TcConvD(60, tc, t);\n    *unit = rate;\n}\n"
PR = [(F0, "#pragma opt_propagation off\n" + F0), (F1, F1 + "#pragma opt_propagation reset\n")]
PRI = [("static inline void TcConvD(", "#pragma opt_propagation off\nstatic inline void TcConvD("), (F1, F1 + "#pragma opt_propagation reset\n")]
REPL = {"base": []}
TOPS = {
    "a": "    *t = (tc->f + fr + tc->f_18) * 1000 + tc->half * 500;\n",
    "b": "    *t = tc->half * 500 + (tc->f + fr + tc->f_18) * 1000;\n",
    "c": "    *t = (fr + tc->f + tc->f_18) * 1000 + tc->half * 500;\n",
    "d": "    *t = tc->half * 500 + (fr + tc->f + tc->f_18) * 1000;\n",
}
for tn, top in TOPS.items():
    body = "    s32 fr = %s + %s + %s + %s;\n" % (H, M, D, S) + top
    REPL["p" + tn] = PR + [(OLD, body)]
    REPL["i" + tn] = PRI + [(OLD, body)]
REPL = {}
FR = "%s + %s + %s + %s" % (H, M, D, S)
BOD = {
    "A": "    s32 fr;\n    fr = %s;\n    fr = tc->f + fr + tc->f_18;\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
    "B": "    s32 fr;\n    fr = %s;\n    fr += tc->f_18;\n    fr = tc->f + fr;\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
    "C": "    s32 fr;\n    s32 hf;\n    hf = tc->half;\n    fr = %s;\n    fr = tc->f + fr + tc->f_18;\n    *t = fr * 1000 + hf * 500;\n" % FR,
    "D": "    s32 hf;\n    s32 fr;\n    hf = tc->half;\n    fr = %s;\n    fr = tc->f + fr + tc->f_18;\n    *t = fr * 1000 + hf * 500;\n" % FR,
    "E": "    s32 fr;\n    fr = %s;\n    fr = tc->f + fr + tc->f_18;\n    fr *= 1000;\n    *t = fr + tc->half * 500;\n" % FR,
    "F": "    s32 fr;\n    fr = %s;\n    *t = (tc->f + fr + tc->f_18) * 1000 + tc->half * 500;\n" % FR,
    "G": "    s32 fr;\n    s32 hf = tc->half * 500;\n    fr = %s;\n    fr = tc->f + fr + tc->f_18;\n    *t = fr * 1000 + hf;\n" % FR,
}
for k, b in BOD.items():
    REPL["p" + k] = PR + [(OLD, b)]
    REPL["l" + k] = PR + [(F0, "#pragma opt_lifetimes off\n" + F0), (F1, F1 + "#pragma opt_lifetimes reset\n")] + [(OLD, b)]
REPL = {}
for dn, dec in (("fg", "    s32 ff;\n    s32 g;\n"), ("gf", "    s32 g;\n    s32 ff;\n")):
    for fn_, frd in (("r0", "    s32 fr;\n"), ("r1", "")):
        decl = (frd + dec) if fn_ == "r0" else (dec + "    s32 fr;\n")
        bods = {
            "1": decl + "    fr = %s;\n    ff = tc->f;\n    g = tc->f_18;\n    fr = ff + fr + g;\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
            "2": decl + "    fr = %s;\n    g = tc->f_18;\n    ff = tc->f;\n    fr = ff + fr + g;\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
            "3": decl + "    ff = tc->f;\n    g = tc->f_18;\n    fr = %s;\n    fr = ff + fr + g;\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
            "4": decl + "    fr = %s;\n    fr = (ff = tc->f) + fr + (g = tc->f_18);\n    *t = fr * 1000 + tc->half * 500;\n" % FR,
        }
        for bn, b in bods.items():
            REPL["x%s%s%s" % (dn, fn_, bn)] = PR + [(OLD, b)]
