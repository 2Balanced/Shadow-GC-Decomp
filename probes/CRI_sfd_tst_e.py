SCORE = ["fn_803FEB30"]
A = """        if ((diff = t->a - now) < 0) {
            adiff = -diff;
        } else {
            adiff = diff;
        }
        if (adiff > t->b * tst->p148.a / tst->p148.b) {"""
H = "static inline s32 SfdTstAverage"
DEFA = "static inline s32 SfdTstOverA(s64 lim, s64 v) {\n    return v > lim;\n}\n\n"
DEFB = "static inline s32 SfdTstOverB(s64 v, s64 lim) {\n    return v > lim;\n}\n\n"
LIM = "t->b * tst->p148.a / tst->p148.b"
SEL = "(diff < 0) ? -diff : diff"
REPL = {}
REPL["a1"] = [(H, DEFA + H), (A, "        diff = t->a - now;\n        if (SfdTstOverA(%s, %s)) {" % (LIM, SEL))]
REPL["b1"] = [(H, DEFB + H), (A, "        diff = t->a - now;\n        if (SfdTstOverB(%s, %s)) {" % (SEL, LIM))]
IE = """        if ((diff = t->a - now) < 0) {
            adiff = -diff;
        } else {
            adiff = diff;
        }
"""
REPL["a2"] = [(H, DEFA + H), (A, IE + "        if (SfdTstOverA(%s, adiff)) {" % LIM)]
REPL["b2"] = [(H, DEFB + H), (A, IE + "        if (SfdTstOverB(adiff, %s)) {" % LIM)]
IE2 = IE.replace("if ((diff = t->a - now) < 0)", "diff = t->a - now;\n        if (diff < 0)").replace("        diff = t->a - now;\n        if (diff < 0)", "        diff = t->a - now;\n        if (diff < 0)")
REPL["a3"] = [(H, DEFA + H), (A, IE2 + "        if (SfdTstOverA(%s, adiff)) {" % LIM)]
REPL["b3"] = [(H, DEFB + H), (A, IE2 + "        if (SfdTstOverB(adiff, %s)) {" % LIM)]
HS = "hist[tst->f_014++ % tst->f_010] = diff;"
REPL["w1"] = [("    s32 n;\n", "    s32 n;\n    s32 e;\n"), (A, "        diff = t->a - now;\n        e = diff;\n        if (diff < 0) {\n            diff = -diff;\n        }\n        if (diff > t->b * tst->p148.a / tst->p148.b) {"), (HS, "hist[tst->f_014++ % tst->f_010] = e;")]
REPL["w2"] = [(A, "        diff = t->a - now;\n        if (diff < 0) {\n            diff = -diff;\n        }\n        if (diff > t->b * tst->p148.a / tst->p148.b) {"), (HS, "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["w3"] = [(A, "        if ((diff = t->a - now) < 0) {\n            diff = -diff;\n        }\n        if (diff > t->b * tst->p148.a / tst->p148.b) {"), (HS, "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["w4"] = [("    s32 n;\n", "    s32 n;\n    s32 e;\n"), (A, "        diff = t->a - now;\n        e = diff;\n        if (diff < 0) {\n            diff = -diff;\n        }\n        if (diff > t->b * tst->p148.a / tst->p148.b) {"), (HS, "hist[tst->f_014++ % tst->f_010] = e;"), ("    s32 e;\n", "    s64 e;\n")]
REPL["t1"] = [(A, "        adiff = ((diff = t->a - now) < 0) ? -diff : diff;\n        if (adiff > t->b * tst->p148.a / tst->p148.b) {")]
REPL["t2"] = [(A, "        if ((((diff = t->a - now) < 0) ? -diff : diff) > t->b * tst->p148.a / tst->p148.b) {")]
REPL["t3"] = [(A, "        adiff = ((diff = t->a - now) >= 0) ? diff : -diff;\n        if (adiff > t->b * tst->p148.a / tst->p148.b) {")]
