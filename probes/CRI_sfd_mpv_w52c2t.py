SCORE = ["fn_803F4584"]
REPL = {}
OLD = """    s32 cpitch;
    s32 ypitch;
    s32 mbw;
    s32 csize;
    s32 ysize;
    s32 mbh;
"""
REPL["a"] = [(OLD, "    s32 ypitch;\n    s32 cpitch;\n    s32 mbw;\n    s32 ysize;\n    s32 csize;\n    s32 mbh;\n")]
M = """        mbh = (pic->x04 + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
"""
REPL["b"] = REPL["a"] + [(M, """        mbh = (pic->x04 + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = (mbh / 2) * cpitch;
""")]
REPL["c"] = REPL["a"] + [(M, """        mbh = (pic->x04 + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        csize = mbh / 2 * cpitch;
        ysize = mbh * ypitch;
""")]
B0 = """        mbw = (pic->x00 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        mbh = (pic->x04 + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        pl->p[0].x04 = pl->p[0].x00 + csize;
"""
V = {
"g": """        mbh = (pic->x04 + 15) / 16 * 16;
        mbw = (pic->x00 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        pl->p[0].x04 = pl->p[0].x00 + csize;
""",
"h": """        mbw = (pic->x00 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        mbh = (pic->x04 + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        csize = mbh / 2 * cpitch;
        pl->p[0].x04 = pl->p[0].x00 + csize;
""",
"i": """        mbh = (pic->x04 + 15) / 16 * 16;
        mbw = (pic->x00 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        csize = mbh / 2 * cpitch;
        pl->p[0].x04 = pl->p[0].x00 + csize;
""",
"j": """        mbw = pic->x00;
        mbh = pic->x04;
        mbw = (mbw + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        mbh = (mbh + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        pl->p[0].x04 = pl->p[0].x00 + csize;
""",
}
for k, v in V.items():
    REPL[k] = REPL["a"] + [(B0, v)]
H = V["h"]
W = {
"k": H.replace("        mbw = (pic->x00 + 15) / 16 * 16;\n", "        mbh = pic->x04;\n        mbw = (pic->x00 + 15) / 16 * 16;\n").replace("        mbh = (pic->x04 + 15) / 16 * 16;\n", "        mbh = (mbh + 15) / 16 * 16;\n"),
"l": H.replace("        mbw = (pic->x00 + 15) / 16 * 16;\n", "        mbh = pic->x04;\n        mbw = pic->x00;\n        mbw = (mbw + 15) / 16 * 16;\n").replace("        mbh = (pic->x04 + 15) / 16 * 16;\n", "        mbh = (mbh + 15) / 16 * 16;\n"),
"m": H.replace("        mbw = (pic->x00 + 15) / 16 * 16;\n", "        mbh = pic->x04 + 15;\n        mbw = (pic->x00 + 15) / 16 * 16;\n").replace("        mbh = (pic->x04 + 15) / 16 * 16;\n", "        mbh = mbh / 16 * 16;\n"),
}
for k, v in W.items():
    REPL[k] = REPL["a"] + [(B0, v)]
K = W["k"]
DECL2 = "    s32 ypitch;\n    s32 cpitch;\n    s32 mbw;\n    s32 ysize;\n    s32 csize;\n    s32 mbh;\n"
for nm, d in {"n1": DECL2 + "    s32 h;\n", "n2": "    s32 h;\n" + DECL2, "n3": DECL2.replace("    s32 mbh;\n", "    s32 h;\n    s32 mbh;\n")}.items():
    REPL[nm] = [(OLD, d), (B0, K.replace("        mbh = pic->x04;\n", "        h = pic->x04;\n").replace("        mbh = (mbh + 15) / 16 * 16;\n", "        mbh = (h + 15) / 16 * 16;\n"))]
FN = "s32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out) {\n"
INL = """static inline void SfdMpvPitch(s32 w, s32 h, s32 *yp, s32 *cp, s32 *ys, s32 *cs) {
    s32 mbw = (w + 15) / 16 * 16;
    s32 ypitch = (mbw + 31) / 32 * 32;
    s32 cpitch = (mbw / 2 + 31) / 32 * 32;
    s32 mbh = (h + 15) / 16 * 16;
    *yp = ypitch;
}

"""
X = {
"q1": H.replace("        mbw = (pic->x00 + 15) / 16 * 16;\n", "        {\n            s32 h = pic->x04;\n            s32 w0 = pic->x00;\n            mbw = (w0 + 15) / 16 * 16;\n").replace("        mbh = (pic->x04 + 15) / 16 * 16;\n", "            mbh = (h + 15) / 16 * 16;\n        }\n"),
}
for k, v in X.items():
    REPL[k] = REPL["a"] + [(B0, v)]
NX = "static inline u8 *SfdMpvAt(SfdSjInfo *si, s32 i, u8 *p) {\n"
for base in ["n1", "n3", "q1", "k", "h"]:
    for p in ["opt_propagation", "opt_lifetimes", "opt_common_subs"]:
        REPL[base + "_" + p[4:8]] = REPL[base] + [(FN, "#pragma %s off\n" % p + FN), (NX, "#pragma %s reset\n" % p + NX)]
