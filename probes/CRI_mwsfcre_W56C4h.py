SCORE = ["fn_8040629C", "fn_80404038"]
exec(open("probes/CRI_mwsfcre_W56C4c.py").read().split("REPL = {")[0].replace('SCORE = [', 'SCORE0 = ['))
MW1 = [(OLDM, WK1 + M(BUMPI, SYS0))]
H0 = """Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 ret = 0;
    Sint32 size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
"""
E0 = """        out->a = mwsfcre_Malloc(ply, size);
        out->b = mwsfcre_Malloc(ply, size);
"""
T0 = """    if (out->a == NULL || out->b == NULL) {
        ret = -1;
    }
    return ret;
"""
V = {}
V["base"] = []
V["d1"] = [(H0, """Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
    Sint32 ret = 0;
""")]
V["d2"] = [(H0, """Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 ret;
    Sint32 size;
    ret = 0;
    size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
""")]
V["d3"] = [(H0, """Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 size;
    Sint32 ret;
    size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
    ret = 0;
""")]
V["e1"] = [(E0, """        void *a = mwsfcre_Malloc(ply, size);
        void *b;
        out->a = a;
        b = mwsfcre_Malloc(ply, size);
        out->b = b;
""")]
V["e2"] = [(E0, """        void **bufs = &out->a;
        bufs[0] = mwsfcre_Malloc(ply, size);
        bufs[1] = mwsfcre_Malloc(ply, size);
""")]
V["o1"] = [(H0, H0 + "    out = (MwsfcrePics *)out;\n")]
V["s1"] = [(H0, """Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 ret = 0;
    Sint32 size;
    {
        Sint32 s = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
        size = s;
    }
""")]
V["t1"] = [(T0, """    if (out->a != NULL && out->b != NULL) {
        return ret;
    }
    return -1;
""")]
V["n1"] = [("    if (mwsfcre_nUsrBuf != 0) {\n        if (mwsfcre_nUsrBuf < 2) {", "    Sint32 n = mwsfcre_nUsrBuf;\n    if (n != 0) {\n        if (n < 2) {")]
REPL = {}
for k, v in V.items():
    REPL[k] = MW1 + v
