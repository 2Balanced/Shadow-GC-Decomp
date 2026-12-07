SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"d1": "    s32 r = 0;\n    s32 t;\n    if (hn->work == NULL) {\n        t = 5;\n    }\n    return r;\n",
"d2": "    s32 t;\n    s32 r = 0;\n    if (hn->work == NULL) {\n        t = 5;\n    }\n    return r;\n",
"d3": "    s32 r;\n    s32 t;\n    r = 0;\n    if (hn->work == NULL) {\n        t = 1;\n    }\n    return r;\n",
"d4": "    s32 r = 0;\n    void *w;\n    if (hn->work == NULL) {\n        w = hn;\n    }\n    return r;\n",
"d5": "    s32 r = 0;\n    s32 t = 1;\n    if (hn->work == NULL) {\n        t = 2;\n    }\n    return r;\n",
"d6": "    s32 r = 0;\n    if (hn->work == NULL) {\n        hn = NULL;\n    }\n    return r;\n",
"d7": "    s32 r = 0;\n    if (hn->work == NULL) {\n        hn = hn;\n    }\n    return r;\n",
"d8": "    s32 r = 0;\n    void *w = hn->work;\n    if (w == NULL) {\n        w = hn;\n    }\n    return r;\n",
}
REPL = {}
for p in ["opt_dead_assignments off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_lifetimes off\n#pragma opt_propagation off\n#pragma opt_dead_assignments off"]:
    pn = p.replace("\n#pragma ", "+").replace(" off", "").replace("opt_", "") if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
