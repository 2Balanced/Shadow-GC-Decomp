# Wave 59 (C4): fn_803CFF44 @N count, continued: on W59c4h's c3 + u2 + gfm + gtm2 (0 rows, gap 479
# expected, retail 466), case labels that only repeat the default, the 0x41 mode as an argument,
# the table function's block.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4h as H
SRC = H.SRC
C = H.REPL["u2"] + H.REPL["gfm"][len(H.C):] + H.REPL["gtm2"][len(H.C):]
for o, n in C[len(H.C):]:
    assert SRC.count(o) == 1, o
    SRC = SRC.replace(o, n, 1)
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return C + list(pairs)
REPL = {}
REPL["c4"] = C
REPL["mt_lab"] = v(("    case 3:\n    case 0x64:\n    default:\n        fn_803D104C(hn, frm, \"E201311",
                    "    default:\n        fn_803D104C(hn, frm, \"E201311"))
REPL["ud_c0"] = v(("""    case 0:
        ret = 0;
        break;
    case 1:
        ret = 1;
        break;
    default:
        ret = 0;
        break;
""", """    case 1:
        ret = 1;
        break;
    default:
        ret = 0;
        break;
"""))
REPL["sw_lab"] = v(("    case 0x71:\n    case 0xF1:\n    case 0x111:\n    default:\n", "    default:\n"))
REPL["m_arg"] = v(("        mode = sfxcnv_GetTblMode(hn, frm);\n        sfxcnv_UpdateTable(hn, frm, mode);\n",
                   "        sfxcnv_UpdateTable(hn, frm, sfxcnv_GetTblMode(hn, frm));\n"),
                  ("void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n",
                   "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n"))
REPL["tf"] = v(("""        {
            SfxTblFunc func = hn->tbl_func;
            unsigned char *arg = hn->tbl0;
            if (func != 0) {
                func(arg);
            }
        }
""", """        if (hn->tbl_func != 0) {
            hn->tbl_func(hn->tbl0);
        }
"""))
REPL["kept_lab"] = v(("""    case 0:
    case 0xB:
    case 0xC:
    case 0xD:
    case 0x64:
        break;
    case 2:
        if (fn_803D1460""", """    case 2:
        if (fn_803D1460"""))
REPL["ud_0"] = v(("""    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        ret = sfxcnv_UpDownOfMode(hn, frm);
    }
""", """    ret = 0;
    if (fn_803D102C() != 1) {
        ret = sfxcnv_UpDownOfMode(hn, frm);
    }
"""))
SCORE = ["fn_803CFF44"]
