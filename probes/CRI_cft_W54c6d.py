import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
body = LO.replace("    li = 0x80;\n    lv = li;\n", "    li = lv;\n")
REPL = {}
for sk, (sig, args) in {"a": ("Uint8 *r1, Uint8 *r2, Sint32 lv", "r1, r2, 0x80"), "b": ("Sint32 lv, Uint8 *r1, Uint8 *r2", "0x80, r1, r2")}.items():
    for dk, d in {"a": "    Sint32 li, j, t;\n", "b": "    Sint32 j, t, li;\n"}.items():
        fn = "static inline void cft_ramp_lo(" + sig + ") {\n" + d + body + "}\n"
        REPL[sk + dk] = [(F, fn + F.replace(LO, "    cft_ramp_lo(%s);\n" % args))]
SCORE = ["fn_8040A630"]
