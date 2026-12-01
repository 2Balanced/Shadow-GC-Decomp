O = "void fn_80406F08(MwPly *ply) {\n    fn_8040773C(ply, (Sint32)(0.8 * ply->f1C8));\n}"
def F(body, pre=""):
    return [(O, pre + "void fn_80406F08(MwPly *ply) {\n" + body + "\n}")]
REPL = {}
REPL["a"] = F("    fn_8040773C(ply, (Sint32)(ply->f1C8 * 0.8));")
REPL["b"] = F("    fn_8040773C(ply, (Sint32)((double)ply->f1C8 * 0.8));")
REPL["c"] = F("    MwPly *p = ply;\n    fn_8040773C(p, (Sint32)(0.8 * p->f1C8));")
REPL["d"] = F("    fn_8040773C(ply, (Sint32)(0.8F * ply->f1C8));")
REPL["e"] = F("    Sint32 vol = (Sint32)(0.8 * ply->f1C8);\n    fn_8040773C(ply, vol);")
REPL["f"] = F("    fn_8040773C(ply, (Sint32)(0.8 * (double)(Sint32)ply->f1C8));")
REPL["g"] = F("    fn_8040773C(ply, (Sint32)(0.8 * ply->f1C8 + 0.0));")
REPL["h"] = F("    fn_8040773C(ply, (Sint32)(ply->f1C8 * 8 / 10.0));")
REPL["i"] = F("    fn_8040773C(ply, (Sint32)(ply->f1C8 * (8 / 10.0)));")
REPL["j"] = F("    fn_8040773C(ply, mwsfply_Mul(0.8, ply->f1C8));", "static inline Sint32 mwsfply_Mul(double r, Sint32 v) {\n    return (Sint32)(r * v);\n}\n\n")
REPL["k"] = F("    fn_8040773C(ply, mwsfply_Mul(ply->f1C8));", "static inline Sint32 mwsfply_Mul(Sint32 v) {\n    double d = v;\n    return (Sint32)(0.8 * d);\n}\n\n")
REPL["l"] = F("    fn_8040773C(ply, mwsfply_Mul(ply->f1C8));", "static inline Sint32 mwsfply_Mul(Sint32 v) {\n    return (Sint32)(0.8 * v);\n}\n\n")
SCORE = ["fn_80406F08"]
REPL["m"] = F("    Sint32 v = ply->f1C8;\n    ((void (*)(MwPly *, Sint32, Sint32))fn_8040773C)(ply, (Sint32)(0.8 * v), v);")
