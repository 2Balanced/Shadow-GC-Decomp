L1 = "    mc->src2 = src + (sC + hc);\n"
L2 = "    mc->src2 = src + (hc + sC);\n"
L3 = "    mc->src2 = sY + (hy + src);\n"
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
END = "    funcY(mc);\n}\n"
D = "    {\n        s32 d = sC + hc;\n        mc->src2 = src + d;\n    }\n"
DC = "    {\n        s32 d = sC + hc;\n        mc->src2 = (u8 *)((s32)src + d);\n    }\n"
T3 = {
 "a": L3,
 "b": "    {\n        u8 *t = hy + src;\n        mc->src2 = sY + t;\n    }\n",
 "c": "    {\n        s32 t = hy + (s32)src;\n        mc->src2 = (u8 *)(sY + t);\n    }\n",
}
PR = {
 "n": None,
 "cs": "opt_common_subs",
 "pr": "opt_propagation",
 "lt": "opt_lifetimes",
}
REPL = {}
for dk, dd in (("p", D), ("c", DC)):
    for tk, t in T3.items():
        for pk, p in PR.items():
            r = [(L1, dd), (L2, dd), (L3, t)]
            if p:
                r += [(FN, "#pragma %s off\n" % p + FN), (END, END + "#pragma %s reset\n" % p)]
            REPL[dk + tk + pk] = r
SCORE = ["fn_803DF3A0"]
