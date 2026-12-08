"""cftcnv wave 59 (C5): fn_80409D20 with the coefficient tables as separate static arrays (alias
analysis can then tell the five stores apart)."""
SCORE = ["fn_80409D20"]
FN = "#pragma opt_unroll_loops off\n#pragma opt_propagation off\nvoid fn_80409D20(void) {\n"
BODY_OLD = """    Sint32 i;
    Float32 yv;
    Float32 *y = lbl_805DEFA0.y;
    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
    for (i = 0; i < 256; i++) {
        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
DECL = """static Uint32 lbl_805DEFA0_g;
static Float32 lbl_805DEFA4[256];
static Float32 lbl_805DF3A4[256];
static Float32 lbl_805DF7A4[256];
static Float32 lbl_805DFBA4[256];
static Uint32 lbl_805DFFA4[7];
static Float32 lbl_805DFFC0[256];
"""
PTR = """    Sint32 i;
    Float32 yv;
    Float32 *y = lbl_805DFFC0;
    Float32 *cbg = lbl_805DFBA4;
    Float32 *cbb = lbl_805DF7A4;
    Float32 *crr = lbl_805DEFA4;
    Float32 *crg = lbl_805DF3A4;
    for (i = 0; i < 256; i++) {
        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
IDX = """    Sint32 i;
    for (i = 0; i < 256; i++) {
        lbl_805DFFC0[i] = 1.164f * (Float32)(i - 16);
        lbl_805DFBA4[i] = -0.392f * (Float32)(i - 128);
        lbl_805DF7A4[i] = 2.017f * (Float32)(i - 128);
        lbl_805DEFA4[i] = 1.596f * (Float32)(i - 128);
        lbl_805DF3A4[i] = -0.813f * (Float32)(i - 128);
    }
"""
REPL = {"base": []}
for k, b in {"ptr": PTR, "idx": IDX}.items():
    for pk, pr in {"": "", "_pa": "#pragma opt_pointer_analysis on\n"}.items():
        for prop in ("p", "np"):
            fn = FN if prop == "p" else FN.replace("#pragma opt_propagation off\n", "")
            REPL[k + pk + "_" + prop] = [(FN, DECL + pr + fn), (BODY_OLD, b)]
            if prop == "np":
                REPL[k + pk + "_" + prop].append(("#pragma opt_propagation reset\n#pragma opt_unroll_loops reset", "#pragma opt_unroll_loops reset"))
