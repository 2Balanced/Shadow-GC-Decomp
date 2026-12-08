"""cftcnv wave 59 (C5): fn_8040977C's ystr, ystr2 and zero come out as stack locals (retail keeps
them in r4, r3 and r29): their types and declaration places."""
SCORE = ["fn_8040977C"]
DECL = """    register Sint32 ystr;
    register Sint32 ystr2;
    register Sint32 zero;
    register Sint32 y;
"""
FIRST = "    register Uint32 *out0;\n    register Uint32 *out1;\n"
REPL = {"base": []}
for tk, t in {"u32": "Uint32", "s32p": "Sint32 *", "u8p": "Uint8 *", "int": "int", "long": "long"}.items():
    REPL["t_" + tk] = [(DECL, DECL.replace("Sint32 ystr;", t + " ystr;").replace("Sint32 ystr2;", t + " ystr2;").replace("Sint32 zero;", t + " zero;"))]
REPL["first"] = [(DECL, "    register Sint32 y;\n"), (FIRST, "    register Sint32 ystr;\n    register Sint32 ystr2;\n    register Sint32 zero;\n" + FIRST)]
REPL["zinit"] = [(DECL, DECL.replace("zero;", "zero = 0;")), ("    zero = 0;\n    y = 0;\n", "    y = 0;\n")]
REPL["nozero_y"] = [(DECL, DECL.replace("    register Sint32 y;\n", "")), ("    Sint32 bw, bh, x, skip;\n", "    Sint32 bw, bh, x, skip, y;\n")]
