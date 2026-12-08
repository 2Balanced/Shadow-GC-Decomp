# Wave 59 (C4): fn_803CFF44. W58c4j's isn_b (hn r31; frm/dst swapped; the up-down results r27) wants
# the 0x41 case's mode numbered between the 0x31 and 0x41 expansions' up-down results (colsim:
# v99 -> 77.5..81.5), i.e. at the same inlining depth as the up-down inline's local (depth 2):
# GetTblMode reached through a wrapper inline.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4j as J
SRC = J.SRC
GM = "        mode = sfxcnv_GetTblMode(hn, frm);\n"
FDEF = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {"
assert SRC.count(GM) == 1 and SRC.count(FDEF) == 1
W1 = """static inline int sfxcnv_GetTblModeW(SfxHn *hn, SfxFrm *frm) {
    return sfxcnv_GetTblMode(hn, frm);
}

"""
W2 = """static inline int sfxcnv_GetTblModeW(SfxHn *hn, SfxFrm *frm) {
    int mode = sfxcnv_GetTblMode(hn, frm);
    return mode;
}

"""
def w(t):
    return [(FDEF, t + FDEF), (GM, "        mode = sfxcnv_GetTblModeW(hn, frm);\n")]
REPL = {}
REPL["isnb"] = J.REPL["isn_b"]
REPL["isnb_w1"] = J.REPL["isn_b"] + w(W1)
REPL["isnb_w2"] = J.REPL["isn_b"] + w(W2)
REPL["base_w1"] = w(W1)
REPL["isnb0_w1"] = J.REPL["isn_b0"] + w(W1)
SCORE = ["fn_803CFF44"]
