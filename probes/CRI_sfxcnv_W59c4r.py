# Wave 59 (C4): fn_803CFF44 matches with W59c4q's nk1gm1 (0 rows, gap 458 before "COMPO";
# retail 466, the wave 58 source 465). Code-identical spellings that add numbers, to reach 466.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4q as Q
import CRI_sfxcnv_W59c4a as A
B = Q.REPL["nk1gm1"]
T = A.SRC
for o, n in B:
    assert T.count(o) == 1, o
    T = T.replace(o, n, 1)
SRC = T
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return B + list(pairs)
WH = """        i = 0;
        while (i <= 15) {
            tbl[i] = 0;
            i++;
        }
        i = 16;
        while (i <= 235) {
            tbl[i] = (i - 16) * 1.164f;
            i++;
        }
        i = 236;
        while (i <= 255) {
            tbl[i] = 0xFF;
            i++;
        }
"""
FOR = """        for (i = 0; i <= 15; i++) {
            tbl[i] = 0;
        }
        for (i = 16; i <= 235; i++) {
            tbl[i] = (i - 16) * 1.164f;
        }
        for (i = 236; i <= 255; i++) {
            tbl[i] = 0xFF;
        }
"""
TBLQ = "    prm.tbl = use_tbl ? hn->tbl0 : 0;\n"
TBLIF = """    if (use_tbl) {
        prm.tbl = hn->tbl0;
    } else {
        prm.tbl = 0;
    }
"""
AND = """            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                ud = 1;
            }
"""
NEST = """            if (frm->sud != 0) {
                if (fn_803CF8DC(frm->sud, frm->sud_size) == 1) {
                    if (fn_803CFA2C(hn) == 0) {
                        ud = 1;
                    }
                }
            }
"""
NEST1 = """            if (frm->sud != 0) {
                if (fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                    ud = 1;
                }
            }
"""
REPL = {}
REPL["nk1gm1"] = B
REPL["for"] = v((WH, FOR))
REPL["nest"] = v((AND, NEST))
REPL["nest1"] = v((AND, NEST1))
REPL["for_nest"] = v((WH, FOR), (AND, NEST))
REPL["for_nest1"] = v((WH, FOR), (AND, NEST1))
REPL["tblif"] = v((TBLQ, TBLIF))
SCORE = ["fn_803CFF44"]
