SCORE = ["fn_803F3B80"]
B = """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}"""
V = {
"empty": "    if (hn->work == NULL) {\n    }\n    return 0;\n",
"semi": "    if (hn->work == NULL) ;\n    return 0;\n",
"tern": "    return (hn->work == NULL) ? 0 : 0;\n",
"else": "    s32 r;\n    if (hn->work == NULL) {\n        r = 0;\n    } else {\n        r = 0;\n    }\n    return r;\n",
"void": "    (void)(hn->work == NULL);\n    return 0;\n",
"and": "    return (hn->work == NULL) && 0;\n",
"mul": "    return (hn->work == NULL) * 0;\n",
"while": "    while (hn->work == NULL) {\n        break;\n    }\n    return 0;\n",
"sw": "    switch (hn->work == NULL) {\n    default:\n        break;\n    }\n    return 0;\n",
"wv": "    SfdMpvWork *w = hn->work;\n    if (w == NULL) {\n    }\n    return 0;\n",
"rr": "    s32 r = 0;\n    if (hn->work == NULL) {\n        return r;\n    }\n    return r;\n",
"rr2": "    s32 r;\n    r = 0;\n    if (hn->work != NULL) {\n        return r;\n    }\n    return r;\n",
"goto": "    if (hn->work == NULL) {\n        goto end;\n    }\nend:\n    return 0;\n",
"do": "    do {\n        if (hn->work == NULL) {\n            break;\n        }\n    } while (0);\n    return 0;\n",
}
REPL = {k: [(B, "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}")] for k, v in V.items()}
INL = "static inline void SfdMpvNop(void) {\n}\n\nstatic inline s32 SfdMpvZero(void) {\n    return 0;\n}\n\n"
V2 = {
"nop": "    if (hn->work == NULL) {\n        SfdMpvNop();\n    }\n    return 0;\n",
"zero": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = SfdMpvZero();\n    }\n    return r;\n",
"zero2": "    if (hn->work == NULL) {\n        return SfdMpvZero();\n    }\n    return 0;\n",
"zero3": "    return (hn->work == NULL) ? SfdMpvZero() : 0;\n",
"zero4": "    if (hn->work != NULL) {\n        return 0;\n    }\n    return SfdMpvZero();\n",
"nop2": "    if (hn->work == NULL) {\n        SfdMpvNop();\n        return 0;\n    }\n    return 0;\n",
}
for k, v in V2.items():
    REPL[k] = [(B, INL + "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}")]
V3 = {
"dead": "    s32 x;\n    if (hn->work == NULL) {\n        x = 1;\n    }\n    return 0;\n",
"dead2": "    s32 r = 0;\n    s32 x = 0;\n    if (hn->work == NULL) {\n        x = 1;\n    }\n    return r;\n",
"dead3": "    s32 x = 0;\n    if (hn->work == NULL) {\n        x++;\n    }\n    return 0;\n",
"dead4": "    SfdMpvWork *w = hn->work;\n    if (w == NULL) {\n        w = NULL;\n    }\n    return 0;\n",
"dead5": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 1;\n    }\n    r = 0;\n    return r;\n",
}
for k, v in V3.items():
    REPL[k] = [(B, "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}")]
V4 = dict(V3)
V4.update({"empty": V["empty"], "r": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n", "vol": "    if (*(SfdMpvWork *volatile *)&hn->work == NULL) {\n    }\n    return 0;\n"})
for p in ["opt_dead_code off", "opt_dead_assignments off", "opt_propagation off", "opt_common_subs off", "optimization_level 1", "optimization_level 2", "optimization_level 3", "opt_lifetimes off", "peephole off", "opt_strength_reduction off", "opt_unroll_loops off"]:
    pn = p.replace(" ", "_")
    for k, v in V4.items():
        REPL[pn + "_" + k] = [(B, "#pragma push\n#pragma " + p + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}\n#pragma pop\n")]
REPL["vol"] = [(B, "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + V4["vol"] + "}")]
import itertools
PR = ["opt_dead_assignments off", "opt_propagation off", "opt_common_subs off", "opt_dead_code off", "opt_lifetimes off"]
for a, b in itertools.combinations(PR, 2):
    for k, v in V4.items():
        REPL["c_" + a.split()[0][4:] + "_" + b.split()[0][4:] + "_" + k] = [(B, "#pragma push\n#pragma " + a + "\n#pragma " + b + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}\n#pragma pop\n")]
V5 = {
"rx": "    s32 r = 0;\n    s32 x;\n    if (hn->work == NULL) {\n        x = 0;\n    }\n    return r;\n",
"rx2": "    s32 x;\n    s32 r = 0;\n    if (hn->work == NULL) {\n        x = 0;\n    }\n    return r;\n",
"rr0": "    s32 r = 0;\n    if (hn->work == NULL) {\n        r = r;\n    }\n    return r;\n",
"rw": "    s32 r = 0;\n    SfdMpvWork *w;\n    if ((w = hn->work) == NULL) {\n        w = NULL;\n    }\n    return r;\n",
"rx3": "    s32 r;\n    s32 x;\n    r = 0;\n    if (hn->work == NULL) {\n        x = r;\n    }\n    return r;\n",
}
for k, v in V5.items():
    REPL["n_" + k] = [(B, "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}")]
    for p in PR:
        REPL["p_" + p.split()[0][4:] + "_" + k] = [(B, "#pragma push\n#pragma " + p + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}\n#pragma pop\n")]
for a, b in itertools.combinations(PR, 2):
    for k, v in V5.items():
        REPL["q_" + a.split()[0][4:] + "_" + b.split()[0][4:] + "_" + k] = [(B, "#pragma push\n#pragma " + a + "\n#pragma " + b + "\ns32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}\n#pragma pop\n")]
