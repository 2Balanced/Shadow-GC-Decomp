SCORE = ["fn_803F4D04"]
REPL = {}
D0 = """    SfdMpvWork *w = hn->work;
    s32 type;
    s32 skip;
    SfdMpvWork *w2;
    void *mpv;
    s32 st;
    s32 a;
    s32 b;
    if (fn_803FC0D8(hn, 0x2F) == 1) {"""
REPL["f1"] = [(D0, """    s32 a;
    s32 b;
    SfdMpvWork *w = hn->work;
    s32 type;
    s32 skip;
    SfdMpvWork *w2;
    void *mpv;
    s32 st;
    if (fn_803FC0D8(hn, 0x2F) == 1) {""")]
B0 = """    if (w2->x110 != 0) {
        fn_803D7CAC(mpv, &a, &b);
        if (a == 1) {
            st = 5;
        } else {
            if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
                b = 1;
            }
            if (b == 1) {
                st = 2;
            }
        }
    }
"""
REPL["f2"] = [(B0, """    if (w2->x110 != 0) {
        s32 a;
        s32 b;
        fn_803D7CAC(mpv, &a, &b);
        if (a == 1) {
            st = 5;
        } else {
            if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
                b = 1;
            }
            if (b == 1) {
                st = 2;
            }
        }
    }
"""), ("    s32 st;\n    s32 a;\n    s32 b;\n    if (fn_803FC0D8(hn, 0x2F) == 1) {", "    s32 st;\n    if (fn_803FC0D8(hn, 0x2F) == 1) {")]
INL = """static inline s32 SfdMpvDecState(SfdMpvHn *hn, void *mpv, s32 st) {
    s32 a;
    s32 b;
    fn_803D7CAC(mpv, &a, &b);
    if (a == 1) {
        st = 5;
    } else {
        if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
            b = 1;
        }
        if (b == 1) {
            st = 2;
        }
    }
    return st;
}

s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {
"""
REPL["f3"] = [(B0, "    if (w2->x110 != 0) {\n        st = SfdMpvDecState(hn, mpv, st);\n    }\n"), ("    s32 st;\n    s32 a;\n    s32 b;\n    if (fn_803FC0D8(hn, 0x2F) == 1) {", "    s32 st;\n    if (fn_803FC0D8(hn, 0x2F) == 1) {"), ("s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {\n", INL)]
TAIL = """    w2 = hn->work;
    mpv = w2->mpv;
    st = w2->x074;
    if (w2->x110 != 0) {
        fn_803D7CAC(mpv, &a, &b);
        if (a == 1) {
            st = 5;
        } else {
            if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
                b = 1;
            }
            if (b == 1) {
                st = 2;
            }
        }
    }
    if (skip == 1) {
        if (w->pic.x18 == 1 || w->pic.x18 == 2) {
            st = 2;
        }
    } else if (st == 2) {
        st = 3;
    } else if (st == 3) {
        st = 5;
    }
    w2->x074 = st;
    return skip;
}
"""
INL2 = """static inline void SfdMpvSetState(SfdMpvHn *hn, SfdMpvWork *w, s32 skip) {
    SfdMpvWork *w2 = hn->work;
    void *mpv = w2->mpv;
    s32 st = w2->x074;
    s32 a;
    s32 b;
    if (w2->x110 != 0) {
        fn_803D7CAC(mpv, &a, &b);
        if (a == 1) {
            st = 5;
        } else {
            if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
                b = 1;
            }
            if (b == 1) {
                st = 2;
            }
        }
    }
    if (skip == 1) {
        if (w->pic.x18 == 1 || w->pic.x18 == 2) {
            st = 2;
        }
    } else if (st == 2) {
        st = 3;
    } else if (st == 3) {
        st = 5;
    }
    w2->x074 = st;
}

s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {
"""
DECL = """    SfdMpvWork *w2;
    void *mpv;
    s32 st;
    s32 a;
    s32 b;
    if (fn_803FC0D8(hn, 0x2F) == 1) {"""
REPL["f4"] = [(TAIL, "    SfdMpvSetState(hn, w, skip);\n    return skip;\n}\n"), (DECL, "    if (fn_803FC0D8(hn, 0x2F) == 1) {"), ("s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {\n", INL2)]
