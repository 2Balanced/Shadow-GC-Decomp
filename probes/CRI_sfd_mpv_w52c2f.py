SCORE = ["fn_803F4D04"]
REPL = {}
OLD = """    case 4:
        break;
    }
    return r;
}
"""
PRE = "#pragma opt_dead_assignments off\n#pragma opt_propagation off\n"
POST = "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n"
FN = "s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {\n"
NXT = "static inline void SfdMpvFrmSet(SfdMpvHn *hn, SfdMpvFrm *fr) {\n"
V = {
 "a": "    case 4:\n        d = 0;\n        break;\n    case 5:\n    default:\n        break;\n    }\n    return r;\n}\n",
 "b": "    case 4:\n        r = 0;\n        break;\n    case 5:\n    default:\n        break;\n    }\n    return r;\n}\n",
 "c": "    case 4:\n        d = 0;\n        break;\n    }\n    return r;\n}\n",
}
for k, v in V.items():
    REPL[k] = [(OLD, v), ("    s32 r = 0;\n    switch (w->x074) {\n", "    s32 r = 0;\n    s32 d;\n    switch (w->x074) {\n"), (FN, PRE + FN), (NXT, POST + NXT)]
    REPL[k + "n"] = [(OLD, v), ("    s32 r = 0;\n    switch (w->x074) {\n", "    s32 r = 0;\n    s32 d;\n    switch (w->x074) {\n")]
