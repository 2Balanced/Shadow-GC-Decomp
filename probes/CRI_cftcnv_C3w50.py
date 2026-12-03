# Wave 50 (agent C3): fn_80409D20's store order (retail stores y third).
NL = chr(10)
OLD = """        *y++ = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
"""
Y = "        *y++ = 1.164f * (Float32)(i - 16);" + NL
L = ["        *cbg++ = -0.392f * (Float32)(i - 128);" + NL, "        *cbb++ = 2.017f * (Float32)(i - 128);" + NL,
     "        *crr++ = 1.596f * (Float32)(i - 128);" + NL, "        *crg++ = -0.813f * (Float32)(i - 128);" + NL]
REPL = {}
for k in range(5):
    REPL["y%d" % k] = [(OLD, "".join(L[:k]) + Y + "".join(L[k:]))]
    REPL["fy%d" % k] = [(OLD, "        fy = 1.164f * (Float32)(i - 16);" + NL + "".join(L[:k]) + "        *y++ = fy;" + NL + "".join(L[k:])),
                        ("    Float32 *crg = cft_coef.cr_g;" + NL, "    Float32 *crg = cft_coef.cr_g;" + NL + "    Float32 fy;" + NL)]
SCORE = ["fn_80409D20"]
