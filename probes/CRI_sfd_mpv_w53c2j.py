SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"q1": "    s32 r;\n    if (hn->work == NULL) {\n        r = 0;\n    } else {\n        r = 0;\n    }\n    return r;\n",
"q2": "    return (hn->work == NULL) ? 0 : 0;\n",
"q3": "    s32 r = 0;\n    return (hn->work == NULL) ? r : r;\n",
"q4": "    s32 r = 0;\n    if (hn->work != NULL) {\n        r = 0;\n    }\n    return r;\n",
"q5": "    return (hn->work == NULL) && 0;\n",
"q6": "    s32 r = 0;\n    while (hn->work == NULL) {\n        break;\n    }\n    return r;\n",
"q7": "    s32 r = 0;\n    switch (hn->work == NULL) {\n    case 0:\n        break;\n    }\n    return r;\n",
"q8": "    s32 r;\n    r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    } else {\n        r = 0;\n    }\n    return r;\n",
"q9": "    s32 r = 0;\n    do {\n        if (hn->work == NULL) {\n            break;\n        }\n    } while (0);\n    return r;\n",
"qa": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n        goto end;\n    }\nend:\n    return r;\n",
"qb": "    s32 r = 0;\n    if (hn->work) {\n    } else {\n        r = 0;\n    }\n    return r;\n",
"qc": "    s32 r = 0;\n    r = (hn->work == NULL) ? r : 0;\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_propagation off\n#pragma opt_dead_assignments off", "opt_common_subs off"]:
    pn = (p.split()[0][4:] + ("_" + p.split()[-2][4:] if "\n" in p else "")) if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
