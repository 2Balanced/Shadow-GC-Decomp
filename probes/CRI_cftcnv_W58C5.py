"""cftcnv wave 58 (C5): fn_80409D20 probes (the y product as a declared local, the coefficient
table's address as a local)."""
SCORE = ["fn_80409D20"]
OLD = """    Sint32 i;
    Float32 *y = lbl_805DEFA0.y;
    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
    for (i = 0; i < 256; i++) {
        *y++ = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
DECL = """    Float32 *y = lbl_805DEFA0.y;
    Float32 *cbg = lbl_805DEFA0.cb_g;
    Float32 *cbb = lbl_805DEFA0.cb_b;
    Float32 *crr = lbl_805DEFA0.cr_r;
    Float32 *crg = lbl_805DEFA0.cr_g;
"""
L1 = """    for (i = 0; i < 256; i++) {
        yv = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *y++ = yv;
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
L0 = """    for (i = 0; i < 256; i++) {
        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
REPL = {"base": []}
for k, d in {"a": "    Sint32 i;\n    Float32 yv;\n" + DECL, "b": "    Float32 yv;\n    Sint32 i;\n" + DECL,
             "c": "    Sint32 i;\n" + DECL + "    Float32 yv;\n"}.items():
    REPL["y3" + k] = [(OLD, d + L1)]
    REPL["y1" + k] = [(OLD, d + L0)]
FN = "void fn_80409D20(void) {\n"
for k in list(REPL):
    if k == "base":
        continue
    for p in ("opt_propagation", "opt_lifetimes", "opt_common_subs"):
        REPL[k + "_" + p[4:8]] = REPL[k] + [(FN, "#pragma %s off\n" % p + FN), ("#pragma opt_unroll_loops reset", "#pragma %s reset\n#pragma opt_unroll_loops reset" % p)]
for k in ("y3a_prop", "y1a_prop", "y3a", "base"):
    for m in ("once", "twice"):
        REPL[k + "_s" + m] = REPL[k] + [(FN, "#pragma scheduling %s\n" % m + FN), ("#pragma opt_unroll_loops reset", "#pragma scheduling reset\n#pragma opt_unroll_loops reset")]
DECLC = DECL.replace("lbl_805DEFA0.", "c->")
PROP = [(FN, "#pragma opt_propagation off\n" + FN), ("#pragma opt_unroll_loops reset", "#pragma opt_propagation reset\n#pragma opt_unroll_loops reset")]
for k, d in {"c1": "    CftCoef *c = &lbl_805DEFA0;\n    Sint32 i;\n    Float32 yv;\n" + DECLC,
             "c2": "    Sint32 i;\n    CftCoef *c = &lbl_805DEFA0;\n    Float32 yv;\n" + DECLC,
             "c3": "    Sint32 i;\n    Float32 yv;\n    CftCoef *c = &lbl_805DEFA0;\n" + DECLC,
             "c4": "    Sint32 i;\n    Float32 yv;\n" + DECLC.replace("    Float32 *crg = c->cr_g;\n", "    Float32 *crg = c->cr_g;\n    CftCoef *c = &lbl_805DEFA0;\n") ,
             }.items():
    if k == "c4":
        continue
    REPL["y1" + k] = [(OLD, d + L0)] + PROP
PA = [(FN, "#pragma opt_pointer_analysis on\n" + FN), ("#pragma opt_unroll_loops reset", "#pragma opt_pointer_analysis reset\n#pragma opt_unroll_loops reset")]
for k in ("base", "y1a", "y3a", "y1a_prop", "y3a_prop"):
    REPL[k + "_pa"] = REPL[k] + PA
L2 = """    for (i = 0; i < 256; i++) {
        lbl_805DEFA0.y[i] = 1.164f * (Float32)(i - 16);
        lbl_805DEFA0.cb_g[i] = -0.392f * (Float32)(i - 128);
        lbl_805DEFA0.cb_b[i] = 2.017f * (Float32)(i - 128);
        lbl_805DEFA0.cr_r[i] = 1.596f * (Float32)(i - 128);
        lbl_805DEFA0.cr_g[i] = -0.813f * (Float32)(i - 128);
    }
"""
REPL["glob"] = [(OLD, "    Sint32 i;\n" + L2)]
REPL["glob_pa"] = [(OLD, "    Sint32 i;\n" + L2)] + PA
