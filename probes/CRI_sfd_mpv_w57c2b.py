SCORE = ["fn_803F3B80"]
B = "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n"
H = "s32 fn_803F3B80(SfdMpvHn *hn) {\n"
BV = {
 "g": "    s32 x = 0;\n    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        x = 1;\n    }\n    return r;\n}\n",
 "h": "    s32 r;\n    s32 x;\n    SfdMpvWork *w;\n    x = 0;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        x = r;\n    }\n    return r;\n}\n",
 "i": "    s32 x = 0;\n    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        x = 0;\n    }\n    return r;\n}\n",
 "j": "    SfdMpvWork *w;\n    s32 r;\n    s32 x;\n    x = 0;\n    w = hn->work;\n    r = x;\n    if (w == NULL) {\n        x = 1;\n    }\n    return r;\n}\n",
 "k": "    s32 r;\n    SfdMpvWork *w;\n    s32 x;\n    r = 0;\n    w = hn->work;\n    x = r;\n    if (w == NULL) {\n        x = 1;\n    }\n    return x;\n}\n",
}
REPL = {}
for k, v in BV.items():
    REPL["%s1" % k] = [(B, "#pragma optimization_level 1\n" + H + v + "#pragma optimization_level reset\n")]
