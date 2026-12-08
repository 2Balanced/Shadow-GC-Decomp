# Wave 59 (C4): fn_803CFF44 @N count, continued on W59c4i's c4 (0 rows, gap 479, retail 466):
# wrapper inlines written out at their call sites (ExecCnvAlpha, UpdateTable).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
SRC = I.SRC
C = I.C
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return C + list(pairs)
EA = ("        sfxcnv_ExecCnvAlpha(hn, frm, dst);\n",
      "        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);\n        sfxcnv_ExecCopyAlphaByCbFunc(hn, frm, dst);\n")
def flat(m):
    return ("        sfxcnv_UpdateTable(hn, frm, %s);\n" % m,
            "        if (sfxcnv_IsNeedMakeTable(hn, %s) == 1) {\n            hn->tbl_mode = %s;\n            sfxcnv_MakeTable(hn, frm, %s);\n        }\n" % (m, m, m))
REPL = {}
REPL["ea"] = v(EA)
REPL["utf"] = v(flat("0x15"), flat("1"), flat("2"), flat("mode"))
REPL["utf_ea"] = v(EA, flat("0x15"), flat("1"), flat("2"), flat("mode"))
REPL["utf41"] = v(flat("mode"))
REPL["utf31"] = v(flat("2"))
SCORE = ["fn_803CFF44"]
