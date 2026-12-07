SCORE = ["fn_803F42F4"]
ANC = "#pragma opt_dead_assignments off\ns32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
END = "    hn->x9A8 += skip;\n    return skip;\n}\n#pragma opt_dead_assignments reset\n"
END0 = "    hn->x9A8 += skip;\n    return skip;\n}\n"
SKN = "        n1 = si.c1.len + si.c2.len;\n        n1 = n1 - 3;\n        n1 = (n1 > 0) ? n1 : 0;\n        skip = n1;\n"
REPL = {
 "nop": [(ANC, "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"), (END, END0)],
 "nop_sk": [(ANC, "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"), (END, END0), (SKN, "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n")],
 "sk": [(SKN, "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n")],
 "sk1": [(SKN, "        n1 = si.c1.len + si.c2.len - 3;\n        skip = (n1 > 0) ? n1 : 0;\n")],
 "sk2": [(SKN, "        n1 = si.c1.len + si.c2.len;\n        n1 = n1 - 3;\n        skip = (n1 > 0) ? n1 : 0;\n")],
 "sk3": [(SKN, "        n1 = si.c1.len + si.c2.len;\n        n1 -= 3;\n        n1 = (n1 > 0) ? n1 : 0;\n        skip = n1;\n")],
}
