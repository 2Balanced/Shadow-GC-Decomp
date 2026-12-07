import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
LOOP1 = LO[LO.index("    for (; li > 0x68"):LO.index("    for (j = li;")]
L2 = {
 "p1": "    p = lv * li;\n    for (j = li; j >= 0; j--) {\n        t = p / li;\n        r1[j] = t;\n        r2[j] = t;\n        p -= lv;\n    }\n",
 "p2": "    for (j = li, p = lv * li; j >= 0; j--, p -= lv) {\n        t = p / li;\n        r1[j] = t;\n        r2[j] = t;\n    }\n",
 "p3": "    p = lv * li;\n    for (j = li; j >= 0; j--) {\n        r1[j] = p / li;\n        r2[j] = p / li;\n        p -= lv;\n    }\n",
}
DECL = ["    Sint32 lv, j, t, p;\n", "    Sint32 p, lv, j, t;\n"]
REPL = {}
for lk, l2 in L2.items():
    for di, d in enumerate(DECL):
        fn = "static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li) {\n" + d + "    lv = li;\n" + LOOP1 + l2 + "}\n"
        REPL["%s_%d" % (lk, di)] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80);\n"))]
        # same explicit product without the inline (no copy expected) for reference
SCORE = ["fn_8040A630"]
