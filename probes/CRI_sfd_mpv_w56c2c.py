SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"z1": "    s32 r = 0;\n    s32 x;\n    if (hn->work == NULL) {\n        r = x;\n    }\n    return r;\n",
"z2": "    s32 x;\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = x;\n    }\n    return r;\n",
"z3": "    s32 r;\n    s32 x;\n    r = 0;\n    if (hn->work == NULL) {\n        r = x;\n    }\n    return r;\n",
"z4": "    s32 r = 0;\n    s32 x;\n    if (hn->work != NULL) {\n        return r;\n    }\n    return x;\n",
}
REPL = {}
for p in ["", "opt_propagation off", "opt_dead_assignments off"]:
    pn = p.split()[0][4:] if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
