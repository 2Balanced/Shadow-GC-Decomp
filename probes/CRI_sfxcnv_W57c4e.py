# Wave 57 (C4): fn_803CFF44: the stack buffers' addresses through pointers in ExecCnvByCbFunc.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void sfxcnv_ExecCnvByCbFunc(")
e = SRC.index("/* Whether the table for `mode` has to be made again. */")
FN = SRC[a:e]
HEAD = "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n    CftBuf src;\n    CftPrm prm;\n"
BODY = FN[len(HEAD):]
s_body = BODY.replace("memset(&src,", "memset(s,").replace("&src)", "s)").replace("(&src,", "(s,")
p_body = BODY.replace("prm.", "p->").replace("&prm)", "p)")
REPL = {
    "s": [(FN, HEAD + "    CftBuf *s = &src;\n" + s_body)],
    "p": [(FN, HEAD + "    CftPrm *p = &prm;\n" + p_body)],
    "sp": [(FN, HEAD + "    CftBuf *s = &src;\n    CftPrm *p = &prm;\n" + s_body.replace("prm.", "p->").replace("&prm)", "p)"))],
}
SCORE = ["fn_803CFF44"]
