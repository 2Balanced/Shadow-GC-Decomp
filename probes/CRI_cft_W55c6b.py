# Wave 55 (C6): fn_8040A630's lower ramp as an inline taking both the index and the value by value.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
lo = LO.replace("    li = 0x80;\n    lv = li;\n", "")
SIGS = {
 "il": ("Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 lv", "r1, r2, 0x80, 0x80"),
 "li": ("Uint8 *r1, Uint8 *r2, Sint32 lv, Sint32 li", "r1, r2, 0x80, 0x80"),
 "l12i": ("Sint32 lv, Uint8 *r1, Uint8 *r2, Sint32 li", "0x80, r1, r2, 0x80"),
 "i12l": ("Sint32 li, Uint8 *r1, Uint8 *r2, Sint32 lv", "0x80, r1, r2, 0x80"),
}
REPL = {}
for sk, (sig, args) in SIGS.items():
    for dk, d in {"jt": "    Sint32 j, t;\n", "tj": "    Sint32 t, j;\n"}.items():
        fn = "static inline void cft_ramp_lo(" + sig + ") {\n" + d + lo + "}\n"
        REPL[sk + dk] = [(F, fn + F.replace(LO, "    cft_ramp_lo(%s);\n" % args))]
        # with lv passed as the caller's copy of the index
        if sk == "il":
            REPL[sk + dk + "_v"] = [(F, fn + F.replace(LO, "    li = 0x80;\n    cft_ramp_lo(r1, r2, li, li);\n"))]
SCORE = ["fn_8040A630"]
