import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
LOOP1 = LO[LO.index("    for (; li > 0x68"):LO.index("    for (j = li;")]
L2 = {
 "t": "    for (j = li; j >= 0; j--) {\n        t = lv * j / li;\n        r1[j] = t;\n        r2[j] = t;\n    }\n",
 "blk": "    for (j = li; j >= 0; j--) {\n        Sint32 t = lv * j / li;\n        r1[j] = t;\n        r2[j] = t;\n    }\n",
 "chain": "    for (j = li; j >= 0; j--) {\n        r1[j] = r2[j] = lv * j / li;\n    }\n",
 "two": "    for (j = li; j >= 0; j--) {\n        r1[j] = lv * j / li;\n        r2[j] = lv * j / li;\n    }\n",
 "jl": "    for (; li >= 0; li--) {\n        t = lv * li / j;\n        r1[li] = t;\n        r2[li] = t;\n    }\n",
}
SIGS = {
 "p12l": ("Uint8 *r1, Uint8 *r2, Sint32 li", "r1, r2, 0x80"),
 "pl12": ("Sint32 li, Uint8 *r1, Uint8 *r2", "0x80, r1, r2"),
 "p1l2": ("Uint8 *r1, Sint32 li, Uint8 *r2", "r1, 0x80, r2"),
}
REPL = {}
for sk, (sig, args) in SIGS.items():
    for lk, l2 in L2.items():
        for dk, d in {"a": "    Sint32 lv, j, t;\n", "b": "    Sint32 j, lv, t;\n", "c": "    Sint32 t, j, lv;\n"}.items():
            if lk in ("chain", "two"):
                d = d.replace(", t;", ";").replace("t, ", "")
            if lk == "blk":
                d = d.replace(", t;", ";").replace("t, ", "")
            loop1 = LOOP1
            body = "    lv = li;\n" + loop1 + (l2 if lk != "jl" else "    j = li;\n" + l2)
            fn = "static inline void cft_ramp_lo(" + sig + ") {\n" + d + body + "}\n"
            REPL["%s_%s_%s" % (sk, lk, dk)] = [(F, fn + F.replace(LO, "    cft_ramp_lo(%s);\n" % args))]
SCORE = ["fn_8040A630"]
