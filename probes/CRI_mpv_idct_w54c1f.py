D1 = "    {\n        s32 d = sC + hc;\n        mc->src2 = src + d;\n    }\n    funcC(mc);\n    mc->coef = coef + 0x20;"
D2 = "    {\n        s32 d = hc + sC;\n        mc->src2 = src + d;\n    }\n"
T3 = "    {\n        u8 *t = hy + src;\n        mc->src2 = sY + t;\n    }\n"
OC = "    offC = pos->offC + ((cx >> 1) + (cy >> 1) * sC);\n    offY = pos->offY + ((x >> 1) + (y >> 1) * sY);\n"
V = {
 "same": [(D2, D2.replace("hc + sC", "sC + hc"))],
 "t3i": [(T3, "    {\n        s32 t = hy + (s32)src;\n        mc->src2 = (u8 *)(sY + t);\n    }\n")],
 "t3j": [(T3, "    {\n        u8 *t = src + hy;\n        mc->src2 = t + sY;\n    }\n")],
 "t3k": [(T3, "    {\n        u8 *t = &src[hy];\n        mc->src2 = &t[sY];\n    }\n")],
 "oc1": [(OC, "    offC = (cx >> 1) + (cy >> 1) * sC;\n    offC = pos->offC + offC;\n    offY = (x >> 1) + (y >> 1) * sY;\n    offY = pos->offY + offY;\n")],
 "oc2": [(OC, "    offC = (cx >> 1) + (cy >> 1) * sC;\n    offY = (x >> 1) + (y >> 1) * sY;\n    offC = pos->offC + offC;\n    offY = pos->offY + offY;\n")],
}
REPL = dict(V)
REPL["base"] = []
for a in ("t3i", "t3j", "t3k"):
    for b in ("oc1", "oc2", "same"):
        REPL[a + b] = V[a] + V[b]
SCORE = ["fn_803DF3A0"]
