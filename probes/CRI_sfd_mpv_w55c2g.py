SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"i1": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = SfdMpvResult(r);\n    }\n    return r;\n",
"i2": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = SfdMpvResult(0);\n    }\n    return r;\n",
"i3": "    s32 r = 0;\n    if (hn->work == NULL) {\n        return SfdMpvResult(r);\n    }\n    return r;\n",
"i4": "    s32 r = SfdMpvResult(0);\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n",
"i5": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = (s32)hn->work;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_propagation off", "opt_dead_assignments off", "opt_propagation off\n#pragma opt_dead_assignments off"]:
    pn = "_".join(x.split()[-2][4:] for x in p.split("\n")) if p else "none"
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[pn + "_" + k] = [(B, f)]
