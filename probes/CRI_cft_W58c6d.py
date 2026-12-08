# Wave 58 (C6): fn_80409E1C matches (W58c6c sh_w: rows 0, @26 @27 @29 @108 @171) with Float32 *
# tables indexed (i << 2) + k and the loop as while. Cleaner spellings of the same shape.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
DECL = "static Float32 (*lbl_805E0408)[4];\nstatic Float32 (*lbl_805E040C)[4];\nstatic Float32 (*lbl_805E0410)[4];\n"
FDECL = "static Float32 *lbl_805E0408;\nstatic Float32 *lbl_805E040C;\nstatic Float32 *lbl_805E0410;\n"
L = "    for (i = 0; i < 256; i++) {\n"
END = "128.0f);\n    }\n}\n"
W = F.replace(L, "    i = 0;\n    while (i < 256) {\n").replace(END, "128.0f);\n        i++;\n    }\n}\n")
T = "    lbl_805E0410 = tbl;\n    lbl_805E040C = tbl + 0x100;\n    lbl_805E0408 = tbl + 0x200;\n"
assert T in F
def idx(f, z):
    def s(m):
        k = int(m.group(2))
        if k == 0 and z:
            return "%s[i << 2]" % m.group(1)
        return "%s[(i << 2) + %d]" % (m.group(1), k)
    return re.sub(r"(lbl_805E04(?:10|0C|08))\[i\]\[(\d)\]", s, f)
TA = "    lbl_805E0410 = tbl[0];\n    lbl_805E040C = tbl[0x100];\n    lbl_805E0408 = tbl[0x200];\n"
TB = "    lbl_805E0410 = tbl;\n    lbl_805E040C = tbl + 0x400;\n    lbl_805E0408 = tbl + 0x800;\n"
TC = "    lbl_805E0410 = *tbl;\n    lbl_805E040C = *(tbl + 0x100);\n    lbl_805E0408 = *(tbl + 0x200);\n"
REPL = {"base": []}
for z in (0, 1):
    REPL["a%d" % z] = [(DECL, FDECL), (F, idx(W, z).replace(T, TA))]
    REPL["b%d" % z] = [(DECL, FDECL), (F, idx(W, z).replace(T, TB).replace("void fn_80409E1C(Float32 (*tbl)[4]) {", "void fn_80409E1C(Float32 *tbl) {"))]
    REPL["c%d" % z] = [(DECL, FDECL), (F, idx(W, z).replace(T, TC))]
    REPL["f%d" % z] = [(DECL, FDECL), (F, idx(F, z).replace(T, TA))]
SCORE = ["fn_80409E1C"]
