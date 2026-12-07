import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
lo = LO.replace("    li = 0x80;\n    lv = li;\n", "")
PRE = {
 "j0": "    j = 0;\n    lv = li;\n",
 "t0": "    t = 0;\n    lv = li;\n",
 "jt": "    j = 0;\n    t = 0;\n    lv = li;\n",
 "tj": "    t = 0;\n    j = 0;\n    lv = li;\n",
 "jli": "    j = li;\n    lv = li;\n",
 "lvj": "    lv = li;\n    j = 0;\n",
 "init_t": None,
}
REPL = {}
for k, p in PRE.items():
    if p is None:
        fn = "static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li) {\n    Sint32 t = 0;\n    Sint32 j = 0;\n    Sint32 lv = li;\n" + lo + "}\n"
    else:
        fn = "static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li) {\n    Sint32 lv, j, t;\n" + p + lo + "}\n"
    REPL[k] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80);\n"))]
SCORE = ["fn_8040A630"]
