# Wave 58 (C4): fn_803CFF44's handle/destination swap. Five copies of dst coalesced into dst and
# live while hn and frm are (one per expansion of ExecCnvByCbFunc after which dst is dead) give
# retail's colours in the simulation: try forms that keep the inline's dst parameter a copy.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
CB = """    if (hn->cnv_func != 0) {
        hn->cnv_func(&src, dst, &prm);
    }
}
"""
assert SRC.count(CB) == 1
FHDR = "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n"
assert SRC.count(FHDR) == 1
CALLS = "sfxcnv_ExecCnvByCbFunc(hn, frm, dst, "
REPL = {"base": []}
REPL["self"] = [(CB, CB[:-2] + "    dst = dst;\n}\n")]
REPL["dead0"] = [(CB, CB[:-2] + "    dst = 0;\n}\n")]
REPL["cast"] = [("        " + CALLS, "        sfxcnv_ExecCnvByCbFunc(hn, frm, (CftBuf *)dst, ")]
REPL["addr"] = [("        " + CALLS, "        sfxcnv_ExecCnvByCbFunc(hn, frm, &*dst, ")]
REPL["plus0"] = [("        " + CALLS, "        sfxcnv_ExecCnvByCbFunc(hn, frm, dst + 0, ")]
REPL["idx0"] = [("        " + CALLS, "        sfxcnv_ExecCnvByCbFunc(hn, frm, &dst[0], ")]
REPL["vd"] = [(FHDR, FHDR.replace("CftBuf *dst, int use_tbl) {\n", "void *dst_, int use_tbl) {\n    CftBuf *dst = dst_;\n"))]
REPL["vd2"] = [(FHDR, FHDR.replace("CftBuf *dst, int use_tbl) {\n", "void *dst_, int use_tbl) {\n    CftBuf *dst;\n")),
               ("    memset(&src, 0, sizeof(src));\n    sfxcnv_MakeCftSrcBuf(hn, frm, &src);\n    if (use_tbl)",
                "    dst = dst_;\n    memset(&src, 0, sizeof(src));\n    sfxcnv_MakeCftSrcBuf(hn, frm, &src);\n    if (use_tbl)")]
SCORE = ["fn_803CFF44"]
