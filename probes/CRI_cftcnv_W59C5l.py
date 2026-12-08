"""cftcnv wave 59 (C5): fn_80409D20 against the .bss layout: the tables as separate statics (one
pool) in the layout retail needs; y 32-byte aligned after cb_g."""
SCORE = ["fn_80409D20"]
STRUCT = """typedef struct CftCoef {
    Uint32 gqr;             /* 0x0000 */
    Float32 cr_r[256];      /* 0x0004: 1.596 (Cr - 128) */
    Float32 cr_g[256];      /* 0x0404: -0.813 (Cr - 128) */
    Float32 cb_b[256];      /* 0x0804: 2.017 (Cb - 128) */
    Float32 cb_g[256];      /* 0x0C04: -0.392 (Cb - 128) */
    Uint32 save[7];         /* 0x1004 */
    Float32 y[256];         /* 0x1020: 1.164 (Y - 16) */
} CftCoef;
"""
DECL = "static CftCoef lbl_805DEFA0;\n"
D9 = """    Float32 *y = lbl_805DEFA0.y;
    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
"""
C77 = """    ytab = c->y;
    crr = c->cr_r;
    cbb = c->cb_b;
    crg = c->cr_g;
    cbg = c->cb_g;
"""
REPL = {"base": []}
# H1: struct of gqr + four Cb/Cr tables, y a separate 32-aligned static
S1 = STRUCT.replace("    Uint32 save[7];         /* 0x1004 */\n    Float32 y[256];         /* 0x1020: 1.164 (Y - 16) */\n", "")
REPL["h1"] = [(STRUCT, S1), (DECL, DECL + "static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));\n"),
              (D9, D9.replace("lbl_805DEFA0.y", "lbl_805DFFC0")), (C77, C77.replace("c->y", "lbl_805DFFC0"))]
REPL["h1b"] = [(STRUCT, S1.replace("Float32 cb_g[256];      /* 0x0C04: -0.392 (Cb - 128) */\n", "Float32 cb_g[256];      /* 0x0C04: -0.392 (Cb - 128) */\n    Uint32 save[7];\n")), (DECL, DECL + "static Float32 lbl_805DFFC0[256];\n"),
              (D9, D9.replace("lbl_805DEFA0.y", "lbl_805DFFC0")), (C77, C77.replace("c->y", "lbl_805DFFC0"))]
# H2: all separate, named in the order retail's layout needs, y aligned
SEP = """static Uint32 lbl_805DEFA0;
static Float32 lbl_805DEFA4[256];
static Float32 lbl_805DF3A4[256];
static Float32 lbl_805DF7A4[256];
static Float32 lbl_805DFBA4[256];
static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));
"""
REPL["h2"] = [(DECL, SEP), (D9, D9.replace("lbl_805DEFA0.y", "lbl_805DFFC0").replace("lbl_805DEFA0.cb_g", "lbl_805DFBA4").replace("lbl_805DEFA0.cb_b", "lbl_805DF7A4").replace("lbl_805DEFA0.cr_r", "lbl_805DEFA4").replace("lbl_805DEFA0.cr_g", "lbl_805DF3A4")),
              ("    c = &lbl_805DEFA0;\n", "    c = (CftCoef *)&lbl_805DEFA0;\n"),
              (C77, "    crr = lbl_805DEFA4;\n    crg = lbl_805DF3A4;\n    cbb = lbl_805DF7A4;\n    cbg = lbl_805DFBA4;\n    ytab = lbl_805DFFC0;\n")]
