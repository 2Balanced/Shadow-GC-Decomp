# Wave 59 (C4): fn_803CFF44 at 0 rows, W59c4u's frn (for loops, the flip test through ret, nested
# stream-header ifs): more GetTblMode spellings with returns for the handle's compo (gap 466 wanted).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4u as U
SRC = U.SRC
B = U.REPL["frn_m"]
GM = U.GM
G4 = """    int mode;
    if (hn->compo == 0x51) {
        return 4;
    } else if (hn->compo == 0x61) {
        return 5;
    } else if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;
"""
G5 = """    int mode;
    if (hn->compo == 0x51) {
        return 4;
    } else if (hn->compo == 0x61) {
        return 5;
    } else {
        if (frm->compo == 0x51) {
            mode = 4;
        } else if (frm->compo == 0x61) {
            mode = 5;
        } else {
            mode = 5;
        }
    }
    return mode;
"""
G6 = """    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else {
        int m;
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
REPL = {}
REPL["frn_m"] = B
REPL["frn_g4"] = B + [(GM, G4)]
REPL["frn_g5"] = B + [(GM, G5)]
REPL["frn_g6"] = B + [(GM, G6)]
REPL["wrn_m"] = U.REPL["wrn_m"]
SCORE = ["fn_803CFF44"]
