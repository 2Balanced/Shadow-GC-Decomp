SCORE = ["fn_803F36D8"]
A = """        ref = (s32 *)(pic - 8);
        if (*ref != 1) {"""
REPL = {}
REPL["a"] = [(A, """        ref = (s32 *)pic - 2;
        if (*ref != 1) {""")]
REPL["b"] = [(A, """        if (*(ref = (s32 *)(pic - 8)) != 1) {""")]
REPL["c"] = [(A, """        ref = (s32 *)(pic - 8);
        if (((s32 *)pic)[-2] != 1) {""")]
REPL["d"] = [(A, """        ref = &((s32 *)pic)[-2];
        if (*ref != 1) {""")]
for k in list(REPL):
    REPL[k + "h"] = REPL[k] + [("    s32 *ref;\n    s32 err;\n    fn_803F1358(lock);", "    s32 *ref;\n    fn_803F1358(lock);"), ("    s32 lock[2];\n", "    s32 err;\n    s32 lock[2];\n")]
