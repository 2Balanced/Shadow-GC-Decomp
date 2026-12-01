NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
OLD = "Sint32 fn_80404038(MwPly *ply) {" + NL + "    MwsfdCrePrm *cprm = &ply->cprm;" + NL
assert OLD in src
V = {
 "w1": "Sint32 fn_80404038(void *hn) {" + NL + "    MwPly *ply = hn;" + NL + "    MwsfdCrePrm *cprm = &ply->cprm;" + NL,
 "w2": "Sint32 fn_80404038(void *hn) {" + NL + "    MwsfdCrePrm *cprm;" + NL + "    MwPly *ply = hn;" + NL + "    cprm = &ply->cprm;" + NL,
 "w3": "Sint32 fn_80404038(void *hn) {" + NL + "    MwPly *ply = (MwPly *)hn;" + NL + "    MwsfdCrePrm *cprm = &ply->cprm;" + NL,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
REPL["w4"] = [(OLD, V["w1"]), ("Sint32 fn_80404038(MwPly *ply);", "Sint32 fn_80404038(void *hn);")]
SCORE = ["fn_80404038"]
