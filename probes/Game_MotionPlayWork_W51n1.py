"""Wave 51 (M1): fn_804175C8 - colsim wants the do-while's second loop counter numbered above the
last loop's counter (v56 > v57) and that loop's layer above the second loop's index: own counters
for those loops, declared in several places."""
import itertools
ML = ("            for (i = 0; i < work->m_layerCount; i++) {\n                index = work->m_order[i];\n                if (index == -1) {\n                    break;\n                }\n                if (s_done[index] != 0) {")
FL = ("        for (i = 0; i < work->m_layerCount; i++) {\n            index = work->m_order[i];\n            if (index == -1) {\n                break;\n            }\n            layer = &work->m_layers[index];\n            if (!(layer->m_flags & 4)) {\n                continue;\n            }\n            if (i == 0) {")
D0 = "extern \"C\" void fn_804175C8(MotionPlayWork *work) {\n    int j;\n"
DECLS = ["    int j;\n", "    int index;\n", "    int parent;\n", "    MotionLayer *layer;\n", "    int i;\n", "    int again;\n", "    MotionLayer *base;\n", "    Mtx34f *top;\n"]
REPL = {}
for mpos in [None] + list(range(len(DECLS))):
    for npos in [None] + list(range(len(DECLS))):
        if mpos is None and npos is None:
            continue
        reps = []
        if mpos is not None:
            reps.append((ML, ML.replace("for (i = 0; i < work->m_layerCount; i++)", "for (m = 0; m < work->m_layerCount; m++)").replace("work->m_order[i]", "work->m_order[m]")))
        if npos is not None:
            reps.append((FL, FL.replace("for (i = 0; i < work->m_layerCount; i++)", "for (n = 0; n < work->m_layerCount; n++)").replace("work->m_order[i]", "work->m_order[n]").replace("if (i == 0)", "if (n == 0)")))
        # declarations: insert after the chosen anchor decl inside fn_804175C8 (first occurrence after D0)
        ins = {}
        if mpos is not None: ins.setdefault(mpos, []).append("    int m;\n")
        if npos is not None: ins.setdefault(npos, []).append("    int n;\n")
        head = D0.replace("    int j;\n", "")
        body = ""
        for k, d in enumerate(DECLS):
            pass
        REPL["m%s_n%s" % (mpos, npos)] = (reps, ins)
# build the declaration replacement: the function's declaration block, rewritten
BLOCK = ("    int j;\n    int index;\n    int moved = 0;\n    int parent;\n    MotionLayer *layer;\n    int i;\n    int again;\n    MotionLayer *base;\n"
         "    MotionBody *header;\n    MotionWeightScale *scale;\n    float weight;\n    Vec3f *dst;\n    Vec3f *src;\n    Mtx34f *top;\n")
for name, (reps, ins) in list(REPL.items()):
    nb = BLOCK
    for k in sorted(ins, reverse=True):
        d = DECLS[k]
        nb = nb.replace(d, d + "".join(ins[k]), 1)
    REPL[name] = [(D0[:-len("    int j;\n")] + BLOCK, D0[:-len("    int j;\n")] + nb)] + reps
SCORE = ["fn_804175C8"]
