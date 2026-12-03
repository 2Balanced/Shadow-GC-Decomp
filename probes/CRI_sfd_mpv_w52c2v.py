SCORE = ["fn_803F5134"]
REPL = {}
OLD = """        for (n = 0; n < 16; n++) {
            if (off > total) {
                break;
            }
            off += fsize;
        }
"""
V = {
"a": "        for (n = 0; n < 16 && off <= total; n++) {\n            off += fsize;\n        }\n",
"b": "        for (n = 0; n < 16; n++) {\n            if (off > total) {\n                break;\n            }\n            off = off + fsize;\n        }\n",
"c": "        n = 0;\n        while (n < 16) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n            n++;\n        }\n",
"d": "        for (n = 0; n < 16; n++, off += fsize) {\n            if (off > total) {\n                break;\n            }\n        }\n",
"e": "        for (n = 0; n < 16; n++) {\n            if (total < off) {\n                break;\n            }\n            off += fsize;\n        }\n",
"f": "        for (n = 1; n <= 16; n++) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n        }\n        n--;\n",
"g": "        for (n = 0; n < 16; n++) {\n            if (off > total) {\n                break;\n            }\n            off = fsize * (n + 2);\n        }\n",
}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
FN = "s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {\n"
PR = {
 "u1": "#pragma opt_unroll_loops on\n",
 "u2": "#pragma opt_unroll_loops on\n#pragma opt_unroll_count 8\n",
 "u3": "#pragma opt_unroll_loops on\n#pragma opt_unroll_count 8\n#pragma opt_unroll_instr_count 100\n",
 "u4": "#pragma opt_unroll_loops off\n",
 "u5": "#pragma ppc_unroll_instructions_limit 128\n",
 "u6": "#pragma ppc_unroll_instructions_limit 20\n",
 "u7": "#pragma opt_strength_reduction off\n",
 "u8": "#pragma opt_loop_invariants off\n",
 "u9": "#pragma opt_lifetimes off\n",
 "u10": "#pragma opt_propagation off\n",
 "u11": "#pragma opt_common_subs off\n",
 "u12": "#pragma opt_dead_assignments off\n",
}
NXT = "static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {\n"
for k, p in PR.items():
    REPL[k] = [(FN, "#pragma push\n" + p + FN), (NXT, "#pragma pop\n" + NXT)]
OLD2 = """        total = nbuf * psize;
        off = fsize;
        for (n = 0; n < 16; n++) {
            if (off > total) {
                break;
            }
            off += fsize;
        }
"""
W = {
"m1": "        total = nbuf * psize;\n        for (n = 0; n < 16; n++) {\n            if ((n + 1) * fsize > total) {\n                break;\n            }\n        }\n",
"m2": "        total = nbuf * psize;\n        for (n = 0; n < 16; n++) {\n            if (fsize * (n + 1) > total) {\n                break;\n            }\n        }\n",
"m3": "        for (n = 0; n < 16; n++) {\n            if ((n + 1) * fsize > nbuf * psize) {\n                break;\n            }\n        }\n",
"m4": "        total = nbuf * psize;\n        for (n = 0; n < 16; n++) {\n            off = (n + 1) * fsize;\n            if (off > total) {\n                break;\n            }\n        }\n",
}
for k, v in W.items():
    REPL[k] = [(OLD2, v)]
