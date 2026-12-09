# wave 61 C7: fn_803F770C, the 15-row form plus one more coalesced temporary at the end pointer
# (colsim, build/t/dup3.py: a copy coalesced into end, q's load, FIND1's pos/n1, FINDB's values or
# the *pcode block gives retail's colouring; FIND1's split loop and memcpy do not): end as a
# conditional expression, end as an inline's result (the data end of the SJ's last chunk).
SCORE = ["fn_803F770C"]
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import CRI_sfd_mpv_W61C7c as C
AFTER = C.AFTER
_T = C._T
END = """        if (si.c2.len == 0) {
            end = si.c1.data + si.c1.len;
        } else {
            end = si.c2.data + si.c2.len;
        }
"""
assert _T.count(END) == 1
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
INL = """static inline u8 *SfdMpvEnd(SfdSjInfo *si) {
    if (si->c2.len == 0) {
        return si->c1.data + si->c1.len;
    }
    return si->c2.data + si->c2.len;
}

"""
INL2 = """static inline u8 *SfdMpvEnd(SfdSjInfo *si) {
    u8 *e;
    if (si->c2.len == 0) {
        e = si->c1.data + si->c1.len;
    } else {
        e = si->c2.data + si->c2.len;
    }
    return e;
}

"""
REPL = {
    "tern": AFTER + [(END, "        end = (si.c2.len == 0) ? si.c1.data + si.c1.len : si.c2.data + si.c2.len;\n")],
    "inl": AFTER + [(FN, INL + FN), (END, "        end = SfdMpvEnd(&si);\n")],
    "inl2": AFTER + [(FN, INL2 + FN), (END, "        end = SfdMpvEnd(&si);\n")],
}
# Results: tern 15, inl 15, inl2 15 (14 coalesced neighbours each: end's copies are propagated).
