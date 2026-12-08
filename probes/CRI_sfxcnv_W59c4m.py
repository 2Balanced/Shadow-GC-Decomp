# Wave 59 (C4): where fn_803CFF44's @N numbers go (measurement only, not code-identical): the
# function cut to its first statement, with and without the inline definitions before it.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
import CRI_sfxcnv_W59c4a as A
def cut(src):
    a = src.index("void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {")
    b = src.index("/* Stand-ins: the game does not link the Z table makers")
    return src[a:b]
def nodefs(src):
    a = src.index("/* The up-down decision is written here") if "/* The up-down decision is written here" in src else None
    a = min(x for x in (src.find("static inline int sfxcnv_UpDownOfMode("), src.find("/* The up-down decision is written here")) if x >= 0)
    b = src.index("void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {")
    return src[a:b]
FN1 = """void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    hn->compo = fn_803D1024(frm, "COMPO");
}

"""
REPL = {}
REPL["base_cut"] = [(cut(A.SRC), FN1)]
REPL["base_cut_nd"] = [(cut(A.SRC), FN1), (nodefs(A.SRC), "")]
REPL["c4_cut"] = I.C + [(cut(I.SRC), FN1)]
REPL["c4_cut_nd"] = I.C + [(cut(I.SRC), FN1), (nodefs(I.SRC), "")]
SCORE = ["fn_803CFF44"]
