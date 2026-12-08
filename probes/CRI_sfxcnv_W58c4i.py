# Wave 58 (C4): fn_803CFF44's handle/destination swap. W58c4h's 'swi' (the up-down mode's cases
# an inline whose result is assigned in the else branch: the outer result, defined twice, is a copy
# coalesced into the inline's) puts hn in r31; the simulation then wants frm with three more
# never-pushed neighbours. Variants that add copies where frm is live.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4h as H
SRC = H.SRC
BASE = H.REPL["swi"]
HGT = """    if (hn->out_height == 0) {
        prm.height = frm->height;
    } else {
        prm.height = hn->out_height;
    }
"""
assert SRC.count(HGT) == 1
HGTI = """static inline int sfxcnv_GetHeight(SfxHn *hn, SfxFrm *frm) {
    int height;
    if (hn->out_height == 0) {
        height = frm->height;
    } else {
        height = hn->out_height;
    }
    return height;
}

"""
REPL = {}
REPL["swi"] = BASE
REPL["hgt_t"] = BASE + [(HGT, "    prm.height = (hn->out_height == 0) ? frm->height : hn->out_height;\n")]
REPL["hgt_i"] = BASE + [(H.ANCH, HGTI + H.ANCH), (HGT, "    prm.height = sfxcnv_GetHeight(hn, frm);\n")]
# the -1 case's check an inline too (its result another copy)
SUD = """        case -1:
        ret = 0;
        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            ret = 1;
        }
        break;
"""
SUDO = """    case -1:
        ret = 0;
        if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
            ret = 1;
        }
        break;
"""
assert H.SWI.count(SUDO) == 1
SUDI = """static inline int sfxcnv_IsSudUpDown(SfxHn *hn, SfxFrm *frm) {
    int ret = 0;
    if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
        ret = 1;
    }
    return ret;
}

"""
SWI2 = SUDI + H.SWI.replace(SUDO, "    case -1:\n        ret = sfxcnv_IsSudUpDown(hn, frm);\n        break;\n")
REPL["sudi"] = [(H.ANCH, SWI2 + H.ANCH), (H.UD, H.UD_SW)]
# the whole decision after fn_803D102C an inline of hn and frm
SWI3 = H.SWI.replace("static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm, int mode) {\n    int ret;\n    switch (mode) {",
                     "static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm) {\n    int ret;\n    switch (fn_803CFA34(hn)) {")
REPL["swi_hf"] = [(H.ANCH, SWI3 + H.ANCH), (H.UD, H.UD_SW.replace("sfxcnv_UpDownOfMode(hn, frm, fn_803CFA34(hn))", "sfxcnv_UpDownOfMode(hn, frm)"))]
SCORE = ["fn_803CFF44"]
