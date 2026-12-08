"""cftcnv wave 59 (C5): fn_80408740's first loop: loop kinds x counter types x pointer forms."""
SCORE = ["fn_80408740"]
OLD = """    i = 0;
    while (i < 256) {
        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
        i++;
    }
"""
HEAD = """    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i, j, k, m;
"""
B_IDX = """        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
"""
B_PTR = B_IDX.replace("cb[i]", "(*cb)").replace("cr[i]", "(*cr)") + "        cb++;\n        cr++;\n"
B_PP = B_IDX.replace("cb[i][0] = 0.0f;", "cb[i][0] = 0.0f;").replace("cr[i][0] = 0.0f;\n", "cr[i][0] = 0.0f;\n")
LOOPS = {
 "while": lambda b: "    i = 0;\n    while (i < 256) {\n" + b + "        i++;\n    }\n",
 "for": lambda b: "    for (i = 0; i < 256; i++) {\n" + b + "    }\n",
 "ifdo": lambda b: "    i = 0;\n    if (i < 256) {\n        do {\n" + b + "            i++;\n        } while (i < 256);\n    }\n",
 "fordown": lambda b: "    for (i = 0; i <= 255; i++) {\n" + b + "    }\n",
}
TYPES = {"s32": "Sint32 i, j, k, m;", "int": "int i; Sint32 j, k, m;", "u32": "Uint32 i; Sint32 j, k, m;", "s16": "Sint16 i; Sint32 j, k, m;"}
REPL = {"base": []}
for ln, lf in LOOPS.items():
    for bn, b in {"idx": B_IDX, "ptr": B_PTR}.items():
        for tn, t in TYPES.items():
            if tn in ("u32", "s16") and bn == "ptr":
                continue
            REPL["%s_%s_%s" % (ln, bn, tn)] = [(OLD, lf(b)), (HEAD, HEAD.replace("Sint32 i, j, k, m;", t))]
