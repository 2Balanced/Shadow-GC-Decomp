SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"e1": "    if (hn->work == NULL) {\n    }\n    return 0;\n",
"e2": "    s32 r = 0;\n    if (hn->work == NULL) {\n    }\n    return r;\n",
"e3": "    if (hn->work == NULL) {\n        goto L;\n    }\nL:\n    return 0;\n",
"e4": "    s32 r = 0;\n    if (hn->work == NULL) {\n        goto L;\n    }\nL:\n    return r;\n",
"e5": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    else {\n    }\n    return r;\n",
"e6": "    s32 r = 0;\n    if (hn->work == NULL) {\n        ;\n    }\n    return r;\n",
"e7": "    s32 r = 0;\n    if (hn->work == NULL) {\n        return r;\n    } else {\n        return r;\n    }\n",
"e8": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return 0;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_dead_code off", "opt_dead_code off\n#pragma opt_dead_assignments off", "opt_propagation off\n#pragma opt_dead_assignments off", "optimization_level 1", "optimization_level 2", "optimization_level 3"]:
    pn = (p.split()[0][4:] + ("_" + p.split()[-2][4:] if "\n" in p else "") + (p.split()[-1] if "level" in p else "")) if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
