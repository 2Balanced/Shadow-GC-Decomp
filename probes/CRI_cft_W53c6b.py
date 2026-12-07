import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_80409E1C(Float32 (*tbl)[4]) {\n    Sint32 i;\n"
L = "    for (i = 0; i < 256; i++) {\n"
S = SRC[SRC.index(H):]
S = S[:S.index("\n}\n") + 3]
B = S[S.index(L) + len(L):S.rindex("    }\n}\n")]
REPL = {}
def body(b, rep=None):
    return b
REPL["u32"] = [(H, H.replace("Sint32 i", "Uint32 i"))]
REPL["int"] = [(H, H.replace("Sint32 i", "int i"))]
REPL["short"] = [(H, H.replace("Sint32 i", "Sint16 i"))]
REPL["dowhile"] = [(L + B + "    }\n", "    i = 0;\n    do {\n" + B + "    } while (++i < 256);\n")]
REPL["while"] = [(L + B + "    }\n", "    i = 0;\n    while (i < 256) {\n" + B + "        i++;\n    }\n")]
REPL["le255"] = [(L, "    for (i = 0; i <= 255; i++) {\n")]
REPL["ne"] = [(L, "    for (i = 0; i != 256; i++) {\n")]
# walked ramp pointers
P = B.replace("cft_ramp0[i]", "*p0").replace("cft_ramp1[i]", "*p1").replace("cft_ramp2[i]", "*p2")
for nm, inc in [("pend", P + "        p0++;\n        p1++;\n        p2++;\n")]:
    REPL["walk"] = [(H, H + "    Uint8 *p0, *p1, *p2;\n"), (L + B, "    p0 = cft_ramp0;\n    p1 = cft_ramp1;\n    p2 = cft_ramp2;\n" + L + inc)]
REPL["noinit"] = [(L, "    i = 0;\n    for (; i < 256; i++) {\n")]
SCORE = ["fn_80409E1C"]
