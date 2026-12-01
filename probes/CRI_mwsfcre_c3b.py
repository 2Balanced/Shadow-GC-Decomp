NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static const struct SfdTrnIf *const mwsfcre_trn_all[9]")
b = src.index("/* SFD's creation parameters by file type")
c = src.index("Sint32 mwsfcre_nUsrBuf;")
d = src.index("static void mwsfcre_BssOrder(void)")
d = src.index(NL + "}" + NL, d) + 3
ro, da, bs = src[a:b], src[b:c], src[c:d]
whole = src[a:d]
REPL = {
 "rdb": [(whole, ro + da + bs)],
 "bdr": [(whole, bs + da + ro)],
 "brd": [(whole, bs + ro + da)],
 "drb": [(whole, da + ro + bs)],
 "dbr": [(whole, da + bs + ro)],
 "rbd": [(whole, ro + bs + da)],
}
SCORE = ["fn_8040543C"]
bo_a = src.index("/* Uncalled stand-in that the linker drops: it names the work variables")
bo = src[bo_a:d]
ma = src.index("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
mb = src.index(NL + "}" + NL, ma) + 3
mal = src[ma:mb]
REPL = {
 "e1": [(bo, ""), ("static void *MWSFD_Malloc(MwPly *ply, Sint32 size) {", bo + NL + "static void *MWSFD_Malloc(MwPly *ply, Sint32 size) {")],
 "e3": [(bo, "")],
 "e4": [(bo, ""), (mal, mal + bo)],
}
ORD = """static void *const mwsfcre_bssOrder[] = {
    &mwsfcre_nUsrBuf, &mwsfcre_usrBufSize, mwsfcre_usrBuf, &mwsfcre_wk48, &mwsfcre_wk4C, &mwsfcre_wk50,
    &mwsfcre_wk54, &mwsfcre_wk58, &mwsfcre_wk5C, &mwsfcre_wk60, &mwsfcre_wk64, &mwsfcre_mpvWk, &mwsfcre_wk6C,
};
"""
REPL = {
 "f1": [(bo, ORD)],
 "f2": [(bo, ORD.replace("static void *const", "static void *"))],
}
VARS = ["mwsfcre_nUsrBuf", "mwsfcre_usrBufSize", "mwsfcre_usrBuf[0]", "mwsfcre_wk48", "mwsfcre_wk4C", "mwsfcre_wk50", "mwsfcre_wk54", "mwsfcre_wk58", "mwsfcre_wk5C", "mwsfcre_wk60", "mwsfcre_wk64", "mwsfcre_mpvWk", "mwsfcre_wk6C"]
G1 = "".join("static void mwsfcre_o%d(void) { %s = 0; }" % (i, v) + NL for i, v in enumerate(VARS))
G2 = "static Sint32 mwsfcre_o(Sint32 i) {" + NL + "    switch (i) {" + NL + "".join("    case %d: return (Sint32)&%s;" % (i, v) + NL for i, v in enumerate(VARS)) + "    }" + NL + "    return 0;" + NL + "}" + NL
REPL = {"g1": [(bo, G1)], "g2": [(bo, G2)]}
G3 = "static void mwsfcre_o0(void) {" + NL + "".join("    %s = 0;" % v + NL for v in VARS[:3]) + "}" + NL + "static void mwsfcre_o1(void) {" + NL + "".join("    %s = 0;" % v + NL for v in VARS[3:]) + "}" + NL
G4 = "static void mwsfcre_o0(void) {" + NL + "".join("    %s = 0;" % v + NL for v in VARS[:2]) + "}" + NL + "".join("static void mwsfcre_o%d(void) { %s = 0; }" % (i, v) + NL for i, v in enumerate(VARS) if i >= 2)
G5 = "static void mwsfcre_o0(void) {" + NL + "".join("    %s = 0;" % v + NL for v in VARS[:3]) + "}" + NL + "".join("static void mwsfcre_o%d(void) { %s = 0; }" % (i, v) + NL for i, v in enumerate(VARS) if i >= 3)
REPL = {"g3": [(bo, G3)], "g4": [(bo, G4)], "g5": [(bo, G5)]}
G6 = ""
for k in range(0, len(VARS), 2):
    G6 += "static void mwsfcre_BssOrder%d(void) {" % (k // 2) + NL + "".join("    %s = 0;" % v + NL for v in VARS[k:k + 2]) + "}" + NL
REPL = {"g6": [(bo, G6)]}
