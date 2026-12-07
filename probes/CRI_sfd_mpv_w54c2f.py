SCORE = ["fn_803F6DB8"]
OLD = """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 used;
    s32 res;
    s32 err;
    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {
        hn->tm.tcEC = hn->tm.tcC0;
    }
"""
W = "    { SfdMpvTc *p = &hn->tm.%s; %s = p++; }\n"
V = {}
V["s1"] = """    SfdMpvTc *src;
    SfdMpvTc *dst;
    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 used;
    s32 res;
    s32 err;
""" + W % ("tcC0", "src") + W % ("tcEC", "dst") + """    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {
        *dst = *src;
    }
"""
V["s2"] = """    SfdMpvTc *src;
    SfdMpvTc *dst;
    SfdMpvWork *w;
    void *mpv;
    s32 used;
    s32 res;
    s32 err;
""" + W % ("tcC0", "src") + "    w = hn->work;\n" + W % ("tcEC", "dst") + """    mpv = w->mpv;
    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {
        *dst = *src;
    }
"""
V["s3"] = """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 used;
    s32 res;
    s32 err;
    SfdMpvTcKeep(&hn->tm.tcEC, &hn->tm.tcC0, &hn->tm.tc118);
"""
V["s4"] = """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 used;
    s32 res;
    s32 err;
    SfdMpvTcKeep2(hn, &hn->tm.tcEC, &hn->tm.tcC0);
"""
V["s5"] = V["s1"].replace("hn->tm.tcC0.x24 <", "src->x24 <")
XT = """static inline void SfdMpvTcKeep(SfdMpvTc *dst, SfdMpvTc *src, SfdMpvTc *lim) {
    if (src->x24 < lim->x24) {
        *dst = *src;
    }
}

static inline void SfdMpvTcKeep2(SfdMpvHn *hn, SfdMpvTc *dst, SfdMpvTc *src) {
    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {
        *dst = *src;
    }
}

static inline s32 SfdMpvSkipDec("""
REPL = {k: [(OLD, v), ("static inline s32 SfdMpvSkipDec(", XT)] for k, v in V.items()}
R2 = ("        return fn_803F47F4(hn, sj);\n", "        err = fn_803F47F4(hn, sj);\n        goto end;\n")
R3 = ("        return fn_803F47F4(hn, sj);\n    }\n    if (code != 0x80", "        err = fn_803F47F4(hn, sj);\n    } else if (code != 0x80")
for k in list(V):
    REPL[k + "_r"] = REPL[k] + [R2]
    REPL[k + "_e"] = REPL[k] + [R3]
