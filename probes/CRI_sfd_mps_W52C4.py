SCORE = ["fn_803F1CB0"]
A = "    if (info != NULL) {\n        w = SfdMpsWorkOf(hn);\n        if (w->x18"
REPL = {}
REPL["base"] = []
REPL["a"] = [(A, "    if (info != NULL) {\n        SfdMpsWork *w2 = SfdMpsWorkOf(hn);\n        if (w2->x18"), ("hn->xe88 = w->x18 - info->x20;", "hn->xe88 = w2->x18 - info->x20;"), ("info->x0c = w->x04;\n                info->x10 = w->x08;", "info->x0c = w2->x04;\n                info->x10 = w2->x08;"), ("info->x20 = w->x10;\n                info->x28 = w->x2c;\n                info->x2c = w->x30;", "info->x20 = w2->x10;\n                info->x28 = w2->x2c;\n                info->x2c = w2->x30;")]
REPL["b"] = [r for r in REPL["a"]]
REPL["b"][0] = (A, "    if (info != NULL) {\n        SfdMpsWork *w2;\n        w2 = SfdMpsWorkOf(hn);\n        if (w2->x18")
REPL["c"] = [r for r in REPL["a"]]
REPL["c"][0] = (A, "    if (info != NULL) {\n        SfdMpsWork *w2 = hn->work;\n        if (w2->x18")
REPL["d"] = [r for r in REPL["a"]]
REPL["d"][0] = (A, "    if (info != NULL) {\n        const SfdMpsWork *w2 = SfdMpsWorkOf(hn);\n        if (w2->x18")
REPL["e"] = [(A, "    if (info != NULL) {\n        w = hn->work;\n        if (w->x18")]
REPL["f"] = [r for r in REPL["a"]]
REPL["f"][0] = (A, "    if (info != NULL) {\n        if (w2 = SfdMpsWorkOf(hn), w2->x18")
REPL["f"].append(("    SfdMpsInfo *info;\n    SfdMpsUpdNum(hn);", "    SfdMpsInfo *info;\n    SfdMpsWork *w2;\n    SfdMpsUpdNum(hn);"))
I = "    info = SfdMpsFrmInfo(hn);\n"
REPL["o1"] = [(I, "    if (hn->frm == NULL) {\n        info = NULL;\n    } else if (hn->work->x20 > 0) {\n        info = NULL;\n    } else {\n        info = &hn->frm->info;\n    }\n")]
REPL["o2"] = [(I, "    info = NULL;\n    if (hn->frm != NULL && hn->work->x20 <= 0) {\n        info = &hn->frm->info;\n    }\n")]
REPL["o3"] = [(I, "    if (hn->frm == NULL || hn->work->x20 > 0) {\n        info = NULL;\n    } else {\n        info = &hn->frm->info;\n    }\n")]
REPL["o4"] = REPL["o1"] + [(A, "    if (info != NULL) {\n        w = hn->work;\n        if (w->x18")]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {\n        w = SfdMpsWorkOf(hn);")
_e = OLD.index("\n}\n", _s) + 1
BLK = OLD[_s:_e]
FNA = "void fn_803F1CB0(SfdMpsHn *hn) {\n"
def mk(decl, blk):
    inl = "static inline void SfdMpsSetInfo(SfdMpsHn *hn) {\n" + decl + blk + "}\n\n"
    return [(BLK, "    SfdMpsSetInfo(hn);\n"), (FNA, inl + FNA)]
REPL["i1"] = mk("    SfdMpsWork *w;\n    SfdMpsInfo *info;\n", BLK)
REPL["i2"] = mk("    SfdMpsInfo *info;\n    SfdMpsWork *w;\n", BLK)
REPL["i3"] = mk("    SfdMpsWork *w;\n    SfdMpsInfo *info;\n", BLK.replace("w = SfdMpsWorkOf(hn);", "w = hn->work;"))
REPL["i4"] = mk("    SfdMpsInfo *info;\n    SfdMpsWork *w;\n", BLK.replace("w = SfdMpsWorkOf(hn);", "w = hn->work;"))
B2 = BLK.replace("    info = SfdMpsFrmInfo(hn);\n", "")
def mk2(params, call, blk):
    inl = "static inline void SfdMpsSetInfo(%s) {\n    SfdMpsWork *w;\n" % params + blk + "}\n\n"
    return [(BLK, "    info = SfdMpsFrmInfo(hn);\n    " + call + "\n"), (FNA, inl + FNA)]
REPL["j1"] = mk2("SfdMpsHn *hn, SfdMpsInfo *info", "SfdMpsSetInfo(hn, info);", B2)
REPL["j2"] = mk2("SfdMpsInfo *info, SfdMpsHn *hn", "SfdMpsSetInfo(info, hn);", B2)
REPL["j3"] = mk2("SfdMpsHn *hn, SfdMpsInfo *info", "SfdMpsSetInfo(hn, info);", B2.replace("w = SfdMpsWorkOf(hn);", "w = hn->work;"))
