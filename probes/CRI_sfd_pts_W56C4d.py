SCORE = ["fn_803FBE08"]
OLD = """            v = -1;
            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            if (t >= 0) {
                v = t;
            }
            if (v != -1) {"""
STM = "PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38)"
HEADP = "/* Fills in the rate defaults of the timing object from the streams once they are known. */"
REPL = {"base": []}
REPL["A"] = [(OLD, """            t = %s;
            v = t >= 0 ? t : -1;
            if (v != -1) {""" % STM)]
REPL["A2"] = [(OLD, """            v = (t = %s) >= 0 ? t : -1;
            if (v != -1) {""" % STM)]
for nm, body in (("B", """    s32 v = -1;
    s32 t = %s;
    if (t >= 0) {
        v = t;
    }
    return v;""" % STM), ("C", """    s32 t = %s;
    if (t >= 0) {
        return t;
    }
    return -1;""" % STM), ("C2", """    s32 t = %s;
    return t >= 0 ? t : -1;""" % STM), ("B2", """    s32 t;
    s32 v = -1;
    t = %s;
    if (t >= 0) {
        v = t;
    }
    return v;""" % STM), ("B3", """    s32 v;
    s32 t;
    v = -1;
    t = %s;
    if (t >= 0) {
        v = t;
    }
    return v;""" % STM)):
    REPL[nm] = [(HEADP, "static inline s32 PtsStmRate(SfdHn *hn) {\n" + body + "\n}\n\n" + HEADP),
                (OLD, """            v = PtsStmRate(hn);
            if (v != -1) {""")]
REPL["D"] = [(OLD, """            s32 v2 = -1;
            t = %s;
            if (t >= 0) {
                v2 = t;
            }
            v = v2;
            if (v != -1) {""" % STM)]
REPL["E"] = [(OLD, """            v = -1;
            if ((t = %s) >= 0) {
                v = t;
            }
            if (v != -1) {""" % STM)]
