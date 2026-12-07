import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
H1 = "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n    CftBuf src;\n    CftPrm prm;\n"
H2 = "static inline void sfxcnv_UpdateTable(SfxHn *hn, SfxFrm *frm, int mode) {\n"
W = {"h": "    hn = (SfxHn *)hn;\n", "f": "    frm = (SfxFrm *)frm;\n", "d": "    dst = (CftBuf *)dst;\n"}
REPL = {}
for n in (1, 2, 3):
    for sub in itertools.combinations("hfd", n):
        w = "".join(W[k] for k in sub)
        REPL["E" + "".join(sub)] = [(H1, H1 + w)]
        w2 = "".join(W[k] for k in sub if k != "d")
        if w2:
            REPL["EU" + "".join(sub)] = [(H1, H1 + w), (H2, H2 + w2)]
for sub in (("h",), ("f",), ("h", "f")):
    REPL["U" + "".join(sub)] = [(H2, H2 + "".join(W[k] for k in sub))]
SCORE = ["fn_803CFF44"]
