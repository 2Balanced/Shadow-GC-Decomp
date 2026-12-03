L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
INL = "static inline void sfxz_Fill(unsigned long *tbl, long from, long to, unsigned long val) {\n    long k;\n    for (k = from; k < to; k++) {\n        tbl[k] = val;\n    }\n}\n\n"
ANCH = "/* The Z table: 0 below index 9"
REPL = {
 "fill": [(ANCH, INL + ANCH), (L0, "    sfxz_Fill(tbl, 0, 9, 0);\n")],
 "fill2": [(ANCH, INL.replace("long from", "int from").replace("long k", "int k") + ANCH), (L0, "    sfxz_Fill(tbl, 0, 9, 0);\n")],
 "imi": [(L0, L0.replace("= 0;", "= i - i;"))],
 "zvar": [(L0, "    {\n        unsigned long z = 0;\n        for (i = 0; i < 9; i++) {\n            tbl[i] = z;\n        }\n    }\n")],
 "while": [(L0, "    i = 0;\n    while (i < 9) {\n        tbl[i++] = 0;\n    }\n")],
 "ptr": [(L0, "    for (i = 0; i < 9; i++) {\n        *(tbl + i) = 0;\n    }\n")],
 "neg": [(L0, "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0UL;\n    }\n")],
 "flt": [(L0, "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0.0f;\n    }\n")],
 "chr": [(L0, "    for (i = 0; i < 9; i++) {\n        tbl[i] = '\0';\n    }\n")],
 "null": [(L0, "    for (i = 0; i < 9; i++) {\n        tbl[i] = (unsigned long)(void *)0;\n    }\n")],
 "ul": [(L0, "    for (i = 0; i < 9; i++) {\n        tbl[i] = (lo - lo);\n    }\n")],
}
SCORE = ["fn_803D22F4", "fn_803D1C04"]
