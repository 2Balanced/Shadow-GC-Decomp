# Wave 59 (C4): fn_803CFF44's r29/r31 swap. Function-scoped pragmas on the wave 58 source, and
# inline wrappers round the call results under opt_propagation off (G3's kept copy, wave 58).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
FDEF = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {"
FEND = """        fn_803D104C(hn, frm, "E4111902: sfxcnv_ChkCompoByCbFunc : compo is not support.");
        break;
    }
}
"""
INL = "/* The up-down decision is written here"
for s in (FDEF, FEND, INL):
    assert SRC.count(s) == 1, s


def prag(*ps):
    on = "".join("#pragma %s off\n" % p for p in ps)
    off = "".join("#pragma %s reset\n" % p for p in ps)
    return [(FDEF, on + FDEF), (FEND, FEND + off)]


FLIPW = """static inline int sfxcnv_IsFlip(SfxHn *hn) {
    return fn_803CFA24(hn);
}

"""
SUDW = """static inline int sfxcnv_IsSdUpDown(SfxHn *hn) {
    return fn_803D102C();
}

"""
MODEW = """static inline int sfxcnv_UpDownMode(SfxHn *hn) {
    return fn_803CFA34(hn);
}

"""
REPL = {}
REPL["base"] = []
REPL["prop"] = prag("opt_propagation")
REPL["dass"] = prag("opt_dead_assignments")
REPL["prop_flipw"] = prag("opt_propagation") + [(INL, FLIPW + INL), ("if (fn_803CFA24(hn) == 1)", "if (sfxcnv_IsFlip(hn) == 1)")]
REPL["prop_modew"] = prag("opt_propagation") + [(INL, MODEW + INL), ("switch (fn_803CFA34(hn))", "switch (sfxcnv_UpDownMode(hn))")]
REPL["prop_102cw"] = prag("opt_propagation") + [(INL, SUDW + INL), ("if (fn_803D102C() == 1)", "if (sfxcnv_IsSdUpDown(hn) == 1)")]
REPL["flipw"] = [(INL, FLIPW + INL), ("if (fn_803CFA24(hn) == 1)", "if (sfxcnv_IsFlip(hn) == 1)")]
SCORE = ["fn_803CFF44"]
