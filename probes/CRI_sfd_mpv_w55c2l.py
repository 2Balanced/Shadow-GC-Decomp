SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"d1": "    s32 r = 0;\n    s32 x;\n    if (hn->work == NULL) {\n        x = 0;\n    }\n    return r;\n",
"d2": "    s32 x;\n    s32 r = 0;\n    if (hn->work == NULL) {\n        x = 0;\n    }\n    return r;\n",
"d3": "    s32 r;\n    s32 x;\n    r = 0;\n    if (hn->work == NULL) {\n        x = r;\n    }\n    return r;\n",
"d4": "    s32 r = 0;\n    SfdMpvWork *w = hn->work;\n    if (w == NULL) {\n        w = NULL;\n    }\n    return r;\n",
"d5": "    s32 r = 0;\n    s32 x = 0;\n    if (hn->work == NULL) {\n        x = 1;\n    }\n    return r;\n",
"d6": "    s32 r;\n    r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n",
}
P = ["opt_dead_assignments off", "opt_propagation off\n#pragma opt_dead_assignments off",
     "opt_propagation off\n#pragma opt_dead_assignments off\n#pragma opt_lifetimes off",
     "opt_dead_assignments off\n#pragma opt_lifetimes off",
     "opt_propagation off\n#pragma opt_dead_assignments off\n#pragma opt_common_subs off"]
REPL = {}
for p in P:
    pn = "_".join(x.split()[-2][4:8] for x in p.split("\n"))
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
