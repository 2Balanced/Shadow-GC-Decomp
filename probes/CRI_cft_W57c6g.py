# Wave 57 (C6): fn_8040A630, retail's li r9,0x80; mr r10,r9 at each ramp (the value copied from
# the index, not propagated as a constant). tSi/tiS: the copy across two 32-bit types (Sint32 is
# signed long; int) is still propagated (80 rows). ilo*: wave 54's inline lower ramp (the copy
# appears, lv and the product swap registers) as the base for colsim, with both ramps' variants.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
D0 = "    Sint32 i, v, li, lv, j, t;\n    Sint32 ht, hi, hv, h0;     /* the upper ramp has its own variables: retail colours them apart */\n"
assert D0 in SRC
REPL = {"base": []}
TY = {"S": "Sint32", "i": "int"}
for a, b in (("S", "i"), ("i", "S")):
    d = ("    Sint32 i, v, j, t;\n    %s li;\n    %s lv;\n    Sint32 ht, h0;\n    %s hi;\n    %s hv;\n"
         % (TY[a], TY[b], TY[a], TY[b]))
    REPL["t" + a + b] = [(D0, d)]

H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
UP = F[F.index("    hi = 0x80;\n"):F.index("\n}\n", F.index("    hi = 0x80;\n")) + 1]
lo = LO.replace("    li = 0x80;\n", "")
up = UP.replace("    hi = 0x80;\n", "")
FLO = "static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li) {\n    Sint32 lv, j, t;\n" + lo + "}\n\n"
FUP = "static inline void cft_ramp_hi(Uint8 *r1, Uint8 *r2, Sint32 hi) {\n    Sint32 ht, hv, h0;\n" + up + "}\n\n"
F1 = F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80);\n")
REPL["ilo"] = [(F, FLO + F1)]
REPL["ilohi"] = [(F, FLO + FUP + F1.replace(UP, "    cft_ramp_hi(r1, r2, 0x80);\n"))]
SCORE = ["fn_8040A630"]
