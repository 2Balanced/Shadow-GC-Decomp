import os, itertools
NL = "\n"
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
SIG = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n"
LOC = [(SIG, "void fn_803CFF44(void *a, void *b, void *c) {\n    SfxHn *hn = a;\n    SfxFrm *frm = b;\n    CftBuf *dst = c;\n    int mode;\n")]
ANCH = "static inline void sfxcnv_MakeTable(SfxHn *hn, SfxFrm *frm, int mode) {\n"
GET = ("static inline unsigned char *sfxcnv_Tbl0(SfxHn *hn) {\n    return hn->tbl0;\n}\n\n"
       "static inline void *sfxcnv_Ahn(SfxHn *hn) {\n    return hn->ahn;\n}\n\n"
       "static inline int sfxcnv_Alpha(SfxFrm *frm) {\n    return frm->alpha;\n}\n\n")
def mk(tbl, ahn, alpha):
    r = [(ANCH, GET + ANCH)]
    for f in ["fn_803D14F0", "fn_803D14AC", "fn_803D1468"]:
        old = "        %s(hn->ahn, frm->alpha, hn->tbl0);\n" % f
        new = "        %s(%s, %s, %s);\n" % (f, "sfxcnv_Ahn(hn)" if ahn else "hn->ahn", "sfxcnv_Alpha(frm)" if alpha else "frm->alpha", "sfxcnv_Tbl0(hn)" if tbl else "hn->tbl0")
        r.append((old, new))
    old = "        fn_803D1ACC(hn->zhn, frm->alpha, hn->tbl0);\n"
    r.append((old, "        fn_803D1ACC(hn->zhn, %s, %s);\n" % ("sfxcnv_Alpha(frm)" if alpha else "frm->alpha", "sfxcnv_Tbl0(hn)" if tbl else "hn->tbl0")))
    return r
REPL = {}
for loc in (0, 1):
    for t, a, al in itertools.product((0, 1), repeat=3):
        name = ("L" if loc else "P") + "_t%d_a%d_al%d" % (t, a, al)
        REPL[name] = (LOC if loc else []) + mk(t, a, al)
SCORE = ["fn_803CFF44"]
