SCORE = ["fn_803F85A0", "fn_803F861C"]
REPL = {}
REPL["a"] = [("fn_803D9EF0(mpv, i, *val++);", "fn_803D9EF0(mpv, i, val[i]);"), ("fn_803D9E60(mpv, i, val++);", "fn_803D9E60(mpv, i, &val[i]);")]
REPL["b"] = REPL["a"] + [("    void *mpv = hn->work->mpv;\n    s32 n;\n    s32 i;\n", "    void *mpv = hn->work->mpv;\n    s32 i;\n    s32 n;\n")]
