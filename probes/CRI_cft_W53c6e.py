REPL = {}
for n in (2, 3, 4):
    REPL["d%d" % n] = [("    void *f18[5];\n", "    void *f18[%d];\n" % n)]
REPL["a1d4"] = [("    void *f18[5];\n", "    void *f18[4];\n"), ("    void *f10[2];\n", "    void *f10[1];\n")]
SCORE = ["fn_8040A044"]
