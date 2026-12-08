SCORE = ["fn_803F5134"]
OLD = """        for (n = 0; n < 16; n++) {
            if (off > total) {
                break;
            }
            off += fsize;
        }
"""
V = {
"a": "        for (n = 1; n <= 16; n++) {\n            if (off > total) {\n                n--;\n                break;\n            }\n            off += fsize;\n        }\n",
"b": "        n = 0;\n        while (n++ < 16) {\n            if (off > total) {\n                n--;\n                break;\n            }\n            off += fsize;\n        }\n",
"c": "        for (n = 1; n <= 16; n++) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n        }\n        n--;\n",
"d": "        for (i = 1; i <= 16; i++) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n        }\n        n = i - 1;\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
X20 = [("        w->buf[i] = (u8 *)w->prm.x20 + i * fsize;", "        w->buf[i] = base + i * fsize;"),
       ("    if (w->prm.x20 == NULL) {", "    base = w->prm.x20;\n    if (base == NULL) {"),
       ("    s32 pw;\n    s32 ph;\n", "    s32 pw;\n    s32 ph;\n    u8 *base;\n")]
WK = [("        w->wk[0] = w->prm.x10;\n        w->wk[1] = (u8 *)w->wk[0] + fsize;\n", "        w->wk[1] = (w->wk[0] = w->prm.x10) + fsize;\n")]
for k in list(REPL):
    REPL[k + "x"] = REPL[k] + X20
    REPL[k + "xw"] = REPL[k] + X20 + WK
