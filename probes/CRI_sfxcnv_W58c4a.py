# Wave 58 (C4): fn_803CFF44 (hn and dst trade r31/r29). CRI's Sint32 is signed long, and GC/2.7
# treats long values differently from int ones (it does not fold a comparison of longs: axrna's pan
# clamp, this file's table loops). Variants: the call results, inline results, locals and inline
# parameters as long, to see whether long values add the kept (coalesced) copies the parameters
# need as neighbours (wave 57's colsim: about five more on hn and frm).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
H = {
    "1024": ("int fn_803D1024(SfxFrm *frm, const char *tag);", "long fn_803D1024(SfxFrm *frm, const char *tag);"),
    "102C": ("int fn_803D102C(void);", "long fn_803D102C(void);"),
    "103C": ("int fn_803D103C(void);", "long fn_803D103C(void);"),
    "1460": ("int fn_803D1460(SfxAHn *hn);", "long fn_803D1460(SfxAHn *hn);"),
}
S = {
    "8DC": ("int fn_803CF8DC(char *header, int size);", "long fn_803CF8DC(char *header, int size);"),
    "A24": ("int fn_803CFA24(SfxHn *hn) {", "long fn_803CFA24(SfxHn *hn) {"),
    "A2C": ("int fn_803CFA2C(SfxHn *hn) {", "long fn_803CFA2C(SfxHn *hn) {"),
    "A34": ("int fn_803CFA34(SfxHn *hn) {", "long fn_803CFA34(SfxHn *hn) {"),
    "updown": ("static inline int sfxcnv_IsUpDown(SfxHn *hn, SfxFrm *frm) {\n    int ret;",
               "static inline long sfxcnv_IsUpDown(SfxHn *hn, SfxFrm *frm) {\n    long ret;"),
    "need": ("static inline int sfxcnv_IsNeedMakeTable(SfxHn *hn, int mode) {\n    int ret = 1;",
             "static inline long sfxcnv_IsNeedMakeTable(SfxHn *hn, long mode) {\n    long ret = 1;"),
    "modep": ("static inline void sfxcnv_MakeTable(SfxHn *hn, SfxFrm *frm, int mode) {",
              "static inline void sfxcnv_MakeTable(SfxHn *hn, SfxFrm *frm, long mode) {"),
    "upd": ("static inline void sfxcnv_UpdateTable(SfxHn *hn, SfxFrm *frm, int mode) {",
            "static inline void sfxcnv_UpdateTable(SfxHn *hn, SfxFrm *frm, long mode) {"),
    "usetbl": ("CftBuf *dst, int use_tbl) {", "CftBuf *dst, long use_tbl) {"),
    "loc": ("    int mode;\n    int compo = hn->compo;", "    long mode;\n    long compo = hn->compo;"),
}
for k, (o, n) in list(H.items()):
    pass
for k, (o, n) in S.items():
    assert SRC.count(o) == 1, k
REPL = {}
HDR = {}
for k, (o, n) in S.items():
    REPL["s_" + k] = [(o, n)]
REPL["s_all"] = [S[k] for k in S]
REPL["s_calls"] = [S[k] for k in ("8DC", "A24", "A2C", "A34")]
for k, (o, n) in H.items():
    HDR["h_" + k] = {"CRI/c3.h": [(o, n)]}
HDR["h_all"] = {"CRI/c3.h": [H[k] for k in H]}
REPL["hs_all"] = REPL["s_all"]
HDR["hs_all"] = HDR["h_all"]
REPL["hs_calls"] = REPL["s_calls"]
HDR["hs_calls"] = HDR["h_all"]
SCORE = ["fn_803CFF44"]
