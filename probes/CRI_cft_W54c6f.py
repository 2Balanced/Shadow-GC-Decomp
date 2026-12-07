import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
LOOP1 = LO[LO.index("    for (; li > 0x68"):LO.index("    for (j = li;")]
LOOP2 = LO[LO.index("    for (j = li;"):]
p1 = LOOP1.replace("lv", "*plv")
p1 = p1.replace("        *plv--;\n", "        (*plv)--;\n")
REPL = {
 # whole lower ramp in the inline, lv through a pointer to the outer local
 "ptr_all": [(F, "static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *plv) {\n    Sint32 j, t;\n    *plv = li;\n" + p1 + LOOP2.replace("lv", "*plv") + "}\n" + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, &lv);\n"))],
 # first loop in the inline, returns li
 "ptr_ret": [(F, "static inline Sint32 cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *plv) {\n    *plv = li;\n" + p1 + "    return li;\n}\n" + F.replace(LO, "    li = cft_ramp_lo(r1, r2, 0x80, &lv);\n" + LOOP2))],
 "loc_ret": [(F, "static inline Sint32 cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *plv) {\n    Sint32 lv = li;\n" + LOOP1 + "    *plv = lv;\n    return li;\n}\n" + F.replace(LO, "    li = cft_ramp_lo(r1, r2, 0x80, &lv);\n" + LOOP2))],
}
SCORE = ["fn_8040A630"]
