# Wave 59 (C4): fn_803CFF44 matches with W59c4e's isnb_m2 (0 rows) but its @N gap before "COMPO" is
# 509 against retail's 466. Code-identical spellings that cost fewer numbers, each alone on isnb_m2.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4e as E
SRC = E.SRC
for o, n in E.REPL["isnb_m2"]:
    assert SRC.count(o) == 1
    SRC = SRC.replace(o, n, 1)
M2 = E.REPL["isnb_m2"]
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return M2 + list(pairs)
REPL = {}
REPL["m2"] = M2
REPL["a_tbl"] = v(("""    if (use_tbl) {
        prm.tbl = hn->tbl0;
    } else {
        prm.tbl = 0;
    }
""", "    prm.tbl = use_tbl ? hn->tbl0 : 0;\n"))
REPL["d_ud"] = v(("""    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        ret = sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn));
    }
""", "    ret = fn_803D102C() == 1 ? 0 : sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn));\n"))
REPL["e_updn"] = v(("""    if (ret == 1) {
        prm.updown = 1;
    } else {
        prm.updown = 0;
    }
""", "    prm.updown = ret == 1 ? 1 : 0;\n"))
REPL["f_while"] = v(("""        for (i = 0; i <= 15; i++) {
            tbl[i] = 0;
        }
        for (i = 16; i <= 235; i++) {
            tbl[i] = (i - 16) * 1.164f;
        }
        for (i = 236; i <= 255; i++) {
            tbl[i] = 0xFF;
        }
""", """        i = 0;
        while (i <= 15) {
            tbl[i] = 0;
            i++;
        }
        i = 16;
        while (i <= 235) {
            tbl[i] = (i - 16) * 1.164f;
            i++;
        }
        i = 236;
        while (i <= 255) {
            tbl[i] = 0xFF;
            i++;
        }
"""))
REPL["g_isn"] = v(("""    int ret = 1;
    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else if (hn->tbl_mode == mode) {
        ret = sfxcnv_IsTblKept(hn, mode);
    }
    return ret;
""", """    if (hn->tbl_mode == 0x64) {
        return 0;
    }
    if (hn->tbl_mode == mode) {
        return sfxcnv_IsTblKept(hn, mode);
    }
    return 1;
"""))
REPL["h_kept"] = v(("""    int ret = 1;
    switch (mode) {
    case 0:
    case 0xB:
    case 0xC:
    case 0xD:
    case 0x64:
        break;
    case 2:
        if (fn_803D1460(hn->ahn) != 1) {
            ret = 0;
        }
        break;
    case 1:
    case 4:
    case 5:
    case 0x15:
        ret = 0;
        break;
    }
    return ret;
""", """    switch (mode) {
    case 0:
    case 0xB:
    case 0xC:
    case 0xD:
    case 0x64:
        break;
    case 2:
        if (fn_803D1460(hn->ahn) != 1) {
            return 0;
        }
        break;
    case 1:
    case 4:
    case 5:
    case 0x15:
        return 0;
    }
    return 1;
"""))
REPL["i_udm"] = v(("""    int ret;
    switch (mode) {
    case -1:
        ret = 0;
        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            ret = 1;
        }
        break;
    case 0:
        ret = 0;
        break;
    case 1:
        ret = 1;
        break;
    default:
        ret = 0;
        break;
    }
    return ret;
""", """    switch (mode) {
    case -1:
        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            return 1;
        }
        return 0;
    case 0:
        return 0;
    case 1:
        return 1;
    default:
        return 0;
    }
"""))
REPL["j_gtm"] = v(("""    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else {
        mode = sfxcnv_GetFrmTblMode(frm);
    }
    return mode;
""", """    if (hn->compo == 0x51) {
        return 4;
    } else if (hn->compo == 0x61) {
        return 5;
    }
    return sfxcnv_GetFrmTblMode(frm);
"""))
REPL["k_and"] = v(("""        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            ret = 1;
        }
""", """        if (frm->sud != 0) {
            if (fn_803CF8DC(frm->sud, frm->sud_size) == 1) {
                if (fn_803CFA2C(hn) == 0) {
                    ret = 1;
                }
            }
        }
"""))
SCORE = ["fn_803CFF44"]
