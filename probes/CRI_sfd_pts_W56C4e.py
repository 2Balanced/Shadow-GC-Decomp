SCORE = ["fn_803FBE08"]
OLD = """            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            v = t >= 0 ? t : -1;
            if (v != -1) {"""
STM = "PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38)"
REPL = {"base": []}
REPL["Egoto"] = [(OLD, """            v = -1;
            goto L1;
        L1:
            t = %s;
            if (t >= 0) {
                v = t;
            }
            if (v != -1) {""" % STM)]
REPL["Edo"] = [(OLD, """            v = -1;
            do {
                t = %s;
            } while (0);
            if (t >= 0) {
                v = t;
            }
            if (v != -1) {""" % STM)]
REPL["Ado"] = [(OLD, """            do {
                t = %s;
            } while (0);
            v = t >= 0 ? t : -1;
            if (v != -1) {""" % STM)]
REPL["Agoto"] = [(OLD, """            goto L1;
        L1:
            t = %s;
            v = t >= 0 ? t : -1;
            if (v != -1) {""" % STM)]
