SCORE = ["fn_803F5AA8"]
A = """            v = tbl[j].a;
            if (v != -1) {
                tbl[k].b = v + tbl[j].b;"""
REPL = {}
REPL["a"] = [(A, """            if (tbl[j].a != -1) {
                tbl[k].b = tbl[j].a + tbl[j].b;""")]
REPL["b"] = [("    s32 v;\n", "    s16 v;\n")]
REPL["c"] = REPL["a"] + [("    s32 v;\n", "    s16 v;\n")]
