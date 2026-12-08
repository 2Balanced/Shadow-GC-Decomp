# Wave 58 (C4): fn_803CFF44's handle/destination swap: call results and loads passed to an
# expanded inline as arguments (the inliner's parameter temporaries, coalesced into r3/r4?), in
# every expansion of ExecCnvByCbFunc where hn, frm and dst are live.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
UD = """    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        switch (fn_803CFA34(hn)) {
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
    }
"""
DECL = "    CftPrm prm;\n    int ret;\n"
ANCH = "/* The up-down decision is written here"
for s in (UD, DECL, ANCH):
    assert SRC.count(s) == 1, s
SWI = """static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm, int mode) {
    int ret;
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
}

"""
UD_SW = """    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        ret = sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn));
    }
"""
SUDI = """static inline int sfxcnv_IsSudUpDown(char *sud, int size) {
    return fn_803CF8DC(sud, size);
}

"""
FLAGI = """static inline int sfxcnv_UpDown(SfxHn *hn, SfxFrm *frm, int flag) {
    int ret;
    if (flag == 1) {
        ret = 0;
    } else {
""" + "\n".join(("    " + l[4:] if l.startswith("    ") else l) for l in UD.split("\n")[3:-2]) + """
    }
    return ret;
}

"""
REPL = {}
REPL["swi"] = [(ANCH, SWI + ANCH), (UD, UD_SW)]
REPL["sudi"] = [(ANCH, SUDI + ANCH), ("fn_803CF8DC(frm->sud, frm->sud_size) == 1", "sfxcnv_IsSudUpDown(frm->sud, frm->sud_size) == 1")]
REPL["flagi"] = [(ANCH, FLAGI + ANCH), (UD, "    ret = sfxcnv_UpDown(hn, frm, fn_803D102C());\n")]
REPL["flagi_swi"] = [(ANCH, SWI + FLAGI.replace(UD.split("\n")[4][4:] if False else "        switch (fn_803CFA34(hn)) {", "        ret = sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn));\n        switch (0) {") + ANCH), (UD, "    ret = sfxcnv_UpDown(hn, frm, fn_803D102C());\n")]
SCORE = ["fn_803CFF44"]
