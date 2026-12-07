import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
HI = F[F.index("    hi = 0x80;\n"):F.rindex("}")]
lo = LO.replace("    li = 0x80;\n    lv = li;\n", "    lv = li;\n")
hi = HI.replace("    hi = 0x80;\n    hv = hi;\n", "    hv = hi;\n")
def mk(uselo, usehi, dlo, dhi, slo="Uint8 *r1, Uint8 *r2, Sint32 li", shi="Uint8 *r1, Uint8 *r2, Sint32 hi"):
    out = ""
    body = F
    if uselo:
        out += "static inline void cft_ramp_lo(" + slo + ") {\n" + dlo + lo + "}\n"
        body = body.replace(LO, "    cft_ramp_lo(r1, r2, 0x80);\n")
    if usehi:
        out += "static inline void cft_ramp_hi(" + shi + ") {\n" + dhi + hi + "}\n"
        body = body.replace(HI, "    cft_ramp_hi(r1, r2, 0x80);\n")
    return [(F, out + body)]
DL = ["    Sint32 lv, j, t;\n", "    Sint32 j, t, lv;\n", "    Sint32 t, j, lv;\n", "    Sint32 lv, t, j;\n"]
DH = ["    Sint32 ht, hv, h0;\n", "    Sint32 hv, h0, ht;\n", "    Sint32 h0, ht, hv;\n", "    Sint32 hv, ht, h0;\n"]
REPL = {}
for i, d in enumerate(DL):
    REPL["lo%d" % i] = mk(1, 0, d, "")
    REPL["both%d" % i] = mk(1, 1, d, DH[0])
for i, d in enumerate(DH):
    REPL["hi%d" % i] = mk(0, 1, "", d)
REPL["both_ptr"] = mk(1, 1, DL[0], DH[0], "Uint8 *r2, Uint8 *r1, Sint32 li", "Uint8 *r2, Uint8 *r1, Sint32 hi")
SCORE = ["fn_8040A630"]
