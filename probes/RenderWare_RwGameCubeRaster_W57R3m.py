"""Wave 57 (R3): @N counter markers around the tiling copies (a marker function's jump table between
the functions reads the temporary counter at that point; measurement only, not a source shape)."""
SCORE = ["fn_8049572C"]
F1 = "void fn_8049572C(u8 *dst"
F2 = "/* Converts a texture in GX's tiled layout back into a linear image: the reverse of fn_8049572C,"
F3 = "static inline void RwDlRasterSync(RwDlRasterExt *ext) {"
def mk(n):
    body = "".join("    case %d: fn_8048D2C0(0, %d); break;\n" % (i, i * 7 + 3) for i in range(10))
    return "void W57R3_mark%d(int k) {\n    switch (k) {\n" % n + body + "    }\n}\n\n"
BASE = [(F1, mk(1) + F1), (F2, mk(2) + F2), (F3, mk(3) + F3)]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"
REPL = {"m_base": BASE,
        "m_umul": BASE + [(A, "            tile = 0;\n"), (FROM, "                from = (u16 *)(line + (RwInt32)((RwUInt32)tile * 4));\n"),
                          (INC, "                tile++;\n"), (RLN, RNL)]}
