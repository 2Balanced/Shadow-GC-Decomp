# Wave 59 (C4): fn_803CFF44 @N count on W59c4i's c4 (0 rows, gap 479, retail 466): spellings that
# should keep the code (inverted if/else, breaks after the last case, an early return, the table
# pointer as the inline's argument).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
SRC = I.SRC
C = I.C
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return C + list(pairs)
REPL = {}
REPL["c4"] = C
REPL["hinv"] = v(("""    if (hn->out_height == 0) {
        prm.height = frm->height;
    } else {
        prm.height = hn->out_height;
    }
""", """    if (hn->out_height != 0) {
        prm.height = hn->out_height;
    } else {
        prm.height = frm->height;
    }
"""))
REPL["uinv"] = v(("""    if (ret == 1) {
        prm.updown = 1;
    } else {
        prm.updown = 0;
    }
""", """    if (ret != 1) {
        prm.updown = 0;
    } else {
        prm.updown = 1;
    }
"""))
REPL["dinv"] = v(("""    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        ret = sfxcnv_UpDownOfMode(hn, frm);
    }
""", """    if (fn_803D102C() != 1) {
        ret = sfxcnv_UpDownOfMode(hn, frm);
    } else {
        ret = 0;
    }
"""))
REPL["tblarg"] = v(("CftBuf *dst, int use_tbl) {", "CftBuf *dst, unsigned char *tbl) {"),
                   ("    prm.tbl = use_tbl ? hn->tbl0 : 0;\n", "    prm.tbl = tbl;\n"),
                   ("            sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);\n            break;", "            sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);\n            break;"))
REPL["cbret"] = v(("""    if (hn->cnv_func != 0) {
        hn->cnv_func(&src, dst, &prm);
    }
}
""", """    if (hn->cnv_func == 0) {
        return;
    }
    hn->cnv_func(&src, dst, &prm);
}
"""))
REPL["ud_brk"] = v(("""    default:
        ret = 0;
        break;
    }
    return ret;
""", """    default:
        ret = 0;
    }
    return ret;
"""))
REPL["sw_brk"] = v(("""ChkCompoByCbFunc : compo is not support.");
        break;
    }
}
""", """ChkCompoByCbFunc : compo is not support.");
    }
}
"""))
REPL["mt_brk"] = v(("""        fn_803D104C(hn, frm, "E201311: sfxcnv_MakeTable : compo is not support.");
        break;
    }
""", """        fn_803D104C(hn, frm, "E201311: sfxcnv_MakeTable : compo is not support.");
    }
"""))
REPL["kept_brk"] = v(("""    case 0x15:
        ret = 0;
        break;
    }
    return ret;
""", """    case 0x15:
        ret = 0;
    }
    return ret;
"""))
REPL["sud_if"] = v(("""        ret = 0;
        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            ret = 1;
        }
""", """        ret = 0;
        if (frm->sud != 0) {
            if (fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                ret = 1;
            }
        }
"""))
SCORE = ["fn_803CFF44"]
