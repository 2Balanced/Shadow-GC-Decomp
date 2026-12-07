import itertools
SCORE = ["mwPlyCreateSofdec"]
exec(open("probes/CRI_mwsfcre_W56C4k.py").read().split("REPL = {")[0].replace("SCORE = [", "SCORE0 = ["))
BASE = PTR + PRAG
HEAD = """static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply, Sint32 *pn) {
    Sint32 size;
    char *buf;
    MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f178;
"""
D = {"size": "    Sint32 size;\n", "buf": "    char *buf;\n", "ub": "    MwsfcreUsrBuf *ub;\n"}
REPL = {"P2": []}
for order in itertools.permutations(["size", "buf", "ub"]):
    h = "static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply, Sint32 *pn) {\n" + "".join(D[x] for x in order) + "    ub = (MwsfcreUsrBuf *)ply->f178;\n"
    REPL["o_" + "_".join(order)] = [("HEADMARK", h)]
def fix(r):
    out = list(BASE)
    out[0] = (OLDA, NEWA.replace(HEAD, "HEADMARK")) if r else out[0]
    return out + r
REPL = {k: fix(v) for k, v in REPL.items()}
