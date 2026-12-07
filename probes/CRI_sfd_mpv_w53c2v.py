FN = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n"
OLD = "".join("    w->frm[%d].pair = &w->bufs.pair[%d];\n" % (k, k + 1) for k in range(16))
V = {
 "T1": ("", "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = &w->bufs.pair[i + 1];\n    }\n"),
 "T2": ("""static inline void SfdMpvSetPairs(SfdMpvWork *w) {
    s32 i;
    for (i = 0; i < 16; i++) {
        w->frm[i].pair = &w->bufs.pair[i + 1];
    }
}

""", "    SfdMpvSetPairs(w);\n"),
 "T3": ("""static inline void SfdMpvSetPairs(SfdMpvFrm *fr, SfdMpvBuf *b) {
    s32 i;
    for (i = 0; i < 16; i++) {
        fr[i].pair = &b->pair[i + 1];
    }
}

""", "    SfdMpvSetPairs(w->frm, &w->bufs);\n"),
}
REPL = {}
for k, (inl, body) in V.items():
    for u in ["", "#pragma ppc_unroll_instructions_limit 128\n"]:
        REPL[k + ("u" if u else "")] = [(FN, inl + u + FN), (OLD, body)]
SCORE = ["fn_803F3CF4"]
