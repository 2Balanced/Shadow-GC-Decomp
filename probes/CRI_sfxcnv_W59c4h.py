# Wave 59 (C4): fn_803CFF44. W59c4g's three code-identical savings together (prm.tbl as ?:, while
# loops, GetTblMode with returns: gap 487 expected, retail 466), and more candidates on top.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4g as G
SRC = G.SRC
C = G.REPL["a_tbl"] + G.REPL["f_while"][len(G.M2):] + G.REPL["j_gtm"][len(G.M2):]
for o, n in C[len(G.M2):]:
    SRC = SRC.replace(o, n, 1)
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return C + list(pairs)
REPL = {}
REPL["c3"] = C
REPL["u2"] = v(("static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm, int mode) {\n    int ret;\n    switch (mode) {\n",
                "static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm) {\n    int ret;\n    switch (fn_803CFA34(hn)) {\n"),
               ("ret = sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn));", "ret = sfxcnv_UpDownOfMode(hn, frm);"))
REPL["hgt"] = v(("""    if (hn->out_height == 0) {
        prm.height = frm->height;
    } else {
        prm.height = hn->out_height;
    }
""", "    prm.height = hn->out_height == 0 ? frm->height : hn->out_height;\n"))
REPL["ut"] = v(("""    if (sfxcnv_IsNeedMakeTable(hn, mode) == 1) {
        hn->tbl_mode = mode;
        sfxcnv_MakeTable(hn, frm, mode);
    }
""", """    if (sfxcnv_IsNeedMakeTable(hn, mode) != 1) {
        return;
    }
    hn->tbl_mode = mode;
    sfxcnv_MakeTable(hn, frm, mode);
"""))
REPL["isn3"] = v(("""    int ret = 1;
    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else if (hn->tbl_mode == mode) {
        ret = sfxcnv_IsTblKept(hn, mode);
    }
    return ret;
""", """    int ret = 1;
    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else {
        if (hn->tbl_mode == mode) {
            ret = sfxcnv_IsTblKept(hn, mode);
        }
    }
    return ret;
"""))
REPL["gfm"] = v(("""    if (frm->compo == 0x51) {
        return 4;
    } else if (frm->compo == 0x61) {
        return 5;
    }
    return 5;
""", """    if (frm->compo == 0x51) {
        return 4;
    }
    if (frm->compo == 0x61) {
        return 5;
    }
    return 5;
"""))
REPL["gtm2"] = v(("""    if (hn->compo == 0x51) {
        return 4;
    } else if (hn->compo == 0x61) {
        return 5;
    }
    return sfxcnv_GetFrmTblMode(frm);
""", """    if (hn->compo == 0x51) {
        return 4;
    }
    if (hn->compo == 0x61) {
        return 5;
    }
    return sfxcnv_GetFrmTblMode(frm);
"""))
REPL["c11"] = v(("""    case 0x11:
        if (frm->field_90 != 1) {
            sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);
            break;
        }
""", """    case 0x11:
        if (frm->field_90 == 1) {
            goto tbl15;
        }
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);
        break;
"""), ("    case 0x1001:\n        sfxcnv_UpdateTable", "    case 0x1001:\n    tbl15:\n        sfxcnv_UpdateTable"))
REPL["upd"] = v(("""    if (ret == 1) {
        prm.updown = 1;
    } else {
        prm.updown = 0;
    }
""", """    prm.updown = 0;
    if (ret == 1) {
        prm.updown = 1;
    }
"""))
SCORE = ["fn_803CFF44"]
