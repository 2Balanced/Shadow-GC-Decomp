import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_80409D20(void) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
D = {"y": "    Float32 *y = cft_coef.y;\n", "g": "    Float32 *cbg = cft_coef.cb_g;\n", "b": "    Float32 *cbb = cft_coef.cb_b;\n",
     "r": "    Float32 *crr = cft_coef.cr_r;\n", "q": "    Float32 *crg = cft_coef.cr_g;\n"}
S = {"y": "        *y++ = 1.164f * (Float32)(i - 16);\n", "g": "        *cbg++ = -0.392f * (Float32)(i - 128);\n",
     "b": "        *cbb++ = 2.017f * (Float32)(i - 128);\n", "r": "        *crr++ = 1.596f * (Float32)(i - 128);\n",
     "q": "        *crg++ = -0.813f * (Float32)(i - 128);\n"}
REPL = {}
for p in itertools.permutations("ygbrq"):
    body = H + "    Sint32 i;\n" + "".join(D[c] for c in p) + "    for (i = 0; i < 256; i++) {\n" + "".join(S[c] for c in "gbyrq") + "    }\n}\n"
    REPL["d_" + "".join(p)] = [(F, body)]
SCORE = ["fn_80409D20"]
REPL = {"cur": []}
REPL = {}
for p in itertools.permutations("ygbrq"):
    for vpos in ("first", "last"):
        dv = "    Float32 v;\n"
        decl = (dv if vpos == "first" else "") + "".join(D[c] for c in p) + (dv if vpos == "last" else "")
        body = H + "    Sint32 i;\n" + decl + "    for (i = 0; i < 256; i++) {\n        v = 1.164f * (Float32)(i - 16);\n" + S["g"] + S["b"] + "        *y++ = v;\n" + S["r"] + S["q"] + "    }\n}\n"
        REPL["v%s_%s" % (vpos[0], "".join(p))] = [(F, body)]
