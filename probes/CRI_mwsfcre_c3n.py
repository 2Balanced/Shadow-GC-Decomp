NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static inline Sint32 mwsfcre_SetFrmBufs(")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
S = "    size = mwsfcre_FrmSize(w, h);" + NL
assert S in OLD
F = {
 "n1": """static inline Sint32 mwsfcre_FrmSize2(Sint32 w, Sint32 h) {
    Sint32 h16;
    Sint32 w16;
    h16 = (h + 15) / 16 * 16;
    w16 = (w + 15) / 16 * 16;
    return h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;
}
""",
 "n2": """static inline Sint32 mwsfcre_FrmSize2(Sint32 w, Sint32 h) {
    Sint32 w16 = (w + 15) / 16 * 16;
    Sint32 h16 = (h + 15) / 16 * 16;
    return h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;
}
""",
 "n3": """static inline Sint32 mwsfcre_FrmSize2(Sint32 w, Sint32 h) {
    Sint32 h16;
    Sint32 w16;
    w16 = (w + 15) / 16 * 16;
    h16 = (h + 15) / 16 * 16;
    return (w16 + 31) / 32 * 32 * h16 + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;
}
""",
}
REPL = {}
for k, f in F.items():
    REPL[k] = [(OLD, f + NL + OLD.replace(S, "    size = mwsfcre_FrmSize2(w, h);" + NL))]
REPL["n4"] = [(OLD, OLD.replace("    Sint32 w = cprm->f08;" + NL + "    Sint32 h = cprm->f0C;" + NL, "    Sint32 w;" + NL + "    Sint32 h;" + NL).replace("    if (fmt >= 4", "    w = cprm->f08;" + NL + "    h = cprm->f0C;" + NL + "    if (fmt >= 4"))]
SCORE = ["fn_8040543C"]
K1 = OLD.replace(S + "    if (mwsfcre_nUsrBuf != 0) {" + NL, "    nusr = mwsfcre_nUsrBuf;" + NL + S + "    if (nusr != 0) {" + NL).replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + "    Sint32 nusr;" + NL)
REPL = {}
for k, f in F.items():
    REPL["k" + k] = [(OLD, f + NL + K1.replace(S, "    size = mwsfcre_FrmSize2(w, h);" + NL))]
REPL["m1"] = [(OLD, OLD.replace("    if (mwsfcre_nUsrBuf != 0) {", "    if (mwsfcre_nUsrBuf) {"))]
REPL["m2"] = [(OLD, OLD.replace("    Sint32 size;" + NL, "").replace(S, "    {" + NL + "    Sint32 size = mwsfcre_FrmSize(w, h);" + NL).replace("    return ret;" + NL, "    }" + NL + "    return ret;" + NL))]
