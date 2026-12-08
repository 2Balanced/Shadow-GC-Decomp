# Wave 59 (C4): fn_803CFF44 on W59c4r's for_nest (0 rows, gap 463; retail 466): more spellings that
# keep the code and may add one to three numbers.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4r as R
import CRI_sfxcnv_W59c4a as A
B = R.REPL["for_nest"]
T = A.SRC
for o, n in B:
    assert T.count(o) == 1, o
    T = T.replace(o, n, 1)
SRC = T
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return B + list(pairs)
REPL = {}
REPL["for_nest"] = B
REPL["isn_else"] = v(("    int ret = 1;\n    int keep;\n    if (hn->tbl_mode == 0x64) {", "    int ret;\n    int keep;\n    if (hn->tbl_mode == 0x64) {"),
                     ("        ret = keep;\n    }\n    return ret;\n", "        ret = keep;\n    } else {\n        ret = 1;\n    }\n    return ret;\n"))
REPL["mode_blk"] = v(("void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n", "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n"),
                     ("        mode = sfxcnv_GetTblMode(hn, frm);\n        sfxcnv_UpdateTable(hn, frm, mode);\n        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);\n        break;\n",
                      "        {\n            int mode = sfxcnv_GetTblMode(hn, frm);\n            sfxcnv_UpdateTable(hn, frm, mode);\n            sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);\n        }\n        break;\n"))
REPL["ud_blk"] = v(("    int ud;\n    int ret;\n", "    int ret;\n"),
                   ("    } else {\n        switch (fn_803CFA34(hn)) {\n", "    } else {\n        int ud;\n        switch (fn_803CFA34(hn)) {\n"))
REPL["keep_init"] = v(("    int ret = 1;\n    int keep;\n", "    int ret = 1;\n    int keep;\n"))
REPL["gm_blk"] = v(("    int mode;\n    int m;\n    if (hn->compo == 0x51) {", "    int mode;\n    if (hn->compo == 0x51) {"),
                   ("    } else {\n        if (frm->compo == 0x51) {", "    } else {\n        int m;\n        if (frm->compo == 0x51) {"))
REPL["kp_blk"] = v(("    int ret = 1;\n    int keep;\n", "    int ret = 1;\n"),
                   ("    } else if (hn->tbl_mode == mode) {\n        keep = 1;\n", "    } else if (hn->tbl_mode == mode) {\n        int keep = 1;\n"))
REPL["ret_init"] = v(("    if (fn_803D102C() == 1) {\n        ret = 0;\n    } else {\n        switch (fn_803CFA34(hn)) {",
                      "    ret = 0;\n    if (fn_803D102C() != 1) {\n        switch (fn_803CFA34(hn)) {"))
REPL["cmp_ne"] = v(("    if (hn->cnv_func != 0) {\n", "    if (hn->cnv_func) {\n"))
SCORE = ["fn_803CFF44"]
