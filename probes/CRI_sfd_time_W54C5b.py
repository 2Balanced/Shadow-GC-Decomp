SCORE = ["fn_803FCC30", "fn_803FCBAC", "fn_803FCB28"]
OLD = "    *t = (tc->m * (60 * r - 2) + tc->f_18 + tc->h * (3600 * r - 108) + tc->m / 10 * 2 + tc->s * r + tc->f) * 1000 +\n         tc->half * 500;\n"
H = "tc->h * (3600 * r - 108)"
M = "tc->m * (60 * r - 2)"
D = "tc->m / 10 * 2"
S = "tc->s * r"
REPL = {"base": []}
REPL["n1"] = [(OLD, "    *t = (tc->f + (%s + (%s + %s + %s) + tc->f_18)) * 1000 + tc->half * 500;\n" % (H, M, D, S))]
REPL["s1"] = [(OLD, "    s32 v;\n    v = %s;\n    v += %s;\n    v += %s;\n    v = %s + v;\n    v += tc->f_18;\n    v = tc->f + v;\n    *t = v * 1000 + tc->half * 500;\n" % (M, D, S, H))]
REPL["s2"] = [(OLD, "    s32 v;\n    v = %s + %s + %s;\n    *t = (tc->f + (%s + v + tc->f_18)) * 1000 + tc->half * 500;\n" % (M, D, S, H))]
REPL["s3"] = [(OLD, "    s32 v;\n    v = %s + (%s + %s + %s) + tc->f_18;\n    *t = (tc->f + v) * 1000 + tc->half * 500;\n" % (H, M, D, S))]
REPL["s4"] = [(OLD, "    s32 v;\n    v = tc->f + (%s + (%s + %s + %s) + tc->f_18);\n    *t = v * 1000 + tc->half * 500;\n" % (H, M, D, S))]
REPL["s5"] = [(OLD, "    s32 v;\n    s32 w;\n    w = tc->half * 500;\n    v = tc->f + (%s + (%s + %s + %s) + tc->f_18);\n    *t = v * 1000 + w;\n" % (H, M, D, S))]
REPL["s6"] = [(OLD, "    s32 v;\n    v = %s;\n    v += %s;\n    v += %s;\n    v += %s;\n    v += tc->f_18;\n    v += tc->f;\n    v *= 1000;\n    *t = v + tc->half * 500;\n" % (M, D, S, H))]
for k in list(REPL):
    if k != "base":
        REPL[k + "p"] = REPL[k] + [("static inline void TcConvD(", "#pragma opt_propagation off\nstatic inline void TcConvD(")]
S1 = REPL["s1"][0][1]
C0 = "void fn_803FCC30(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {\n"
C1 = "    TcConvD(60, tc, t);\n    *unit = rate;\n}\n"
def prag(ps):
    return [(C0, "".join("#pragma %s off\n" % p for p in ps) + C0), (C1, C1 + "".join("#pragma %s reset\n" % p for p in ps))]
NEW = {}
for dn, decl in (("fv", "    s32 f;\n    s32 v;\n"), ("vf", "    s32 v;\n    s32 f;\n")):
    b = S1.replace("    s32 v;\n", decl).replace("    v = tc->f + v;\n", "    v = f + v;\n")
    for an, asg in (("top", 0), ("mid", 1)):
        if an == "top":
            bb = b.replace(decl, decl + "    f = tc->f;\n")
        else:
            bb = b.replace("    v = f + v;\n", "    f = tc->f;\n    v = f + v;\n")
        for pn, ps in (("", []), ("P", ["opt_propagation"]), ("L", ["opt_propagation", "opt_lifetimes"])):
            NEW["f_%s_%s%s" % (dn, an, pn)] = [(OLD, bb)] + prag(ps)
REPL.update(NEW)
