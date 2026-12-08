# Wave 59 (C4): fn_803CFF44 @N accounting on c4 (measurement): what an inline argument, an inline's
# result and an unused inline cost.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4i as I
SRC = I.SRC
C = I.C
def v(*pairs):
    for o, n in pairs:
        assert SRC.count(o) == 1, o
    return C + list(pairs)
FDEF = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {"
REPL = {}
REPL["c4"] = C
REPL["arg3"] = v(("static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm) {", "static inline int sfxcnv_UpDownOfMode(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {"),
                 ("ret = sfxcnv_UpDownOfMode(hn, frm);", "ret = sfxcnv_UpDownOfMode(hn, frm, dst);"))
REPL["unused_def"] = v((FDEF, "static inline int sfxcnv_Unused(SfxHn *hn) {\n    return hn->compo;\n}\n\n" + FDEF))
REPL["nop6"] = v((FDEF, "static inline void sfxcnv_Nop(void) {\n}\n\n" + FDEF),
                 ("    if (hn->cnv_func != 0) {\n        hn->cnv_func(&src, dst, &prm);", "    sfxcnv_Nop();\n    if (hn->cnv_func != 0) {\n        hn->cnv_func(&src, dst, &prm);"))
REPL["nop1"] = v((FDEF, "static inline void sfxcnv_Nop(void) {\n}\n\n" + FDEF),
                 ("        hn->compo = fn_803D1024(frm, \"COMPO\");\n    }\n", "        hn->compo = fn_803D1024(frm, \"COMPO\");\n    }\n    sfxcnv_Nop();\n"))
SCORE = ["fn_803CFF44"]
