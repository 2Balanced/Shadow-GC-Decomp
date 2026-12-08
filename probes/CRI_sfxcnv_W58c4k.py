# Wave 58 (C4): W58c4h's 'swi' and W58c4j's 'isn_b' make the up-down result's surviving node the
# inline's (a deeper inlining depth, numbered below the 0x41 case's table mode), which moves the
# results from r28 to r27. Here the table mode moved a depth down as well (the 0x41 case an inline
# of its own whose mode comes from GetTblMode).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4h as H
import CRI_sfxcnv_W58c4j as J
SRC = H.SRC
C41 = """    case 0x41:
    case 0x51:
    case 0x61:
        mode = sfxcnv_GetTblMode(hn, frm);
        sfxcnv_UpdateTable(hn, frm, mode);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
"""
MDECL = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n"
FDEF = "void fn_803CFF44("
for s in (C41, MDECL):
    assert SRC.count(s) == 1
TBL = """static inline void sfxcnv_ExecCnvTbl(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    int mode = sfxcnv_GetTblMode(hn, frm);
    sfxcnv_UpdateTable(hn, frm, mode);
    sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
}

"""
TBL2 = """static inline void sfxcnv_ExecCnvTbl(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    sfxcnv_UpdateTable(hn, frm, sfxcnv_GetTblMode(hn, frm));
    sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
}

"""
def inl(t):
    return [(C41, "    case 0x41:\n    case 0x51:\n    case 0x61:\n        sfxcnv_ExecCnvTbl(hn, frm, dst);\n        break;\n"),
            (MDECL, MDECL.replace("    int mode;\n", "")), (FDEF, t + FDEF)]
REPL = {}
REPL["swi_t"] = H.REPL["swi"] + inl(TBL)
REPL["swi_t2"] = H.REPL["swi"] + inl(TBL2)
REPL["isnb_t"] = J.REPL["isn_b"] + inl(TBL)
REPL["isnb_t2"] = J.REPL["isn_b"] + inl(TBL2)
SCORE = ["fn_803CFF44"]
BIG = "#pragma inline_max_size(4096)\n"
REPL["swi_tb"] = H.REPL["swi"] + inl(BIG + TBL)
REPL["isnb_tb"] = J.REPL["isn_b"] + inl(BIG + TBL)
REPL["base_tb"] = inl(BIG + TBL)
