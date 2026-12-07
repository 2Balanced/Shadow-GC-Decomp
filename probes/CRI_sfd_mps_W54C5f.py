import itertools
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from CRI_sfd_mps_W54C5b import SITES, RI
SCORE = ["fn_803F2BB8"]
H = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {\n"
DC = "    s32 cnt;\n    u8 *p;\n"
BR = """        *skip = 0;
        p = buf;
        if (len >= hn->x028 + 3 && SfdMpsAllZero(buf, hn->x028) != 0) {
            *skip = hn->x028;
        } else {
            for (cnt = 0; len >= 4; cnt++, p++, len--) {
                if (fn_803D4874(p) & 0xD0000) {
                    *skip = cnt;
                    goto found;
                }
            }
            if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
                cnt += len;
            }
            *skip = cnt;
        }
    found:
"""
INL = """static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 *buf, s32 len, s32 *skip) {
%s    *skip = 0;
    p = buf;
    if (len >= hn->x028 + 3 && SfdMpsAllZero(buf, hn->x028) != 0) {
        *skip = hn->x028;
        return;
    }
    for (cnt = 0; len >= 4; cnt++, p++, len--) {
        if (fn_803D4874(p) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

"""
CALL = "        SfdMpsFindPack(hn, buf, len, skip);\n"
REPL = {"base": []}
for dn, d in (("pc", "    u8 *p;\n    s32 cnt;\n"), ("cp", "    s32 cnt;\n    u8 *p;\n")):
    REPL["w_" + dn] = [(H, INL % d + H), (DC, ""), (BR, CALL)]
    for k in ("c1", "c2", "q2", "q4", "x4"):
        REPL["w_%s_%s" % (dn, k)] = [(H, RI + INL % d + H), (DC, ""), (BR, CALL), SITES[k]]
INL2 = """static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 *p, s32 len, s32 *skip) {
    s32 cnt;
    *skip = 0;
    if (len >= hn->x028 + 3 && SfdMpsAllZero(p, hn->x028) != 0) {
        *skip = hn->x028;
        return;
    }
    for (cnt = 0; len >= 4; cnt++, p++, len--) {
        if (fn_803D4874(p) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

"""
REPL["x"] = [(H, INL2 + H), (DC, ""), (BR, CALL)]
for k in ("c1", "c2", "q2", "q4", "x4"):
    REPL["x_" + k] = [(H, RI + INL2 + H), (DC, ""), (BR, CALL), SITES[k]]
for combo in itertools.combinations(["c1", "c2", "q2", "q4", "x4", "q1"], 2):
    REPL["x2_" + "_".join(combo)] = [(H, RI + INL2 + H), (DC, ""), (BR, CALL)] + [SITES[k] for k in combo]
