import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
UP = SRC[SRC.index("    hi = 0x80;\n    hv = hi;\n"):SRC.index("        r2[hi] = ht;\n    }\n") + len("        r2[hi] = ht;\n    }\n")]
LO = SRC[SRC.index("    li = 0x80;\n    lv = li;\n"):SRC.index("        r2[j] = t;\n    }\n") + len("        r2[j] = t;\n    }\n")]
A = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
REPL = {}
for pn, keep in [("i", "    hv = hi;\n"), ("v", "    hi = hv;\n")]:
    for order in (0, 1):
        ps = ["Uint8 *r1", "Uint8 *r2", "Sint32 h" + pn]
        if order: ps = ["Sint32 h" + pn, "Uint8 *r1", "Uint8 *r2"]
        loc = "    Sint32 ht, h0, %s;\n" % ("hv" if pn == "i" else "hi")
        up = UP.replace("    hi = 0x80;\n    hv = hi;\n", keep)
        lo = LO.replace("    li = 0x80;\n    lv = li;\n", keep.replace("h", "l"))
        args = "r1, r2, 0x80" if not order else "0x80, r1, r2"
        DUP = "static inline void cft_UpRamp(%s) {\n" % ", ".join(ps) + loc + up + "}\n\n"
        DLO = "static inline void cft_LoRamp(%s) {\n" % ", ".join(p.replace("Sint32 h", "Sint32 l") for p in ps) + loc.replace("ht, h0", "j, t").replace("hv", "lv").replace("hi;", "li;") + lo + "}\n\n"
        REPL["up_%s%d" % (pn, order)] = [(A, DUP + A), (UP, "    cft_UpRamp(%s);\n" % args)]
        REPL["lo_%s%d" % (pn, order)] = [(A, DLO + A), (LO, "    cft_LoRamp(%s);\n" % args)]
        REPL["both_%s%d" % (pn, order)] = [(A, DLO + DUP + A), (UP, "    cft_UpRamp(%s);\n" % args), (LO, "    cft_LoRamp(%s);\n" % args)]
SCORE = ["fn_8040A630"]
