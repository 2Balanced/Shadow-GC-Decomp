# Wave 57 (C4): fn_803CFF44's hn/dst swap. colsim (build/t/sfx_cs.py in the C4 worktree): five
# coalesced neighbours shared by hn and frm (copies of dst live while both are) give retail's three
# parameter registers. Variants: copies of dst inside the six ExecCnvByCbFunc expansions.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void sfxcnv_ExecCnvByCbFunc(")
e = SRC.index("/* Whether the table for `mode` has to be made again. */")
FN = SRC[a:e]
HEAD = "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n    CftBuf src;\n    CftPrm prm;\n"
assert FN.startswith(HEAD)
BODY = FN[len(HEAD):]
FLIP = """    if (fn_803CFA24(hn) == 1) {
        dst->plane[0].ptr += dst->plane[0].pitch * (dst->plane[0].height - 1);
        dst->plane[0].pitch = -dst->plane[0].pitch;
    }
    if (hn->cnv_func != 0) {
        hn->cnv_func(&src, dst, &prm);
    }
"""
assert FLIP in BODY
REPL = {
    "d_all": [(FN, HEAD + "    CftBuf *d;\n    d = dst;\n" + BODY.replace("dst", "d"))],
    "d_init": [(FN, HEAD + "    CftBuf *d = dst;\n" + BODY.replace("dst", "d"))],
    "d_first": [(FN, "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n    CftBuf *d = dst;\n    CftBuf src;\n    CftPrm prm;\n" + BODY.replace("dst", "d"))],
    "d_flip": [(FN, HEAD + "    CftBuf *d;\n" + BODY.replace(FLIP, "    d = dst;\n" + FLIP.replace("dst", "d")))],
    "pl_flip": [(FN, HEAD + BODY.replace(FLIP, FLIP.replace("""        dst->plane[0].ptr += dst->plane[0].pitch * (dst->plane[0].height - 1);
        dst->plane[0].pitch = -dst->plane[0].pitch;
""", """        CftPlane *pl = &dst->plane[0];
        pl->ptr += pl->pitch * (pl->height - 1);
        pl->pitch = -pl->pitch;
""")))],
    "vparam": [(FN, FN.replace("CftBuf *dst, int use_tbl) {\n", "void *dstv, int use_tbl) {\n    CftBuf *dst = dstv;\n"))],
}
SCORE = ["fn_803CFF44"]
