# Wave 58 (C4): fn_803CFF44's other three registers (mode r27, the 0x31 and 0x41 table checks'
# results r27/r26). An expanded inline's locals are numbered by inlining depth (each depth's in
# source order, all above the next depth's), and retail's colours want the up-down results above
# mode above the table checks' results: the up-down decision written in ExecCnvByCbFunc itself
# (depth 1), mode the local of an inline for the 0x41/0x51/0x61 case (depth 1, after 0x31's),
# the table check at depth 2.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
UDA = SRC.index("/* Whether the picture is converted upside down. */\n")
UDE = SRC.index("static inline void sfxcnv_ExecCnvByCbFunc(")
UD = SRC[UDA:UDE]
EXE = SRC.index("/* Whether the table for `mode` has to be made again. */")
EX = SRC[UDE:EXE]
assert "    if (sfxcnv_IsUpDown(hn, frm) == 1) {\n" in EX
EX_FLAT = EX.replace("    CftPrm prm;\n", "    CftPrm prm;\n    int ret;\n", 1).replace(
    "    if (sfxcnv_IsUpDown(hn, frm) == 1) {\n", """    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        switch (fn_803CFA34(hn)) {
        case -1:
            ret = 0;
            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                ret = 1;
            }
            break;
        case 0:
            ret = 0;
            break;
        case 1:
            ret = 1;
            break;
        default:
            ret = 0;
            break;
        }
    }
    if (ret == 1) {
""")
C41 = """    case 0x41:
    case 0x51:
    case 0x61:
        if (hn->compo == 0x51) {
            mode = 4;
        } else if (hn->compo == 0x61) {
            mode = 5;
        } else if (frm->compo == 0x51) {
            mode = 4;
        } else if (frm->compo == 0x61) {
            mode = 5;
        } else {
            mode = 5;
        }
        sfxcnv_UpdateTable(hn, frm, mode);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
"""
assert SRC.count(C41) == 1
C41_INL = """    case 0x41:
    case 0x51:
    case 0x61:
        sfxcnv_ExecCnvTbl(hn, frm, dst);
        break;
"""
INL = """static inline void sfxcnv_ExecCnvTbl(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    sfxcnv_UpdateTable(hn, frm, mode);
    sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
}

void fn_803CFF44("""
FDEF = "void fn_803CFF44("
MDECL = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n"
assert SRC.count(MDECL) == 1
REPL = {
    "flat": [(EX, EX_FLAT)],
    "inl41": [(C41, C41_INL), (MDECL, MDECL.replace("    int mode;\n", "")), (FDEF, INL)],
    "both": [(EX, EX_FLAT), (C41, C41_INL), (MDECL, MDECL.replace("    int mode;\n", "")), (FDEF, INL)],
}
SCORE = ["fn_803CFF44"]
GET = """static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;
}

void fn_803CFF44("""
C41_GET = """    case 0x41:
    case 0x51:
    case 0x61:
        mode = sfxcnv_GetTblMode(hn, frm);
        sfxcnv_UpdateTable(hn, frm, mode);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
"""
UPD = INL.replace("static inline void sfxcnv_ExecCnvTbl(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {",
                  "static inline void sfxcnv_UpdateTblMode(SfxHn *hn, SfxFrm *frm) {").replace(
                  "    sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);\n}", "}")
C41_UPD = """    case 0x41:
    case 0x51:
    case 0x61:
        sfxcnv_UpdateTblMode(hn, frm);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
"""
NOM = (MDECL, MDECL.replace("    int mode;\n", ""))
REPL["get"] = [(EX, EX_FLAT), (C41, C41_GET), (FDEF, GET)]
REPL["upd"] = [(EX, EX_FLAT), (C41, C41_UPD), NOM, (FDEF, UPD)]
REPL["both_big"] = [(EX, EX_FLAT), (C41, C41_INL), NOM, (FDEF, "#pragma inline_max_size(4096)\n" + INL)]
REPL["upd_big"] = [(EX, EX_FLAT), (C41, C41_UPD), NOM, (FDEF, "#pragma inline_max_size(4096)\n" + UPD)]
