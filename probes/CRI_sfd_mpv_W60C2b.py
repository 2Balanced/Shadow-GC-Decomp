# wave 60 C2: fn_803F770C, FIND1 as a source-only inline function (its locals become depth-1
# inline locals, numbered above the declared locals and, being the first expansion, above
# SfdMpvChkSpace's): the code out-parameter by pointer, by return value, or kept in the caller.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_W60C2a import F1, FIND1

SCORE = ["fn_803F770C"]
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"

# (a) whole search in an inline: pos returned, code through a pointer
INL_A = """static inline u8 *SfdMpvFindX(SfdSjInfo *si, u32 mask, u8 *tmp, u32 *code) {
%s    pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (pos != NULL) {
        *code = fn_803D7224(pos);
    } else if (si->c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si->c1.len < 3) ? si->c1.len : 3;
        n2 = (si->c2.len < 3) ? si->c2.len : 3;
        memcpy(tmp, si->c1.data + si->c1.len - n1, n1);
        memcpy(tmp + n1, si->c2.data, n2);
        lim = n2 + n1 - 3;
        p = tmp;
        for (i = 0; i < lim; p++, i++) {
            if ((t = fn_803D7224(p)) & mask) {
                *code = t;
                pos = si->c1.data + si->c1.len - n1 + i;
                goto found;
            }
        }
        pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (pos != NULL) {
            *code = fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
found:
    return pos;
}

"""
DECLS = {
 "d0": "    u8 *pos;\n    s32 n1;\n    s32 n2;\n    s32 lim;\n    u8 *p;\n    s32 i;\n    u32 t;\n",
 "d1": "    u32 t;\n    s32 i;\n    u8 *p;\n    s32 lim;\n    s32 n2;\n    s32 n1;\n    u8 *pos;\n",
}
CALL_A = "    pos = SfdMpvFindX(&si, 0xCE, tmp1, &code);\n"

# (b) only the split part in an inline (the caller keeps pos/code)
INL_B = """static inline u8 *SfdMpvSplitX(SfdSjInfo *si, u32 mask, u8 *tmp, u32 *code) {
%s    n1 = (si->c1.len < 3) ? si->c1.len : 3;
    n2 = (si->c2.len < 3) ? si->c2.len : 3;
    memcpy(tmp, si->c1.data + si->c1.len - n1, n1);
    memcpy(tmp + n1, si->c2.data, n2);
    lim = n2 + n1 - 3;
    p = tmp;
    for (i = 0; i < lim; p++, i++) {
        if ((t = fn_803D7224(p)) & mask) {
            *code = t;
            return si->c1.data + si->c1.len - n1 + i;
        }
    }
    return NULL;
}

"""
DECLB = {"d0": "    s32 n1;\n    s32 n2;\n    s32 lim;\n    u8 *p;\n    s32 i;\n    u32 t;\n",
         "d1": "    u32 t;\n    s32 i;\n    u8 *p;\n    s32 lim;\n    s32 n2;\n    s32 n1;\n"}
CALL_B = FIND1.replace("""        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        memcpy(tmp1, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp1 + n1, si.c2.data, n2);
        lim = n2 + n1 - 3;
        p = tmp1;
        for (i = 0; i < lim; p++, i++) {
            if ((t = fn_803D7224(p)) & 0xCE) {
                code = t;
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found1;
            }
        }
""", """        if ((pos = SfdMpvSplitX(&si, 0xCE, tmp1, &code)) != NULL) {
            goto found1;
        }
""")
assert CALL_B != FIND1

REPL = {}
for k, d in DECLS.items():
    REPL["a_" + k] = [(FN, INL_A % d + FN), (F1, CALL_A)]
for k, d in DECLB.items():
    REPL["b_" + k] = [(FN, INL_B % d + FN), (F1, CALL_B)]
