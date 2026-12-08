# Wave 59 (C4): fn_803CFF44. The up-down copy without an inline: the switch assigns a second local
# (ud) and the else branch copies it into ret (`ret = ud;`): ret has two definitions, so the copy
# survives and is coalesced into ud (an H neighbour of hn and dst after frm's last use), at the
# price of a declared local instead of an inline (W59c4h's u2: +21 @N).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
import CRI_sfxcnv_W59c4a as A
SRC = I.SRC
C = I.C
UDM = SRC[SRC.index("static inline int sfxcnv_UpDownOfMode("):]
UDM = UDM[:UDM.index("\n}\n") + 4]
UDC = """    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        ret = sfxcnv_UpDownOfMode(hn, frm);
    }
"""
DECL = "    CftPrm prm;\n    int ret;\n"
for s in (UDM, UDC, DECL):
    assert SRC.count(s) == 1, s
UDV = """    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        switch (fn_803CFA34(hn)) {
        case -1:
            ud = 0;
            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                ud = 1;
            }
            break;
        case 0:
            ud = 0;
            break;
        case 1:
            ud = 1;
            break;
        default:
            ud = 0;
            break;
        }
        ret = ud;
    }
"""
GFM = SRC[SRC.index("static inline int sfxcnv_GetFrmTblMode("):]
GFM = GFM[:GFM.index("\n}\n") + 4]
GTM = SRC[SRC.index("static inline int sfxcnv_GetTblMode("):]
GTM = GTM[:GTM.index("\n}\n") + 3]
GTM_BASE = A.SRC[A.SRC.index("static inline int sfxcnv_GetTblMode("):]
GTM_BASE = GTM_BASE[:GTM_BASE.index("\n}\n") + 3]
GTM_RET = """static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
    if (hn->compo == 0x51) {
        return 4;
    }
    if (hn->compo == 0x61) {
        return 5;
    }
    if (frm->compo == 0x51) {
        return 4;
    }
    if (frm->compo == 0x61) {
        return 5;
    }
    return 5;
}
"""
REPL = {}
for d1, d2 in (("a", "    CftPrm prm;\n    int ret;\n    int ud;\n"), ("b", "    CftPrm prm;\n    int ud;\n    int ret;\n"),
               ("c", "    CftPrm prm;\n    int ret;\n    int ud;\n".replace("    CftPrm prm;\n", "    int ud;\n    CftPrm prm;\n"))):
    U = C + [(UDM, ""), (UDC, UDV), (DECL, d2)]
    REPL["ud%s_ch" % d1] = U
    REPL["ud%s_gb" % d1] = U + [(GFM, ""), (GTM, GTM_BASE)]
    REPL["ud%s_gr" % d1] = U + [(GFM, ""), (GTM, GTM_RET)]
SCORE = ["fn_803CFF44"]
