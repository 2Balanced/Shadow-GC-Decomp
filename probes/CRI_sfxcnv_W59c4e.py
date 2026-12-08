# Wave 59 (C4): fn_803CFF44. On isn_b (W58c4j) the mode of the 0x41 case wants depth 2 (W59c4d:
# wrapper, 80 rows, frm/dst swap left) and colsim asks for one more neighbour of frm: the mode
# split in two inlines, the handle's compo in GetTblMode and the frame's in an inline it calls
# from its else branch, so GetTblMode's mode is a surviving copy (never pushed, live in the table
# code where hn, frm and dst are live) of the frame inline's mode (depth 2).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4j as J
SRC = J.SRC
GT = SRC[SRC.index("static inline int sfxcnv_GetTblMode("):]
GT = GT[:GT.index("\n}\n") + 3]
assert SRC.count(GT) == 1
M1 = """static inline int sfxcnv_GetFrmTblMode(SfxFrm *frm) {
    int mode;
    if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;
}

static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else {
        mode = sfxcnv_GetFrmTblMode(frm);
    }
    return mode;
}
"""
M2 = M1.replace("""    int mode;
    if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;""", """    if (frm->compo == 0x51) {
        return 4;
    } else if (frm->compo == 0x61) {
        return 5;
    }
    return 5;""")
M3 = M1.replace("(SfxFrm *frm) {", "(SfxHn *hn, SfxFrm *frm) {").replace("sfxcnv_GetFrmTblMode(frm)", "sfxcnv_GetFrmTblMode(hn, frm)")
REPL = {}
REPL["isnb_m1"] = J.REPL["isn_b"] + [(GT, M1)]
REPL["isnb_m2"] = J.REPL["isn_b"] + [(GT, M2)]
REPL["isnb_m3"] = J.REPL["isn_b"] + [(GT, M3)]
REPL["base_m1"] = [(GT, M1)]
SCORE = ["fn_803CFF44"]
