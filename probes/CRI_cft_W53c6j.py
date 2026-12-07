import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_80409E1C(Float32 (*tbl)[4]) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
L = "    for (i = 0; i < 256; i++) {\n"
REPL = {}
for nm, decl, init in [
    ("a", "    Float32 c255, c128;\n", "    c255 = 255.0f;\n    c128 = 128.0f;\n"),
    ("b", "    Float32 c255, c128;\n", "    c128 = 128.0f;\n    c255 = 255.0f;\n"),
    ("c", "    Float32 c128;\n", "    c128 = 128.0f;\n"),
    ("d", "    Float32 c255;\n", "    c255 = 255.0f;\n"),
]:
    f = F.replace("    Sint32 i;\n", "    Sint32 i;\n" + decl).replace(L, init + L)
    if "c255" in decl:
        f = f.replace("= 255.0f;\n    }", "= c255;\n    }").replace("[0] = 255.0f;", "[0] = c255;")
    if "c128" in decl:
        f = f.replace(" - 128.0f)", " - c128)")
    REPL[nm] = [(F, f)]
SCORE = ["fn_80409E1C"]
