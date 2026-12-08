# Wave 59 (C4): fn_803CFF44 on W59c4p's udb (the up-down copy `ret = ud;`, 21 rows, gap 464): the
# same no-inline copy for the other two never-pushed neighbours: in GetTblMode the frame's mode in a
# second local copied into mode (keeps mode's node at depth 1), and in IsNeedMakeTable the kept-
# table switch on a second local copied into ret (replaces W58c4j's IsTblKept inline).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4p as P
import CRI_sfxcnv_W58c4j as J
import CRI_sfxcnv_W59c4a as A
SRC = A.SRC
for o, n in P.REPL["udb_gb"][len(P.C):]:
    pass
UDB = P.REPL["udb_gb"]
T = SRC
for o, n in UDB:
    assert T.count(o) == 1, o
    T = T.replace(o, n, 1)
GTM_B = P.GTM_BASE
assert T.count(GTM_B) == 1
def gm(decl):
    return """static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
%s    if (hn->compo == 0x51) {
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
}
""" % decl
KEPT = T[T.index("static inline int sfxcnv_IsTblKept("):]
KEPT = KEPT[:KEPT.index("/* Whether the table")]
ISN = T[T.index("/* Whether the table for `mode` has to be made again. */"):]
ISN = ISN[:ISN.index("\n}\n") + 3]
assert T.count(KEPT) == 1 and T.count(ISN) == 1
def nk(decl):
    return """/* Whether the table for `mode` has to be made again. */
static inline int sfxcnv_IsNeedMakeTable(SfxHn *hn, int mode) {
%s    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else if (hn->tbl_mode == mode) {
        keep = 1;
        switch (mode) {
        case 0:
        case 0xB:
        case 0xC:
        case 0xD:
        case 0x64:
            break;
        case 2:
            if (fn_803D1460(hn->ahn) != 1) {
                keep = 0;
            }
            break;
        case 1:
        case 4:
        case 5:
        case 0x15:
            keep = 0;
            break;
        }
        ret = keep;
    }
    return ret;
}
""" % decl
REPL = {}
G = {"gm1": "    int mode;\n    int m;\n", "gm2": "    int m;\n    int mode;\n"}
K = {"nk1": "    int ret = 1;\n    int keep;\n", "nk2": "    int keep;\n    int ret = 1;\n"}
REPL["udb"] = UDB
for g, gd in G.items():
    REPL[g] = UDB + [(GTM_B, gm(gd))]
for k, kd in K.items():
    REPL[k] = UDB + [(KEPT, ""), (ISN, nk(kd))]
    for g, gd in G.items():
        REPL[k + g] = UDB + [(KEPT, ""), (ISN, nk(kd)), (GTM_B, gm(gd))]
SCORE = ["fn_803CFF44"]
