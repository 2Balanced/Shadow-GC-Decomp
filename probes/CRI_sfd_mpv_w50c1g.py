SCORE = ["fn_803F42F4"]
REPL = {}
F = {
"and": [("            if (fn_803D7224(p) & mask) {", "            if (mask & fn_803D7224(p)) {")],
"lim1": [("        lim = n1 + (n2 - 3);", "        lim = (n2 - 3) + n1;")],
"lim2": [("        lim = n1 + (n2 - 3);", "        lim = n2 - 3;\n        lim = n1 + lim;")],
"lim3": [("        lim = n1 + (n2 - 3);", "        lim = n1 + n2 - 3;")],
"lim4": [("        lim = n1 + (n2 - 3);\n        p = tmp;\n        for (i = 0; i < lim; i++, p++) {", "        p = tmp;\n        for (i = 0; i < n1 + (n2 - 3); i++, p++) {")],
"sk1": [("        skip = si.c1.len + si.c2.len - 3;", "        skip = si.c2.len + si.c1.len - 3;")],
"sk2": [("        skip = si.c1.len + si.c2.len - 3;", "        skip = (si.c1.len + si.c2.len) - 3;")],
"sk3": [("        skip = si.c1.len + si.c2.len - 3;", "        skip = si.c1.len + (si.c2.len - 3);")],
"nn": [("    s32 n2;\n    s32 n1;\n", "    s32 n1;\n    s32 n2;\n")],
}
REPL.update(F)
SK = "        skip = si.c1.len + si.c2.len - 3;\n        skip = (skip > 0) ? skip : 0;"
G = {
"m1": "        lim = si.c1.len + (si.c2.len - 3);\n        skip = (lim > 0) ? lim : 0;",
"m2": "        i = si.c1.len + (si.c2.len - 3);\n        skip = (i > 0) ? i : 0;",
"m3": "        skip = si.c1.len + (si.c2.len - 3);\n        skip = (skip < 0) ? 0 : skip;",
"m4": "        skip = si.c1.len + (si.c2.len - 3);\n        skip = (0 < skip) ? skip : 0;",
"m5": "        skip = SfdMpvMax0(si.c1.len + (si.c2.len - 3));",
"m6": "        skip = si.c1.len + (si.c2.len - 3);\n        skip = SfdMpvMax0(skip);",
"m7": "        n1 = si.c1.len + (si.c2.len - 3);\n        skip = (n1 > 0) ? n1 : 0;",
}
MX = ("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n", "static inline s32 SfdMpvMax0(s32 v) {\n    return (v > 0) ? v : 0;\n}\n\ns32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n")
for k, v in G.items():
    REPL[k] = [(SK, v)] + ([MX] if "Max0" in v else [])
