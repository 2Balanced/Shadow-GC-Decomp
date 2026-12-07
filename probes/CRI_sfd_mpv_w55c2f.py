SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"x1": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r;\n    }\n    return r;\n",
"x2": "    s32 r = 0;\n    s32 t = r;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n",
"x3": "    s32 r;\n    s32 t = 0;\n    r = t;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n",
"x4": "    s32 r = 0;\n    SfdMpvWork *w = hn->work;\n    if (w == NULL) {\n        r = r;\n    }\n    return r;\n",
"x5": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r += 0;\n    }\n    return r;\n",
"x6": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r |= 0;\n    }\n    return r;\n",
"x7": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r *= 1;\n    }\n    return r;\n",
"x8": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = (s32)r;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_lifetimes off", "opt_common_subs off"]:
    pn = p.split()[0][4:] if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
REPL = {}
V["x9"] = "    s32 r;\n    s32 t;\n    t = 0;\n    r = t;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n"
V["xa"] = "    s32 t = 0;\n    s32 r = t;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n"
V["xb"] = "    s32 r = 0;\n    s32 t = r;\n    if (hn->work == NULL) {\n        t = r;\n    }\n    return t;\n"
V["xc"] = "    s32 r = 0;\n    s32 t = 0;\n    if (hn->work == NULL) {\n        r = t;\n    }\n    return r;\n"
for p in ["opt_propagation off\n#pragma opt_lifetimes off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_propagation off\n#pragma opt_common_subs off", "opt_propagation off\n#pragma opt_loop_invariants off", "opt_propagation off\n#pragma opt_dead_code off", "opt_propagation off"]:
    pn = "_".join(x.split()[-2][4:] for x in p.split("\n"))
    for k in ["x2", "x3", "x9", "xa", "xb", "xc"]:
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + V[k] + "}"
        f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
