exec(open("probes/CRI_sfd_mpv_w51c1s.py").read().replace("REPL = {}", "REPL0 = {}").replace("        REPL[ln + rn]", "        REPL0[ln + rn]"))
SJ_OLD = """    sjo = hn->x1FCC;
    sji = hn->x1FC8;
    if (fn_803EF2A0(hn, sjo) != 1 && fn_803EF2A0(hn, sji) == 1 && SfdMpvOutFull(hn) != 0) {
        fn_803EF2B0(hn, sjo, 1);
        if (hn->tm.tc118.x24 != 0x7FFFFFFF) {
            hn->tm.tc118.valid = 1;
        }
    }
"""
def sjinl(order):
    d = "".join("    s32 %s;\n" % v for v in order)
    return "static inline void SfdMpvChkOutX(SfdMpvHn *hn) {\n" + d + SJ_OLD + "}\n\n"
REPL = {}
for base in ["", "wmp"]:
    for on, order in {"oi": ["sjo", "sji"], "io": ["sji", "sjo"]}.items():
        r = list(REPL0[base]) if base else []
        r = r + [(SJ_OLD, "    SfdMpvChkOutX(hn);\n"), ("    s32 sjo;\n    s32 sji;\n", ""), (ANCH, sjinl(order) + ANCH)]
        REPL[(base or "b") + on] = r
INF_OLD = """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 st;
    s32 k;
    s32 m;
    if (fn_803EF280(hn, hn->x1FC8) == 1) {"""
INF = {
 "i0": INF_OLD,
 "i1": """    void *mpv;
    SfdMpvWork *w = hn->work;
    s32 st;
    s32 k;
    s32 m;
    mpv = w->mpv;
    if (fn_803EF280(hn, hn->x1FC8) == 1) {""",
 "i2": """    s32 st;
    s32 k;
    s32 m;
    void *mpv;
    SfdMpvWork *w;
    w = hn->work;
    mpv = w->mpv;
    if (fn_803EF280(hn, hn->x1FC8) == 1) {""",
}
LEN = {
 "l0": [],
 "l1": [("(*rp).len != 0 &&", "(u32)(*rp).len != 0 &&")],
 "l2": [("    (*rp).len = fn_803FC0D8(hn, 0x5E);\n", "    (*rp).len = (u32)fn_803FC0D8(hn, 0x5E);\n"), ("(*rp).len != 0 &&", "(u32)(*rp).len != 0 &&")],
 "l3": [("(*rp).data != NULL && (*rp).len != 0 &&", "(*rp).data != NULL && (*rp).len != NULL &&")],
}
base = REPL["wmpoi"]
REPL = {}
for a, inf in INF.items():
    for b, ln in LEN.items():
        REPL[a + b] = base + [(INF_OLD, inf)] + ln
