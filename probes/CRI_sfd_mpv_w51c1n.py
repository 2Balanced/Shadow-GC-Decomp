SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"a": "    SfdMpvWork *w = hn->work;\n    s32 r = 0;\n    if (w == NULL) {\n        r = 0;\n    }\n    return r;\n",
"b": "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        r = 0;\n    }\n    return r;\n",
"c": "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        r = 1;\n    }\n    r = 0;\n    return r;\n",
"d": "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        return r;\n    }\n    return r;\n",
"e": "    SfdMpvWork *w;\n    s32 r;\n    s32 x;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n        x = 1;\n    }\n    return r;\n",
"f": "    SfdMpvWork *w;\n    w = hn->work;\n    if (w == NULL) {\n    }\n    return 0;\n",
"g": "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n    if (w == NULL) {\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_dead_code off", "opt_propagation off", "opt_lifetimes off"]:
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[(p.split()[0][4:] if p else "none") + "_" + k] = [(B, f)]
REPL["dc_da_b"] = [(B, "#pragma push\n#pragma opt_dead_assignments off\n#pragma opt_dead_code off\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + V["b"] + "}\n#pragma pop\n")]
REPL["da_pr_b"] = [(B, "#pragma push\n#pragma opt_dead_assignments off\n#pragma opt_propagation off\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + V["b"] + "}\n#pragma pop\n")]
REPL["da_pr_g"] = [(B, "#pragma push\n#pragma opt_dead_assignments off\n#pragma opt_propagation off\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + V["g"] + "}\n#pragma pop\n")]
for k in ["a", "b", "c", "e", "g"]:
    for p2 in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_code off", "opt_loop_invariants off"]:
        REPL["da2_" + p2.split()[0][4:] + "_" + k] = [(B, "#pragma push\n#pragma opt_dead_assignments off\n#pragma " + p2 + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + V[k] + "}\n#pragma pop\n")]
