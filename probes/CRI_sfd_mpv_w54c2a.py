SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"n1": "    s32 r = 0;\n    s32 z = 0;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"n2": "    s32 r;\n    s32 z = 0;\n    r = z;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"n3": "    s32 z = 0;\n    s32 r = z;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"n4": "    void *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        w = NULL;\n    }\n    return r;\n",
"n5": "    s32 r = 0;\n    s32 t;\n    if (hn->work == NULL) {\n        t = r;\n    }\n    return r;\n",
"n6": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r;\n    }\n    return r;\n",
"n7": "    s32 r = 0;\n    s32 t = 0;\n    if (hn->work == NULL) {\n        t = r;\n    }\n    return r;\n",
"n8": "    s32 r = 0;\n    s32 t = 0;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_lifetimes off\n#pragma opt_propagation off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_lifetimes off"]:
    pn = p.replace("\n#pragma ", "+").replace(" off", "").replace("opt_", "") if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
