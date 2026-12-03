L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
H = "static inline void sfxz_MakeZtbl(unsigned long *tbl, unsigned long lo, unsigned long hi) {\n    long i;\n"
REPL = {
 "declinit": [(H, H.replace("long i;", "long i = 0;")), (L0, L0.replace("for (i = 0;", "for (;"))],
 "param": [(H, "static inline void sfxz_MakeZtbl(unsigned long *tbl, unsigned long lo, unsigned long hi, long i) {\n"), (L0, L0.replace("for (i = 0;", "for (;")),
           ("sfxz_MakeZtbl(ztbl, lo, hi);", "sfxz_MakeZtbl(ztbl, lo, hi, 0);"), ("sfxz_MakeZtbl(tbl, lo, hi);", "sfxz_MakeZtbl(tbl, lo, hi, 0);")],
 "param2": [(H, "static inline void sfxz_MakeZtbl(unsigned long *tbl, unsigned long lo, unsigned long hi, long i) {\n"),
           ("sfxz_MakeZtbl(ztbl, lo, hi);", "sfxz_MakeZtbl(ztbl, lo, hi, 0);"), ("sfxz_MakeZtbl(tbl, lo, hi);", "sfxz_MakeZtbl(tbl, lo, hi, 0);")],
 "early": [(H, H.replace("long i;", "long i;\n    i = 0;")), (L0, L0.replace("for (i = 0;", "for (;"))],
 "dowhile": [(L0, "    i = 0;\n    do {\n        tbl[i] = 0;\n        i++;\n    } while (i < 9);\n")],
 "while": [(L0, "    i = 0;\n    while (i < 9) {\n        tbl[i] = 0;\n        i++;\n    }\n")],
 "ptr": [(L0, "    {\n        unsigned long *p = tbl;\n        for (i = 0; i < 9; i++) {\n            *p++ = 0;\n        }\n    }\n")],
 "ptr2": [(L0, "    for (i = 0; i < 9; i++) {\n        *tbl++ = 0;\n    }\n    tbl -= 9;\n")],
}
SCORE = ["fn_803D22F4"]
