"""cftcnv wave 59 (C5): one coefficient struct (fn_8040977C derives its table pointers from c as
retail reloads c) against fn_80409D20's store order."""
SCORE = ["fn_80409D20", "fn_8040977C"]
SEP = """static Uint32 lbl_805DEFA0;                                     /* GQR4 */
static Float32 lbl_805DEFA4[256];                               /* 1.596 (Cr - 128) */
static Float32 lbl_805DF3A4[256];                               /* -0.813 (Cr - 128) */
static Float32 lbl_805DF7A4[256];                               /* 2.017 (Cb - 128) */
static Float32 lbl_805DFBA4[256];                               /* -0.392 (Cb - 128) */
static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));  /* 1.164 (Y - 16) */
"""
STRUCT = """typedef struct CftCoef {
    Uint32 gqr;
    Float32 cr_r[256];
    Float32 cr_g[256];
    Float32 cb_b[256];
    Float32 cb_g[256];
    Uint32 pad[7];
    Float32 y[256];
} CftCoef;
static CftCoef lbl_805DEFA0;
"""
C77_OLD = """    Uint32 *c;
"""
C77_NEW = """    CftCoef *c;
"""
T77_OLD = """    crr = lbl_805DEFA4;
    crg = lbl_805DF3A4;
    cbb = lbl_805DF7A4;
    cbg = lbl_805DFBA4;
    ytab = lbl_805DFFC0;
"""
T77_NEW = """    crr = c->cr_r;
    crg = c->cr_g;
    cbb = c->cb_b;
    cbg = c->cb_g;
    ytab = c->y;
"""
D9_OLD = """    Float32 *y = lbl_805DFFC0;
    Float32 *cbg = lbl_805DFBA4;
    Float32 *cbb = lbl_805DF7A4;
    Float32 *crr = lbl_805DEFA4;
    Float32 *crg = lbl_805DF3A4;
"""
D9_S = """    Float32 *y = lbl_805DEFA0.y;
    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
"""
D9_C = """    CftCoef *c = &lbl_805DEFA0;
    Float32 *y = c->y;
    Float32 *cbg = c->cb_g;
    Float32 *cbb = c->cb_b;
    Float32 *crr = c->cr_r;
    Float32 *crg = c->cr_g;
"""
FN9 = "#pragma opt_propagation off\nvoid fn_80409D20(void) {\n"
REPL = {"base": []}
# separate statics, 977C derives from c by arithmetic (gauge only)
REPL["sep_arith"] = [(T77_OLD, """    crr = (Float32 *)(c + 1);
    crg = (Float32 *)(c + 0x101);
    cbb = (Float32 *)(c + 0x201);
    cbg = (Float32 *)(c + 0x301);
    ytab = (Float32 *)(c + 0x408);
""")]
for dk, d9 in {"s": D9_S, "c": D9_C}.items():
    for pk, pr in {"": "", "_pa": "#pragma opt_pointer_analysis on\n"}.items():
        REPL["st_" + dk + pk] = [(SEP, STRUCT), (C77_OLD, C77_NEW), (T77_OLD, T77_NEW), (D9_OLD, d9),
                                 (FN9, "#pragma opt_propagation off\n" + pr + "void fn_80409D20(void) {\n")]
