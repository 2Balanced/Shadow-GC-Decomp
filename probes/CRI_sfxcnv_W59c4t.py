# Wave 59 (C4): fn_803CFF44 on W59c4r's for_nest (0 rows, gap 463; retail 466): later webs of
# ExecCnvByCbFunc's locals for the flip test (a reused variable costs one number per web).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4s as S
SRC = S.SRC
B = S.B
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return B + list(pairs)
FL = "    if (fn_803CFA24(hn) == 1) {\n"
REPL = {}
REPL["for_nest"] = B
REPL["flipret"] = v((FL, "    ret = fn_803CFA24(hn);\n    if (ret == 1) {\n"))
REPL["flipud"] = v((FL, "    ud = fn_803CFA24(hn);\n    if (ud == 1) {\n"))
REPL["sep_ijk"] = v(("        for (i = 16; i <= 235; i++) {\n            tbl[i] = (i - 16) * 1.164f;\n        }\n",
                     "        for (i = 16; i <= 235; i++) {\n            tbl[i] = (i - 16) * 1.164f;\n        }\n"))
SCORE = ["fn_803CFF44"]
