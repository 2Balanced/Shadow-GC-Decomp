NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static inline void mwsfcre_DestroySfd(MwPly *ply) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
import re
def ren(body, name):
    return re.sub(r"\bply\b", name, body)
V = {}
body = OLD[OLD.index("{") + 1:]
V["d1"] = "static inline void mwsfcre_DestroySfd(MwPly *ply) {" + NL + "    MwPly *p = ply;" + ren(body, "p")
V["d2"] = "static inline void mwsfcre_DestroySfd(MwPly *p) {" + NL + "    MwPly *ply;" + NL + "    ply = p;" + body
FA = "    mwsfcre_FreeAll(ply);" + NL
LOOP = """    {
        Sint32 i;
        Sint32 idx;
        void *q;
        for (i = 0; i < 32; i++) {
            idx = 31 - i;
            q = ply->alloc[idx];
            if (q != NULL) {
                if (ply->wkBuf == NULL) {
                    MwsfdWork *w = fn_80406EB0();
                    w->free(w->mobj, q);
                }
                ply->nAlloc--;
                ply->alloc[idx] = NULL;
            }
        }
    }
"""
V["d3"] = OLD.replace(FA, LOOP)
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["mwPlyCreateSofdec", "MWSFCRE_DestroySfd"]
REAL = body
W1 = "void MWSFCRE_DestroySfd(MwPly *ply) {" + REAL
WRAP_OLD = OLD + NL + "void MWSFCRE_DestroySfd(MwPly *ply) {" + NL + "    mwsfcre_DestroySfd(ply);" + NL + "}" + NL
assert WRAP_OLD in src
c0 = src.index("MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {")
c1 = src.index(NL + "}" + NL, c0) + 3
CRE = src[c0:c1]
CRE2 = CRE.replace("mwsfcre_DestroySfd(ply);", "MWSFCRE_DestroySfd(ply);")
REPL = {
 "e1": [(WRAP_OLD, W1), (CRE, "#pragma auto_inline on" + NL + CRE2 + NL + "#pragma auto_inline reset")],
 "e2": [(WRAP_OLD, "#pragma auto_inline on" + NL + W1), (CRE, CRE2 + NL + "#pragma auto_inline reset")],
}
REPL = {
 "c1": [(CRE, CRE.replace("mwsfcre_DestroySfd(ply);", "mwsfcre_DestroySfd((MwPly *)(void *)ply);"))],
 "c2": [(OLD, "static inline void mwsfcre_DestroySfd(void *hn) {" + NL + "    MwPly *ply = (MwPly *)hn;" + body)],
 "c3": [(OLD, "static inline void mwsfcre_DestroySfd(void *hn) {" + NL + "    MwPly *ply = hn;" + body)],
}
