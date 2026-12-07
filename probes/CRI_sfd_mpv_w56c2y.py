SCORE = ["fn_803F3B80"]
B = "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n"
BV = {
 "a": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n",
 "b": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r;\n    r = 0;\n    if (hn->work == NULL) {\n    }\n    return r;\n}\n",
 "c": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    if (hn->work == NULL) {\n        return 0;\n    }\n    return 0;\n}\n",
 "d": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work != NULL) {\n        return r;\n    }\n    return r;\n}\n",
 "e": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        r = 0;\n    }\n    return r;\n}\n",
 "f": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    hn->work == NULL;\n    return r;\n}\n",
 "g": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r;\n    if (hn->work == NULL) {\n        r = 0;\n    } else {\n        r = 0;\n    }\n    return r;\n}\n",
 "h": "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        return r;\n    }\n    return r;\n}\n",
}
REPL = {}
for k, v in BV.items():
    for lv in (1, 2, 3):
        REPL["%s%d" % (k, lv)] = [(B, "#pragma optimization_level %d\n" % lv + v + "#pragma optimization_level reset\n")]
