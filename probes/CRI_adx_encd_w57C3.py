"""Wave 57 (C3): fn_803BF188's second-loop preheader: an extra copy (deleted by the allocator's
coalescing) ahead of the walker's mr in pass 0, so the lfd is scheduled before the walker copy."""
SCORE = ["fn_803BF188"]
P = """    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    for (i = 0; i < enc->f44; i++) {
        s = src[0];
"""
END = "        adxenc_Decode(pred->next, d);\n        src++;\n    }\n"
DECL = "    s32 code;\n\n    adxenc_SetHist(pred, enc->f88[ch]"
V = {
 "p1": [(P, P.replace("    for (i", "    p = src;\n    for (i").replace("src[0]", "p[0]")), (END, END.replace("src++", "p++")),
        (DECL, "    s32 code;\n    s16 *p;\n\n    adxenc_SetHist(pred, enc->f88[ch]")],
 "p2": [(P, "    p = src;\n" + P.replace("src[0]", "p[0]")), (END, END.replace("src++", "p++")),
        (DECL, "    s32 code;\n    s16 *p;\n\n    adxenc_SetHist(pred, enc->f88[ch]")],
 "p3": [(P, P.replace("    for (i", "    p = src;\n    for (i").replace("src[0]", "*p")), (END, END.replace("src++", "p++")),
        (DECL, "    s32 code;\n    s16 *p;\n\n    adxenc_SetHist(pred, enc->f88[ch]")],
 "p4": [(P, P.replace("    for (i", "    p = src;\n    for (i").replace("src[0]", "p[0]")), (END, END.replace("src++", "p++")),
        ("    s16 *src = enc->f90[ch];\n", "    s16 *src = enc->f90[ch];\n    s16 *p;\n")],
}
REPL = {"base": []}
REPL.update(V)
REPL["p5"] = [(P, P.replace("    for (i", "    p = src;\n    for (i").replace("src[0]", "*p++")), (END, END.replace("        src++;\n", "")),
              (DECL, "    s32 code;\n    s16 *p;\n\n    adxenc_SetHist(pred, enc->f88[ch]")]
REPL["p6"] = [(P, P.replace("    for (i = 0;", "    for (i = 0, p = src;").replace("src[0]", "*p")), (END, END.replace("src++", "p++")),
              (DECL, "    s32 code;\n    s16 *p;\n\n    adxenc_SetHist(pred, enc->f88[ch]")]
