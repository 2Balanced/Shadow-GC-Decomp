A = "#include \"CRI/c7.h\"\n"
REPL = {}
for n, p in [("o3", "#pragma optimization_level 3"), ("o2", "#pragma optimization_level 2"), ("o1", "#pragma optimization_level 1"),
             ("sz", "#pragma optimize_for_size on"), ("sch", "#pragma scheduling off"), ("pp", "#pragma peephole on"),
             ("o3s", "#pragma optimization_level 3\n#pragma optimize_for_size on"), ("o4s", "#pragma optimize_for_size on\n#pragma optimization_level 4")]:
    REPL[n] = [(A, A + p + "\n")]
SCORE = ["fn_8040102C", "fn_803FF848", "fn_80400810", "fn_8040067C", "fn_80400AD4"]
