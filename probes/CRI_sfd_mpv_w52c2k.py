SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"z1": "    s32 r = 0;\n    s32 z = r;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"z2": "    s32 r;\n    s32 z;\n    r = 0;\n    z = r;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"z3": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r;\n    }\n    return r;\n",
"z4": "    s32 z = 0;\n    s32 r = z;\n    if (hn->work == NULL) {\n        r = z;\n    }\n    return r;\n",
"z5": "    s32 r = 0;\n    s32 z = r;\n    if (hn->work == NULL) {\n        z = r;\n    }\n    return z;\n",
}
REPL = {}
for p in ["opt_propagation off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_propagation off\n#pragma opt_common_subs off", "opt_propagation off\n#pragma opt_lifetimes off"]:
    pn = p.split()[0][4:] + ("_" + p.split()[-2][4:] if "\n" in p else "")
    for k, v in V.items():
        REPL[pn + "_" + k] = [(B, "#pragma push\n#pragma " + p + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}\n#pragma pop\n")]
