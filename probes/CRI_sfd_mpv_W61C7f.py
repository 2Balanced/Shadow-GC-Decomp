# wave 61 C7: fn_803F770C, the 15-row form plus one more coalesced copy at FIND1's c2 search
# (colsim/dup3: a copy coalesced into pos or into the result temporary there gives retail's
# colouring): SfdMpvSplitFind keeps the c2 search's result in a local of its own (p2), which is
# compared, passed to fn_803D7224 and copied into *pos.
SCORE = ["fn_803F770C"]
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import CRI_sfd_mpv_W61C7c as C
AFTER = C.AFTER
_T = C._T
OLD = """    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else {
        *pos = NULL;
    }
}
"""
assert _T.count(OLD) == 1
DECL = "    s32 i;\n    u32 t;\n    for (i = 0; i < n1 + n2 - 3; i++) {\n"
assert _T.count(DECL) == 1
def v(body, first=False):
    d = ("    u8 *p2;\n" + DECL) if first else DECL.replace("    u32 t;\n", "    u32 t;\n    u8 *p2;\n")
    return AFTER + [(OLD, body), (DECL, d)]
A = """    p2 = fn_803D7038(si->c2.data, si->c2.len, mask);
    *pos = p2;
    if (p2 != NULL) {
        *code = fn_803D7224(p2);
    } else {
        *pos = NULL;
    }
}
"""
B = """    *pos = p2 = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (p2 != NULL) {
        *code = fn_803D7224(p2);
    } else {
        *pos = NULL;
    }
}
"""
D = """    p2 = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (p2 != NULL) {
        *code = fn_803D7224(p2);
    } else {
        p2 = NULL;
    }
    *pos = p2;
}
"""
REPL = {"t1a": v(A), "t1b": v(B), "t1d": v(D), "t1a_f": v(A, True), "t1d_f": v(D, True)}
# Results: t1a 17 (475), t1b 17 (475), t1d 20 (476), t1a_f 17, t1d_f 20: the local adds an mr and no
# coalesced neighbour (code still 14 coalesced, degree 73).
