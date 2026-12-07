import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
DECL = "    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n    Sint32 i;\n    Float32 v;\n"
LOOP = "    for (i = 0; i < 256; i++) {\n"
REPL = {
 "label": [(H + DECL + LOOP, H + DECL + "top:\n" + LOOP)],
 "dowhile": [(H + DECL + LOOP, H + DECL + "    do {\n" + LOOP)],
 "i0": [(H + DECL + LOOP, H + DECL + "    i = 0;\n    goto start;\nstart:\n" + LOOP)],
 "sched_off": [(H, "#pragma scheduling off\n" + H)],
 "blk": [(H + DECL, H + "    Sint32 i;\n    Float32 v;\n    {\n        CftEnt *cb;\n        CftEnt *cr;\n        cb = tbl + 0x100;\n        cr = tbl + 0x200;\n")],
}
SCORE = ["fn_80408740"]
