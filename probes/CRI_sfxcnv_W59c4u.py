# Wave 59 (C4): fn_803CFF44 at 0 rows (W59c4q's nk1gm1, gap 458): the grid of code-identical
# spellings that set the @N gap before "COMPO" (retail 466): table loops while/for, the flip test
# through ret, the stream-header test as && or nested ifs, GetTblMode with returns for the handle.
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4r as R
SRC = R.SRC
B = R.B
GM = """    int mode;
    int m;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else {
        if (frm->compo == 0x51) {
            m = 4;
        } else if (frm->compo == 0x61) {
            m = 5;
        } else {
            m = 5;
        }
        mode = m;
    }
    return mode;
"""
GMR = """    int mode;
    if (hn->compo == 0x51) {
        return 4;
    }
    if (hn->compo == 0x61) {
        return 5;
    }
    if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;
"""
GMR2 = GMR.replace("""        return 4;
    }
    if (hn->compo == 0x61) {""", """        return 4;
    } else if (hn->compo == 0x61) {""")
FL = "    if (fn_803CFA24(hn) == 1) {\n"
assert SRC.count(GM) == 1 and SRC.count(FL) == 1
OPTS = {
    "L": {"w": [], "f": [(R.WH, R.FOR)]},
    "F": {"p": [], "r": [(FL, "    ret = fn_803CFA24(hn);\n    if (ret == 1) {\n")]},
    "S": {"a": [], "n1": [(R.AND, R.NEST1)], "n": [(R.AND, R.NEST)]},
    "G": {"m": [], "r": [(GM, GMR)], "r2": [(GM, GMR2)]},
}
REPL = {}
for l, f, s, g in itertools.product(OPTS["L"], OPTS["F"], OPTS["S"], OPTS["G"]):
    REPL["%s%s%s_%s" % (l, f, s, g)] = B + OPTS["L"][l] + OPTS["F"][f] + OPTS["S"][s] + OPTS["G"][g]
SCORE = ["fn_803CFF44"]
