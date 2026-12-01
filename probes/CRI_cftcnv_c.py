import itertools
SYMBOLS = {}
BODIES = {}
src = open('src/CRI/cftcnv.c', 'rb').read().decode().replace('\r\n', '\n')
i0 = src.index("/* Builds the YCbCr coefficient tables. */")
OLD = src[i0:]
st = {"y": "        *y++ = 1.164f * (Float32)(i - 16);\n", "cbg": "        *cbg++ = -0.392f * (Float32)(i - 128);\n",
      "cbb": "        *cbb++ = 2.017f * (Float32)(i - 128);\n", "crr": "        *crr++ = 1.596f * (Float32)(i - 128);\n",
      "crg": "        *crg++ = -0.813f * (Float32)(i - 128);\n"}
decl = """    Sint32 i;
    Float32 *y = cft_coef.y;
    Float32 *cbg = cft_coef.cb_g;
    Float32 *cbb = cft_coef.cb_b;
    Float32 *crr = cft_coef.cr_r;
    Float32 *crg = cft_coef.cr_g;
"""
REPL = {}
for perm in itertools.permutations(["y", "cbg", "cbb", "crr", "crg"]):
    body = decl + "    for (i = 0; i < 256; i++) {\n" + "".join(st[p] for p in perm) + "    }\n"
    REPL["_".join(perm)] = [(OLD, "#pragma opt_unroll_loops off\nvoid fn_80409D20(void) {\n" + body + "}\n#pragma opt_unroll_loops reset\n")]
SCORE = ["fn_80409D20"]
