SCORE = ["fn_803F3B80"]
B = "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n"
H = "s32 fn_803F3B80(SfdMpvHn *hn) {\n"
BV = {
 "w1": "    s32 r = 0;\n    while (hn->work == NULL) {\n        break;\n    }\n    return r;\n}\n",
 "w2": "    s32 r = 0;\n    do {\n        if (hn->work == NULL) {\n            break;\n        }\n    } while (0);\n    return r;\n}\n",
 "w3": "    s32 r = 0;\n    if (hn->work == NULL) goto end;\nend:\n    return r;\n}\n",
 "w6": "    if (hn->work == NULL) {\n    }\n    return 0;\n}\n",
 "w7": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r;\n    }\n    return r;\n}\n",
 "w8": "    s32 r;\n    if (hn->work == NULL) {\n    }\n    r = 0;\n    return r;\n}\n",
 "w9": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n        goto end;\n    }\nend:\n    return r;\n}\n",
 "wa": "    s32 r = 0;\n    if (hn->work) {\n    } else {\n    }\n    return r;\n}\n",
 "wb": "    s32 r = 0;\n    for (; hn->work == NULL;) {\n        break;\n    }\n    return r;\n}\n",
}
REPL = {}
for k, v in BV.items():
    REPL["%s4" % k] = [(B, H + v)]
    for lv in (1, 2):
        REPL["%s%d" % (k, lv)] = [(B, "#pragma optimization_level %d\n" % lv + H + v + "#pragma optimization_level reset\n")]
