# Wave 59 (C4): fn_803CFF44. Cheaper never-pushed neighbours for frm than W58c4j's IsTblKept (+15
# @N for two): more levels in the 0x41 case's mode chain (one copy each, one expansion), with and
# without IsTblKept; the table check's result as a conditional expression.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
import CRI_sfxcnv_W58c4j as J
SRC = I.SRC
C = I.C
ISN_OLD = J.ISN  # the wave 58 IsNeedMakeTable (switch inside)
KEPT = SRC[SRC.index("static inline int sfxcnv_IsTblKept("):]
KEPT = KEPT[:KEPT.index("/* Whether the table")]
ISN_NEW = SRC[SRC.index("/* Whether the table for `mode` has to be made again. */"):]
ISN_NEW = ISN_NEW[:ISN_NEW.index("\n}\n") + 3]
assert SRC.count(KEPT) == 1 and SRC.count(ISN_NEW) == 1
NOKEPT = [(KEPT, ""), (ISN_NEW, ISN_OLD)]
GFM = SRC[SRC.index("static inline int sfxcnv_GetFrmTblMode("):]
GFM = GFM[:GFM.index("\n}\n") + 3]
GTM = SRC[SRC.index("static inline int sfxcnv_GetTblMode("):]
GTM = GTM[:GTM.index("\n}\n") + 3]
assert SRC.count(GFM) == 1 and SRC.count(GTM) == 1
print(GFM, GTM)
CH_F = """static inline int sfxcnv_GetFrmTblMode61(SfxFrm *frm) {
    if (frm->compo == 0x61) {
        return 5;
    }
    return 5;
}

static inline int sfxcnv_GetFrmTblMode(SfxFrm *frm) {
    if (frm->compo == 0x51) {
        return 4;
    }
    return sfxcnv_GetFrmTblMode61(frm);
}
"""
CH_H = """static inline int sfxcnv_GetTblMode61(SfxHn *hn, SfxFrm *frm) {
    if (hn->compo == 0x61) {
        return 5;
    }
    return sfxcnv_GetFrmTblMode(frm);
}

static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
    if (hn->compo == 0x51) {
        return 4;
    }
    return sfxcnv_GetTblMode61(hn, frm);
}
"""
ISNQ = """/* Whether the table for `mode` has to be made again. */
static inline int sfxcnv_IsNeedMakeTable(SfxHn *hn, int mode) {
    int ret = 1;
    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else if (hn->tbl_mode == mode) {
        ret = sfxcnv_IsTblKept(hn, mode);
    }
    return ret;
}
"""
assert ISN_NEW == ISNQ, ISN_NEW
REPL = {}
REPL["c4"] = C
REPL["nokept"] = C + NOKEPT
REPL["chf"] = C + [(GFM, CH_F)]
REPL["chh"] = C + [(GTM, CH_H)]
REPL["chfh"] = C + [(GFM, CH_F), (GTM, CH_H)]
REPL["nk_chf"] = C + NOKEPT + [(GFM, CH_F)]
REPL["nk_chh"] = C + NOKEPT + [(GTM, CH_H)]
REPL["nk_chfh"] = C + NOKEPT + [(GFM, CH_F), (GTM, CH_H)]
SCORE = ["fn_803CFF44"]
