# Wave 58 (C6): fn_80409E1C's index as something other than a function-level declared local
# (an inner-block local, a register local), with for and while; and a dead first web kept with
# opt_dead_assignments off (the allocator deletes a dead li, as it does the index's own init).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
H = "void fn_80409E1C(Float32 (*tbl)[4]) {\n    Sint32 i;\n"
L = "    for (i = 0; i < 256; i++) {\n"
END = "128.0f);\n    }\n}\n"
W = F.replace(L, "    i = 0;\n    while (i < 256) {\n").replace(END, "128.0f);\n        i++;\n    }\n}\n")
REPL = {"base": []}
REPL["blk_f"] = [(F, F.replace(H, "void fn_80409E1C(Float32 (*tbl)[4]) {\n").replace(L, "    {\n    Sint32 i;\n" + L).replace(END, "128.0f);\n    }\n    }\n}\n"))]
REPL["blk_w"] = [(F, W.replace(H, "void fn_80409E1C(Float32 (*tbl)[4]) {\n").replace("    i = 0;\n    while", "    {\n    Sint32 i;\n    i = 0;\n    while").replace("        i++;\n    }\n}\n", "        i++;\n    }\n    }\n}\n"))]
REPL["reg_f"] = [(H, "void fn_80409E1C(Float32 (*tbl)[4]) {\n    register Sint32 i;\n")]
REPL["dead_w"] = [(F, "#pragma opt_dead_assignments off\n" + W.replace("    lbl_805E0410 = tbl;\n", "    i = 1;\n    lbl_805E0410 = tbl;\n") + "#pragma opt_dead_assignments reset\n")]
REPL["dead2_w"] = [(F, "#pragma opt_dead_assignments off\n" + W.replace("    i = 0;\n    while", "    i = 1;\n    i = 0;\n    while") + "#pragma opt_dead_assignments reset\n")]
REPL["dead_f"] = [(F, "#pragma opt_dead_assignments off\n" + F.replace("    lbl_805E0410 = tbl;\n", "    i = 1;\n    lbl_805E0410 = tbl;\n") + "#pragma opt_dead_assignments reset\n")]
REPL["dead0_w"] = [(F, "#pragma opt_dead_assignments off\n" + W + "#pragma opt_dead_assignments reset\n")]
SCORE = ["fn_80409E1C"]
