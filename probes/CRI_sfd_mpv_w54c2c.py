SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"e1": "    s32 r = 0;\n    s32 y;\n    if (hn->work == NULL) {\n        y = r;\n        r = y;\n    }\n    return r;\n",
"e2": "    s32 r = 0;\n    s32 y = r;\n    if (hn->work == NULL) {\n        r = y;\n    }\n    return r;\n",
"e3": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r += 0;\n    }\n    return r;\n",
"e4": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r |= r;\n    }\n    return r;\n",
"e5": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r + 0;\n    }\n    return r;\n",
"e6": "    s32 y = 0;\n    s32 r = y;\n    if (hn->work == NULL) {\n        r = y;\n    }\n    return r;\n",
"e7": "    s32 r = 0;\n    s32 y;\n    y = r;\n    if (hn->work == NULL) {\n        r = y;\n    }\n    return y;\n",
"e8": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r *= 1;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_propagation off", "opt_lifetimes off\n#pragma opt_propagation off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_lifetimes off\n#pragma opt_propagation off\n#pragma opt_dead_assignments off", "opt_common_subs off\n#pragma opt_propagation off"]:
    pn = p.replace("\n#pragma ", "+").replace(" off", "").replace("opt_", "") if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
