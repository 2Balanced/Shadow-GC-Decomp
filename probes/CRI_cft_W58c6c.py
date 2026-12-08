# Wave 58 (C6): fn_80409E1C's table index spellings: Float32 * tables indexed i * 4 + k (and
# 4 * i + k, (i << 2) + k), the index as Uint32/int, the rows through a row pointer expression.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
DECL = "static Float32 (*lbl_805E0408)[4];\nstatic Float32 (*lbl_805E040C)[4];\nstatic Float32 (*lbl_805E0410)[4];\n"
assert DECL in SRC
FDECL = "static Float32 *lbl_805E0408;\nstatic Float32 *lbl_805E040C;\nstatic Float32 *lbl_805E0410;\n"
L = "    for (i = 0; i < 256; i++) {\n"
END = "128.0f);\n    }\n}\n"
W = F.replace(L, "    i = 0;\n    while (i < 256) {\n").replace(END, "128.0f);\n        i++;\n    }\n}\n")
def flat(f, fmt):
    f = re.sub(r"(lbl_805E04(?:10|0C|08))\[i\]\[(\d)\]", lambda m: "%s[%s]" % (m.group(1), fmt % int(m.group(2))), f)
    f = f.replace("lbl_805E0410 = tbl;\n    lbl_805E040C = tbl + 0x100;\n    lbl_805E0408 = tbl + 0x200;\n",
                  "lbl_805E0410 = (Float32 *)tbl;\n    lbl_805E040C = (Float32 *)(tbl + 0x100);\n    lbl_805E0408 = (Float32 *)(tbl + 0x200);\n")
    return f
REPL = {"base": []}
for nm, fmt in [("i4k", "i * 4 + %d"), ("4ik", "4 * i + %d"), ("sh", "(i << 2) + %d"), ("ki4", "%d + i * 4")]:
    REPL[nm] = [(DECL, FDECL), (F, flat(F, fmt))]
    REPL[nm + "_w"] = [(DECL, FDECL), (F, flat(W, fmt))]
REPL["int"] = [("    Sint32 i;\n    lbl_805E0410", "    int i;\n    lbl_805E0410")]
REPL["u8p"] = [(F, F.replace("(Float32)lbl_805E0614[i]", "(Float32)*(lbl_805E0614 + i)"))]
SCORE = ["fn_80409E1C"]
