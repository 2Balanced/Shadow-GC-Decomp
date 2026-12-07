D1 = "    {\n        s32 d = sC + hc;\n        mc->src2 = src + d;\n    }\n    funcC(mc);\n    mc->coef = coef + 0x20;"
D2 = "    {\n        s32 d = hc + sC;\n        mc->src2 = src + d;\n    }\n"
DECL = "    s32 hc;\n"
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
END = "    funcY(mc);\n}\n"
F1 = "    d = sC + hc;\n    mc->src2 = src + d;\n    funcC(mc);\n    mc->coef = coef + 0x20;"
REPL = {
 "fa": [(DECL, DECL + "    s32 d;\n"), (D1, F1), (D2, "    d = sC + hc;\n    mc->src2 = src + d;\n")],
 "fb": [(DECL, DECL + "    s32 d;\n"), (D1, F1), (D2, "    d = sC;\n    d += hc;\n    mc->src2 = src + d;\n")],
 "fc": [(DECL, DECL + "    s32 d;\n"), (D1, F1), (D2, "    mc->src2 = src + d;\n")],
 "ga": [(D2, "    {\n        s32 d = sC;\n        d += hc;\n        mc->src2 = src + d;\n    }\n")],
 "gb": [(D2, "    {\n        s32 d = hc;\n        d += sC;\n        mc->src2 = src + d;\n    }\n")],
}
for k in list(REPL):
    for pk, ps in (("P", ["opt_propagation"]), ("L", ["opt_lifetimes"]), ("C", ["opt_common_subs"])):
        REPL[k + pk] = REPL[k] + [(FN, "".join("#pragma %s off\n" % p for p in ps) + FN), ("#pragma opt_dead_assignments reset\n", "#pragma opt_dead_assignments reset\n" + "".join("#pragma %s reset\n" % p for p in ps))]
SCORE = ["fn_803DF3A0"]
