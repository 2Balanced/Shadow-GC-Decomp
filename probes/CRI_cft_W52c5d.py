import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
UP = SRC[SRC.index("    hi = 0x80;\n    hv = hi;\n"):SRC.index("        r2[hi] = ht;\n    }\n") + len("        r2[hi] = ht;\n    }\n")]
LO = SRC[SRC.index("    li = 0x80;\n    lv = li;\n"):SRC.index("        r2[j] = t;\n    }\n") + len("        r2[j] = t;\n    }\n")]
A = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
DUP = "static inline void cft_UpRamp(Uint8 *r1, Uint8 *r2) {\n    Sint32 ht, hi, hv, h0;\n" + UP + "}\n\n"
DLO = "static inline void cft_LoRamp(Uint8 *r1, Uint8 *r2) {\n    Sint32 li, lv, j, t;\n" + LO + "}\n\n"
REPL = {
 "base": [],
 "up": [(A, DUP + A), (UP, "    cft_UpRamp(r1, r2);\n")],
 "lo": [(A, DLO + A), (LO, "    cft_LoRamp(r1, r2);\n")],
 "both": [(A, DLO + DUP + A), (UP, "    cft_UpRamp(r1, r2);\n"), (LO, "    cft_LoRamp(r1, r2);\n")],
}
SCORE = ["fn_8040A630"]
