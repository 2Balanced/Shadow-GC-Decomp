SCORE = ["fn_803F3CF4"]
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("    w->frm[0].pair = &w->bufs.pair[1];\n")
_b = _T.index("    w->frm[15].pair = &w->bufs.pair[16];\n") + len("    w->frm[15].pair = &w->bufs.pair[16];\n")
OLD = _T[_a:_b]
F = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n"
XT = """static inline void SfdMpvLinkPairs(SfdMpvFrm *fr, SfdMpvPair *pr) {
    s32 i;
    for (i = 0; i < 16; i++) {
        fr[i].pair = &pr[i + 1];
    }
}

static inline void SfdMpvLinkPairs2(SfdMpvWork *w) {
    s32 i;
    for (i = 0; i < 16; i++) {
        w->frm[i].pair = &w->bufs.pair[i + 1];
    }
}

"""
REPL = {
 "l1": [(OLD, "    {\n        s32 i;\n        for (i = 0; i < 16; i++) {\n            w->frm[i].pair = &w->bufs.pair[i + 1];\n        }\n    }\n")],
 "l2": [(F, XT + F), (OLD, "    SfdMpvLinkPairs(w->frm, w->bufs.pair);\n")],
 "l3": [(F, XT + F), (OLD, "    SfdMpvLinkPairs2(w);\n")],
 "l4": [(OLD, "    {\n        s32 i;\n        for (i = 0; i < 8; i++) {\n            w->frm[i].pair = &w->bufs.pair[i + 1];\n            w->frm[i + 8].pair = &w->bufs.pair[i + 9];\n        }\n    }\n")],
 "h1": [(OLD, OLD.replace("    w->frm[8].pair", "    {\n    }\n    w->frm[8].pair"))],
}
