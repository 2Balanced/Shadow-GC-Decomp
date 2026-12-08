"""cftcnv wave 59 (C5): the GQR word and the four Cb/Cr tables as one struct (fn_8040977C takes
those table pointers from c, as retail's reload of c shows), the Y table a separate static (so
fn_80409D20 can still sink the y store behind the Cb stores)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5s as S
SCORE = ["fn_80409D20", "fn_8040977C"]
SEP = """static Uint32 lbl_805DEFA0;                                     /* GQR4 */
static Float32 lbl_805DEFA4[256];                               /* 1.596 (Cr - 128) */
static Float32 lbl_805DF3A4[256];                               /* -0.813 (Cr - 128) */
static Float32 lbl_805DF7A4[256];                               /* 2.017 (Cb - 128) */
static Float32 lbl_805DFBA4[256];                               /* -0.392 (Cb - 128) */
static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));  /* 1.164 (Y - 16) */
"""
H1 = """typedef struct CftCoef {
    Uint32 gqr;
    Float32 cr_r[256];
    Float32 cr_g[256];
    Float32 cb_b[256];
    Float32 cb_g[256];
} CftCoef;
static CftCoef lbl_805DEFA0;
static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));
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
    ytab = lbl_805DFFC0;
"""
D9_OLD = """    Float32 *cbg = lbl_805DFBA4;
    Float32 *cbb = lbl_805DF7A4;
    Float32 *crr = lbl_805DEFA4;
    Float32 *crg = lbl_805DF3A4;
"""
D9_NEW = """    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
"""
COM = [(SEP, H1), (D9_OLD, D9_NEW)]
REPL = {"base": []}
REPL["h1"] = COM + [("    Uint32 *c;\n", "    CftCoef *c;\n"), (T77_OLD, T77_NEW)]
REPL["h1_v1"] = REPL["h1"] + [("""    asm {
        mfspr r0, GQR4
        li r6, 4
        lwz r5, c
        oris r6, r6, 4
        stw r0, 0(r5)
        mtspr GQR4, r6
    }
""", """    asm {
        mfspr g, GQR4
        li q, 4
        lwz cp, c
        oris q, q, 4
        stw g, 0(cp)
        mtspr GQR4, q
    }
"""), ("""    asm {
        lwz r3, c
        lwz r0, 0(r3)
        mtspr GQR4, r0
    }
}
""", """    asm {
        lwz cp, c
        lwz g, 0(cp)
        mtspr GQR4, g
    }
}
"""), ("    register Float32 alpha;\n    Uint32 *c;", "    register Float32 alpha;\n    register Uint32 g, q;\n    register Uint32 *cp;\n    Uint32 *c;")]
F2 = S.variant(S.MODEL + S.GQ)[0][1]
REPL["h1_model"] = COM + [(S.F, F2.replace("    Uint32 *c;\n", "    CftCoef *c;\n").replace(T77_OLD, T77_NEW))]
