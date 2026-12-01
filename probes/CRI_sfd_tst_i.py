SCORE = ["fn_803FEB30"]
L = """                for (i = 0; i < tst->f_010; i++) {
                    tst->hist[i] -= (s32)half;
                }"""
REPL = {}
REPL["n"] = [(L, L.replace("i", "n").replace("hnst", "hist"))]
REPL["d"] = [(L, L.replace("(i", "(d").replace(" i ", " d ").replace("i++", "d++").replace("[i]", "[d]"))]
REPL["blk"] = [(L, "                {\n                    s32 j;\n\n" + L.replace("(i", "(j").replace(" i ", " j ").replace("i++", "j++").replace("[i]", "[j]") + "\n                }")]
REPL["inl"] = [("static inline s32 SfdTstAverage", "static inline void SfdTstShift(SfdTst *tst, s32 v) {\n    s32 i;\n\n    for (i = 0; i < tst->f_010; i++) {\n        tst->hist[i] -= v;\n    }\n}\n\nstatic inline s32 SfdTstAverage"), (L, "                SfdTstShift(tst, half);")]
REPL["while"] = [(L, "                i = 0;\n                while (i < tst->f_010) {\n                    tst->hist[i] -= (s32)half;\n                    i++;\n                }")]
