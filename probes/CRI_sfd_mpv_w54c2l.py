SCORE = ["fn_803F3BA0"]
F = "s32 fn_803F3BA0(SfdMpvHn *hn) {\n"
XT = """static inline s32 SfdMpvIdS(s32 x) {
    return x;
}

static inline SfdMpvWork *SfdMpvWk(SfdMpvHn *hn) {
    SfdMpvWork *w = hn->work;
    return w;
}

static inline SfdMpvWork *SfdMpvWk2(SfdMpvHn *hn) {
    return hn->work;
}

"""
D0 = """    void *mpv;
    SfdMpvWork *w = hn->work;
    mpv = w->mpv;
"""
D1 = """    SfdMpvWork *w = hn->work;
    void *mpv;
    mpv = w->mpv;
"""
C1 = ("    if (fn_803D9FD8(mpv) != 0) {", "    if (SfdMpvIdS(fn_803D9FD8(mpv)) != 0) {")
C2 = ("        return fn_803F1478(hn, 0xFF000F0C);", "        return SfdMpvIdS(fn_803F1478(hn, 0xFF000F0C));")
REPL = {}
for dk, d in [("o", D0), ("s", D1)]:
    base = [(F, XT + F)] + ([(D0, D1)] if dk == "s" else [])
    REPL[dk] = base
    REPL[dk + "c1"] = base + [C1]
    REPL[dk + "c2"] = base + [C2]
    REPL[dk + "c12"] = base + [C1, C2]
    REPL[dk + "g1"] = base + [(d, d.replace("= hn->work;", "= SfdMpvWk(hn);"))]
    REPL[dk + "g2"] = base + [(d, d.replace("= hn->work;", "= SfdMpvWk2(hn);"))]
