NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static inline Sint32 mwsfcre_SetFrmBufs(")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
S = "    size = mwsfcre_FrmSize(w, h);" + NL + "    if (mwsfcre_nUsrBuf != 0) {" + NL
assert S in OLD
V = {}
V["k1"] = OLD.replace(S, "    nusr = mwsfcre_nUsrBuf;" + NL + "    size = mwsfcre_FrmSize(w, h);" + NL + "    if (nusr != 0) {" + NL).replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + "    Sint32 nusr;" + NL)
V["k2"] = OLD.replace(S, "    size = mwsfcre_FrmSize(w, h);" + NL + "    nusr = mwsfcre_nUsrBuf;" + NL + "    if (nusr != 0) {" + NL).replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + "    Sint32 nusr;" + NL)
V["k3"] = OLD.replace("    Sint32 w = cprm->f08;" + NL + "    Sint32 h = cprm->f0C;" + NL, "    Sint32 h = cprm->f0C;" + NL + "    Sint32 w = cprm->f08;" + NL)
V["k4"] = OLD.replace(S, "    size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);" + NL + "    if (mwsfcre_nUsrBuf != 0) {" + NL)
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8040543C"]
