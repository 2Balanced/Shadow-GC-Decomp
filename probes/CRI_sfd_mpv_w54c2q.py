SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"v1": "    (void)(hn->work == NULL);\n    return 0;\n",
"v2": "    hn->work == NULL;\n    return 0;\n",
"v3": "    if (hn->work == NULL);\n    return 0;\n",
"v4": "    s32 r = 0;\n    (void)(hn->work == NULL);\n    return r;\n",
"v5": "    s32 r = 0;\n    hn->work ? 0 : 0;\n    return r;\n",
"v6": "    s32 r = 0;\n    (void)(hn->work != NULL && r);\n    return r;\n",
"v7": "    s32 r = 0;\n    if (hn->work == NULL && r) {\n        r = 1;\n    }\n    return r;\n",
"v8": "    s32 r = 0;\n    if (hn->work != NULL || r) {\n        r = 0;\n    }\n    return r;\n",
"v9": "    s32 r = 0;\n    r = (hn->work == NULL) ? r : r;\n    return r;\n",
"va": "    s32 r = 0;\n    if (hn->work == NULL) {\n        return r;\n    }\n    return r;\n",
"vb": "    s32 r;\n    r = 0;\n    if (hn->work == NULL) {\n        return r;\n    }\n    return 0;\n",
"vc": "    s32 r = 0;\n    void *w = hn->work;\n    if (w == NULL) {\n        r = 0;\n    }\n    return r;\n",
"vd": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n        return r;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_dead_code off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_lifetimes off\n#pragma opt_propagation off"]:
    pn = p.replace("\n#pragma ", "+").replace(" off", "").replace("opt_", "") if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
