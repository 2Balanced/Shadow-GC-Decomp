# wave 59 C2: fn_803F3CF4 on the int-counter pair loop: the ChkPrm address and the frame loop's step order.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2g import OLD, H, LI, V
SCORE = ["fn_803F3CF4", "fn_803F3BA0", "fn_803F87EC"]
BASE = [(H, LI), (OLD, V["for1"])]
CK0 = """static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {
    s32 i;
    if (prm->nbuf <= 0 || prm->nbuf > 16) {
        return -1;
    }
    if (prm->x10 == NULL || prm->x20 == NULL) {
        if (lbl_805CB638[0] == NULL) {
            return -1;
        }
        if (lbl_805CB638[1] == NULL) {
            return -1;
        }
        for (i = 0; i < prm->nbuf; i++) {
            if (lbl_805CB5F8[i] == NULL) {
"""
CK1 = """static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm, void **wk, void **bufs) {
    s32 i;
    if (prm->nbuf <= 0 || prm->nbuf > 16) {
        return -1;
    }
    if (prm->x10 == NULL || prm->x20 == NULL) {
        if (wk[0] == NULL) {
            return -1;
        }
        if (wk[1] == NULL) {
            return -1;
        }
        for (i = 0; i < prm->nbuf; i++) {
            if (bufs[i] == NULL) {
"""
CALL0 = "    if (SfdMpvChkPrm(&lbl_805CB640) != 0) {"
CALL1 = "    if (SfdMpvChkPrm(&lbl_805CB640, lbl_805CB638, lbl_805CB5F8) != 0) {"
CK2 = CK0.replace("    s32 i;\n", "    s32 i;\n    void **wk;\n").replace("        if (lbl_805CB638[0] == NULL) {", "        wk = lbl_805CB638;\n        if (wk[0] == NULL) {").replace("lbl_805CB638[1]", "wk[1]")
CK3 = CK0.replace("    s32 i;\n", "    s32 i;\n    void **wk = lbl_805CB638;\n").replace("lbl_805CB638[0]", "wk[0]").replace("lbl_805CB638[1]", "wk[1]")
IF0 = """    for (i = 0; i < 16; i++) {
        SfdMpvFrmInit(&fr[i], &buf[i]);
    }
}

s32 fn_803F3CF4("""
IFS = {
 "fr": "    for (i = 0; i < 16; i++, fr++) {\n        SfdMpvFrmInit(fr, &buf[i]);\n    }\n}\n\ns32 fn_803F3CF4(",
 "frb": "    for (i = 0; i < 16; i++, fr++, buf++) {\n        SfdMpvFrmInit(fr, buf);\n    }\n}\n\ns32 fn_803F3CF4(",
 "bfr": "    for (i = 0; i < 16; i++, buf++, fr++) {\n        SfdMpvFrmInit(fr, buf);\n    }\n}\n\ns32 fn_803F3CF4(",
 "wh": "    i = 0;\n    while (i < 16) {\n        SfdMpvFrmInit(&fr[i], &buf[i]);\n        i++;\n    }\n}\n\ns32 fn_803F3CF4(",
 "ifr": "    for (i = 0; i < 16; i++) {\n        SfdMpvFrmInit(fr, &buf[i]);\n        fr++;\n    }\n}\n\ns32 fn_803F3CF4(",
}
CKS = {"ck0": [], "ck1": [(CK0, CK1), (CALL0, CALL1)], "ck2": [(CK0, CK2)], "ck3": [(CK0, CK3)]}
REPL = {}
for ck, cr in CKS.items():
    REPL[ck] = BASE + cr
    for k, v in IFS.items():
        REPL[ck + "_" + k] = BASE + cr + [(IF0, v)]
