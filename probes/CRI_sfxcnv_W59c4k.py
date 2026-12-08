# Wave 59 (C4): fn_803CFF44. The up-down copy (ret of ExecCnvByCbFunc a surviving copy of an
# inline's result, all of ret's definitions after frm's last use) made by the -1 case alone: the
# switch back in ExecCnvByCbFunc and the stream-header test an inline of its own. Cheaper in @N
# than W59c4h's u2 (the whole switch an inline)?
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
SRC = I.SRC
C = I.C
UDM = SRC[SRC.index("static inline int sfxcnv_UpDownOfMode("):]
UDM = UDM[:UDM.index("\n}\n") + 4]
CALL = "        ret = sfxcnv_UpDownOfMode(hn, frm);\n"
assert SRC.count(UDM) == 1 and SRC.count(CALL) == 1
SW = """        switch (fn_803CFA34(hn)) {
        case -1:
            ret = sfxcnv_IsSudUpDown(hn, frm);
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
"""
S1 = """static inline int sfxcnv_IsSudUpDown(SfxHn *hn, SfxFrm *frm) {
    int ret = 0;
    if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
        ret = 1;
    }
    return ret;
}

"""
S2 = """static inline int sfxcnv_IsSudUpDown(SfxHn *hn, SfxFrm *frm) {
    if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
        return 1;
    }
    return 0;
}

"""
S3 = """static inline int sfxcnv_IsSudUpDown(SfxHn *hn, SfxFrm *frm) {
    int ret;
    ret = 0;
    if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
        ret = 1;
    }
    return ret;
}

"""
REPL = {}
REPL["c4"] = C
for nm, s in (("sud1", S1), ("sud2", S2), ("sud3", S3)):
    REPL[nm] = C + [(UDM, s), (CALL, SW)]
SCORE = ["fn_803CFF44"]
