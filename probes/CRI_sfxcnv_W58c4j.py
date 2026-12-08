# Wave 58 (C4): fn_803CFF44's handle/destination swap. On top of W58c4h's 'swi' (hn in r31), the
# simulation with the traced spill costs wants about four more never-pushed neighbours on hn, frm
# and dst together: copies made while all three are live. The table check's result assigned from
# an inline in one branch (its copy coalesced into the inline's result), in the four table
# updates.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4h as H
SRC = H.SRC
BASE = H.REPL["swi"]
ISN = SRC[SRC.index("/* Whether the table for `mode` has to be made again. */"):]
ISN = ISN[:ISN.index("\n}\n") + 3]
SWP = """        switch (mode) {
        case 0:
        case 0xB:
        case 0xC:
        case 0xD:
        case 0x64:
            break;
        case 2:
            if (fn_803D1460(hn->ahn) != 1) {
                ret = 0;
            }
            break;
        case 1:
        case 4:
        case 5:
        case 0x15:
            ret = 0;
            break;
        }
"""
assert ISN.count(SWP) == 1
INNER = "static inline int sfxcnv_IsTblKept(SfxHn *hn, int mode) {\n    int ret = 1;\n" + "\n".join(l[4:] for l in SWP.rstrip("\n").split("\n")) + "\n    return ret;\n}\n\n"
VB = INNER + ISN.replace(SWP, "        ret = sfxcnv_IsTblKept(hn, mode);\n")
INNER2 = """static inline int sfxcnv_IsTblKept(SfxHn *hn, int mode) {
    int ret;
    switch (mode) {
    case 2:
        if (fn_803D1460(hn->ahn) != 1) {
            ret = 0;
        } else {
            ret = 1;
        }
        break;
    case 1:
    case 4:
    case 5:
    case 0x15:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;
}

"""
VA = INNER2 + ISN.replace(SWP, "        ret = sfxcnv_IsTblKept(hn, mode);\n")
INNER3 = INNER.replace("(SfxHn *hn, int mode) {\n    int ret = 1;\n", "(SfxHn *hn, int mode, int ret) {\n")
VC = INNER3 + ISN.replace(SWP, "        ret = sfxcnv_IsTblKept(hn, mode, ret);\n")
REPL = {}
REPL["swi"] = BASE
REPL["isn_b"] = BASE + [(ISN, VB)]
REPL["isn_a"] = BASE + [(ISN, VA)]
REPL["isn_c"] = BASE + [(ISN, VC)]
REPL["isn_b0"] = [(ISN, VB)]
SCORE = ["fn_803CFF44"]
