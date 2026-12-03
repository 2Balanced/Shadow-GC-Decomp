SCORE = ["fn_803F1CB0"]
T0 = """    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        w = SfdMpsWorkOf(hn);
        if (w->x18 != 0x7FFFFFFFFFFFFFFFLL) {
            hn->xe88 = w->x18 - info->x20;
            if (info->valid == 0) {
                info->x04 = hn->x924 * 50;
                info->x08 = hn->x928;
                info->x0c = w->x04;
                info->x10 = w->x08;
                info->x18 = hn->xe80;
                info->x20 = w->x10;
                info->x28 = w->x2c;
                info->x2c = w->x30;
            }
        }
    }
}
"""
BODY = """        if (w->x18 != 0x7FFFFFFFFFFFFFFFLL) {
            hn->xe88 = w->x18 - info->x20;
            if (info->valid == 0) {
                info->x04 = hn->x924 * 50;
                info->x08 = hn->x928;
                info->x0c = w->x04;
                info->x10 = w->x08;
                info->x18 = hn->xe80;
                info->x20 = w->x10;
                info->x28 = w->x2c;
                info->x2c = w->x30;
            }
        }
"""
INL = "static inline void SfdMpsSetInfo(SfdMpsHn *hn, SfdMpsInfo *info) {\n    SfdMpsWork *w = hn->work;\n" + BODY.replace("\n        ", "\n    ")[4:] + "}\n\nstatic inline void SfdMpsRate("
INL = "static inline void SfdMpsSetInfo(SfdMpsHn *hn, SfdMpsInfo *info) {\n    SfdMpsWork *w = hn->work;\n" + "\n".join(l[4:] for l in BODY.split("\n")) + "}\n\nstatic inline void SfdMpsRate("
REPL = {}
REPL["i1"] = [(T0, "    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {\n        SfdMpsSetInfo(hn, info);\n    }\n}\n"), ("static inline void SfdMpsRate(", INL)]
INL2 = INL.replace("(SfdMpsHn *hn, SfdMpsInfo *info) {\n    SfdMpsWork *w = hn->work;\n", "(SfdMpsHn *hn, SfdMpsInfo *info, SfdMpsWork *w) {\n")
REPL["i2"] = [(T0, "    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {\n        SfdMpsSetInfo(hn, info, hn->work);\n    }\n}\n"), ("static inline void SfdMpsRate(", INL2)]
REPL["i3"] = [(T0, "    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {\n        SfdMpsSetInfo(hn, info, SfdMpsWorkOf(hn));\n    }\n}\n"), ("static inline void SfdMpsRate(", INL2)]
REPL["j1"] = [(T0, T0.replace("        w = SfdMpsWorkOf(hn);\n", "").replace("w->", "hn->work->"))]
REPL["j2"] = [(T0, T0.replace("        w = SfdMpsWorkOf(hn);\n", "").replace("w->", "SfdMpsWorkOf(hn)->"))]
REPL["k1"] = [(T0, T0.replace("    info = SfdMpsFrmInfo(hn);", "    info = (SfdMpsInfo *)SfdMpsFrmInfo(hn);"))]
REPL["k2"] = [(T0, T0.replace("    info = SfdMpsFrmInfo(hn);", "    info = (void *)SfdMpsFrmInfo(hn);"))]
REPL["k3"] = [(T0, T0.replace("    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {", "    {\n    SfdMpsInfo *const info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {").replace("    }\n}\n", "    }\n    }\n}\n")), ("    SfdMpsInfo *info;\n", "")]
REPL["k3"][1] = ("    SfdMpsSys sys;\n    SfdMpsInfo *info;\n    SfdMpsUpdNum(hn);", "    SfdMpsSys sys;\n    SfdMpsUpdNum(hn);")
REPL["k4"] = [(T0, T0.replace("    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {", "    if ((info = SfdMpsFrmInfo(hn)) != NULL) {"))]
