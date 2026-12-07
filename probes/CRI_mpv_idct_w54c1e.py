L1 = "    mc->src2 = src + (sC + hc);\n"
L2 = "    mc->src2 = src + (hc + sC);\n"
L3 = "    mc->src2 = sY + (hy + src);\n"
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
END = "    funcY(mc);\n}\n"
def D(e, cast):
    if cast:
        return "    {\n        s32 d = %s;\n        mc->src2 = (u8 *)((s32)src + d);\n    }\n" % e
    return "    {\n        s32 d = %s;\n        mc->src2 = src + d;\n    }\n" % e
T3 = {
 "a": L3,
 "b": "    {\n        u8 *t = hy + src;\n        mc->src2 = sY + t;\n    }\n",
 "d": "    mc->src2 = src + hy + sY;\n",
}
REPL = {}
for ck in (0, 1):
    for tk, t in T3.items():
        REPL["c%d%s" % (ck, tk)] = [(L1, D("sC + hc", ck)), (L2, D("hc + sC", ck)), (L3, t)]
        REPL["r%d%s" % (ck, tk)] = [(L1, D("hc + sC", ck)), (L2, D("sC + hc", ck)), (L3, t)]
SCORE = ["fn_803DF3A0"]
R2 = {}
for k, r in REPL.items():
    for pk, ps in (("P", ["opt_propagation"]), ("L", ["opt_propagation", "opt_lifetimes"]), ("D", ["opt_dead_assignments"])):
        rr = list(r)
        rr += [(FN, "".join("#pragma %s off\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
        R2[k + pk] = rr
REPL = R2
