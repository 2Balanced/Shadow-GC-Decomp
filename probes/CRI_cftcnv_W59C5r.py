"""cftcnv wave 59 (C5): fn_80409D20 with one coefficient struct (as fn_8040977C's reload of c
suggests): store orders and forms."""
import itertools
SCORE = ["fn_80409D20"]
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
T77_OLD = """    crr = lbl_805DEFA4;
    crg = lbl_805DF3A4;
    cbb = lbl_805DF7A4;
    cbg = lbl_805DFBA4;
    ytab = lbl_805DFFC0;
"""
T77_NEW = """    crr = lbl_805DEFA0.cr_r;
    crg = lbl_805DEFA0.cr_g;
    cbb = lbl_805DEFA0.cb_b;
    cbg = lbl_805DEFA0.cb_g;
    ytab = lbl_805DEFA0.y;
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
L_OLD = """        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
"""
ST = {"cbg": "        *cbg++ = -0.392f * (Float32)(i - 128);\n", "cbb": "        *cbb++ = 2.017f * (Float32)(i - 128);\n",
      "crr": "        *crr++ = 1.596f * (Float32)(i - 128);\n", "crg": "        *crg++ = -0.813f * (Float32)(i - 128);\n"}
YV = "        yv = 1.164f * (Float32)(i - 16);\n"
YS = "        *y++ = yv;\n"
BASE = [(SEP, STRUCT), ("    Uint32 *c;\n", "    CftCoef *c;\n"), (T77_OLD, T77_NEW), (D9_OLD, D9_S)]
REPL = {"base": []}
for pos in range(5):
    order = ["cbg", "cbb", "crr", "crg"]
    body = [ST[k] for k in order]
    body.insert(pos, YS)
    REPL["y%d" % pos] = BASE + [(L_OLD, YV + "".join(body))]
    REPL["y%d_np" % pos] = BASE + [(L_OLD, YV + "".join(body)), ("#pragma opt_propagation off\nvoid fn_80409D20", "void fn_80409D20")]
