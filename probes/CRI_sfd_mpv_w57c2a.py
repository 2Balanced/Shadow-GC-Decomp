SCORE = ["fn_803F3B80"]
B = "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n"
H = "s32 fn_803F3B80(SfdMpvHn *hn) {\n"
BV = {
 "a": "    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    s32 x;\n    if (w == NULL) {\n        x = 0;\n    }\n    return r;\n}\n",
 "b": "    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    s32 x;\n    if (w == NULL) {\n        x = r;\n    }\n    return r;\n}\n",
 "c": "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        w = NULL;\n    }\n    return r;\n}\n",
 "d": "    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        w = 0;\n    }\n    return r;\n}\n",
 "e": "    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n    }\n    return r;\n}\n",
 "f": "    s32 x;\n    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        x = 1;\n    }\n    return r;\n}\n",
}
REPL = {}
for k, v in BV.items():
    for lv in (1, 2):
        REPL["%s%d" % (k, lv)] = [(B, "#pragma optimization_level %d\n" % lv + H + v + "#pragma optimization_level reset\n")]
    REPL["%s1da" % k] = [(B, "#pragma optimization_level 1\n#pragma opt_dead_assignments off\n" + H + v + "#pragma opt_dead_assignments reset\n#pragma optimization_level reset\n")]
