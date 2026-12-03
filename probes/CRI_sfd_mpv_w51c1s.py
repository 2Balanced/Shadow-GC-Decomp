SCORE = ["fn_803F7E74"]
ANCH = "s32 fn_803F7E74(SfdMpvHn *hn) {\n"
DECL_OLD = """    SfdMpvWork *w;
    void *mpv;
    SfdMpvRec rec;
    s32 out;
    s32 err;
"""
BLK_OLD = """    if (hn->x048 == 2) {
        w = hn->work;
        mpv = w->mpv;
        rec.data = (u8 *)fn_803FC0D8(hn, 0x5D);
        rec.len = fn_803FC0D8(hn, 0x5E);
        if (rec.data != NULL && rec.len != 0 && w->x078 == 0xC0 && fn_803D94D0(mpv, &rec, &out) == 0) {
            w->x074 = 2;
            w->x078 = 0xC8;
        }
    }
"""
def inl(locs, recloc):
    d = "".join("    %s\n" % l for l in locs)
    if recloc:
        sig = "static inline void SfdMpvFirstX(SfdMpvHn *hn) {\n" + d + "    SfdMpvRec rec;\n    s32 out;\n"
        r, o = "rec", "&out"
    else:
        sig = "static inline void SfdMpvFirstX(SfdMpvHn *hn, SfdMpvRec *rp, s32 *op) {\n" + d
        r, o = "(*rp)", "op"
    return sig + """    w = hn->work;
    mpv = w->mpv;
    %s.data = (u8 *)fn_803FC0D8(hn, 0x5D);
    %s.len = fn_803FC0D8(hn, 0x5E);
    if (%s.data != NULL && %s.len != 0 && w->x078 == 0xC0 && fn_803D94D0(mpv, &%s, %s) == 0) {
        w->x074 = 2;
        w->x078 = 0xC8;
    }
}

""" % (r, r, r, r, r, o)
REPL = {}
for ln, locs in {"wm": ["SfdMpvWork *w;", "void *mpv;"], "mw": ["void *mpv;", "SfdMpvWork *w;"]}.items():
    for rn, recloc in {"r": True, "p": False}.items():
        call = "    if (hn->x048 == 2) {\n        SfdMpvFirstX(hn%s);\n    }\n" % ("" if recloc else ", &rec, &out")
        decl = "    s32 err;\n" if recloc else "    SfdMpvRec rec;\n    s32 out;\n    s32 err;\n"
        REPL[ln + rn] = [(ANCH, inl(locs, recloc) + ANCH), (DECL_OLD, decl), (BLK_OLD, call)]
