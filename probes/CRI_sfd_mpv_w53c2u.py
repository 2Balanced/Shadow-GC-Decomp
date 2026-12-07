FN = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n"
LOOP = """    for (i = 0; i < 16; i++) {
        SfdMpvFrmInit(&w->frm[i], &w->buf[i]);
    }
"""
INL = {
 "L1": ("""static inline void SfdMpvInitFrms(SfdMpvWork *w) {
    s32 i;
    for (i = 0; i < 16; i++) {
        SfdMpvFrmInit(&w->frm[i], &w->buf[i]);
    }
}

""", "    SfdMpvInitFrms(w);\n"),
 "L2": ("""static inline void SfdMpvInitFrms(SfdMpvWork *w) {
    s32 i;
    SfdMpvFrm *fr = w->frm;
    for (i = 0; i < 16; i++, fr++) {
        SfdMpvFrmInit(fr, &w->buf[i]);
    }
}

""", "    SfdMpvInitFrms(w);\n"),
 "L3": ("""static inline void SfdMpvInitFrms(SfdMpvWork *w, s32 i) {
    for (; i < 16; i++) {
        SfdMpvFrmInit(&w->frm[i], &w->buf[i]);
    }
}

""", "    SfdMpvInitFrms(w, 0);\n"),
 "L4": ("""static inline void SfdMpvInitFrms(SfdMpvWork *w) {
    SfdMpvFrm *fr = w->frm;
    s32 i;
    for (i = 0; i < 16; i++) {
        SfdMpvFrmInit(fr, &w->buf[i]);
        fr++;
    }
}

""", "    SfdMpvInitFrms(w);\n"),
 "L5": ("""static inline void SfdMpvInitFrms(SfdMpvFrm *fr, u8 **buf) {
    s32 i;
    for (i = 0; i < 16; i++) {
        SfdMpvFrmInit(&fr[i], &buf[i]);
    }
}

""", "    SfdMpvInitFrms(w->frm, w->buf);\n"),
}
REPL = {}
for k, (inl, call) in INL.items():
    REPL[k] = [(FN, inl + FN), (LOOP, call)]
SCORE = ["fn_803F3CF4"]
