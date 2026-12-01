NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("    sfd = ply->sfd;" + NL + "    a = w->f00C;")
b = src.index("    fn_803F86B8(sfd, 5, 0);" + NL, a) + len("    fn_803F86B8(sfd, 5, 0);" + NL)
BLK = src[a:b]
CALLS = BLK[BLK.index("    fn_803FC224(sfd, 8, 0);"):]
ANCH = "MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {"
DECL_OLD = "    Sint32 b;" + NL + "    void *sfd;" + NL + "    Sint32 a;" + NL
assert DECL_OLD in src
def inl(sig, pre, decl_order):
    decls = "".join("    %s;" % d + NL for d in decl_order)
    return "static inline void mwsfcre_SetSfdConf(" + sig + ") {" + NL + decls + pre + CALLS + "}" + NL + NL
V = {}
D1 = ["void *sfd", "Sint32 a", "Sint32 b", "Sint32 t", "Float32 f"]
PRE1 = "    sfd = ply->sfd;" + NL + "    a = w->f00C;" + NL + "    b = w->f008;" + NL
import itertools
k = 0
for order in itertools.permutations(D1):
    V["i%03d" % k] = [(ANCH, inl("MwPly *ply, MwsfdWork *w", PRE1, order) + ANCH), (BLK, "    mwsfcre_SetSfdConf(ply, w);" + NL), (DECL_OLD, "")]
    k += 1
D2 = ["Sint32 a", "Sint32 b", "Sint32 t", "Float32 f"]
PRE2 = "    a = w->f00C;" + NL + "    b = w->f008;" + NL
for order in itertools.permutations(D2):
    V["j%03d" % k] = [(ANCH, inl("void *sfd, MwsfdWork *w", PRE2, order) + ANCH), (BLK, "    mwsfcre_SetSfdConf(ply->sfd, w);" + NL), (DECL_OLD, "")]
    k += 1
REPL = V
SCORE = ["mwPlyCreateSofdec"]
