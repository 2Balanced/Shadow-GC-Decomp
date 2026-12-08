# Wave 58 (C6): fn_80409E1C's preheader. In the inline form (W57c6j/u, rows 0, numbers +6) the
# offset starts as `mr` from the index's live `li 0` (height 3, scheduled early). Wave 57: a
# copied zero comes from an inline's local or a variable's LATER WEB. The index as a reused
# variable (first web before the loop) with the loop as `while` (-1) keeps the count (+1 -1).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
L = "    for (i = 0; i < 256; i++) {\n"
END = "128.0f);\n    }\n}\n"
W = F.replace(L, "    i = 0;\n    while (i < 256) {\n").replace(END, "128.0f);\n        i++;\n    }\n}\n")
T1 = "    lbl_805E040C = tbl + 0x100;\n    lbl_805E0408 = tbl + 0x200;\n"
assert T1 in F
REPL = {"base": [], "while": [(F, W)]}
REPL["r1w"] = [(F, W.replace(T1, "    i = 0x100;\n    lbl_805E040C = tbl + i;\n    lbl_805E0408 = tbl + i * 2;\n"))]
REPL["r1f"] = [(F, F.replace(T1, "    i = 0x100;\n    lbl_805E040C = tbl + i;\n    lbl_805E0408 = tbl + i * 2;\n"))]
REPL["r2w"] = [(F, W.replace(T1, "    i = 0x100;\n    lbl_805E040C = tbl + i;\n    lbl_805E0408 = lbl_805E040C + i;\n"))]
REPL["r3w"] = [(F, W.replace(T1, "    i = 0x100;\n    lbl_805E040C = tbl + i;\n    i = 0x200;\n    lbl_805E0408 = tbl + i;\n"))]
SCORE = ["fn_80409E1C"]
