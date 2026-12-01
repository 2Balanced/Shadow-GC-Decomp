SCORE = ["fn_803FEB30"]
B = """                tst->f_178 = ref->a;
                half = adj * lim / 2;
                tst->f_180 = now + half;
"""
REPL = {}
REPL["r1"] = [(B, """                half = adj * lim / 2;
                tst->f_178 = ref->a;
                tst->f_180 = now + half;
""")]
REPL["r2"] = [(B, """                tst->f_178 = ref->a;
                tst->f_180 = now + (half = adj * lim / 2);
""")]
REPL["r3"] = [(B, """                tst->f_178 = ref->a;
                half = lim * adj / 2;
                tst->f_180 = now + half;
""")]
REPL["r4"] = [(B, """                tst->f_178 = ref->a;
                half = adj * lim / 2;
                tst->f_180 = half + now;
""")]
REPL["r5"] = [(B, """                tst->f_178 = ref->a;
                half = adj * lim;
                half /= 2;
                tst->f_180 = now + half;
""")]
REPL["r6"] = [("static inline void SfdTstShift(SfdTst *tst, s32 v)", "static inline void SfdTstShift(SfdTst *tst, s64 v)")]
