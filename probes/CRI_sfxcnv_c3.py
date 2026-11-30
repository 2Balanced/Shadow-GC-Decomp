def swap(name, sig_old, sig_new, macro):
    return [("static inline %s {" % sig_old, "static inline %s;\n#define %s\nstatic inline %s {" % (sig_new, macro, sig_new))]
REPL = {
 "iud": swap("sfxcnv_IsUpDown", "int sfxcnv_IsUpDown(SfxHn *hn, SfxFrm *frm)", "int sfxcnv_IsUpDownX(SfxFrm *frm, SfxHn *hn)", "sfxcnv_IsUpDown(h, f) sfxcnv_IsUpDownX(f, h)"),
 "ut": swap("sfxcnv_UpdateTable", "void sfxcnv_UpdateTable(SfxHn *hn, SfxFrm *frm, int mode)", "void sfxcnv_UpdateTableX(int mode, SfxFrm *frm, SfxHn *hn)", "sfxcnv_UpdateTable(h, f, m) sfxcnv_UpdateTableX(m, f, h)"),
 "mt": swap("sfxcnv_MakeTable", "void sfxcnv_MakeTable(SfxHn *hn, SfxFrm *frm, int mode)", "void sfxcnv_MakeTableX(int mode, SfxFrm *frm, SfxHn *hn)", "sfxcnv_MakeTable(h, f, m) sfxcnv_MakeTableX(m, f, h)"),
 "inm": swap("sfxcnv_IsNeedMakeTable", "int sfxcnv_IsNeedMakeTable(SfxHn *hn, int mode)", "int sfxcnv_IsNeedMakeTableX(int mode, SfxHn *hn)", "sfxcnv_IsNeedMakeTable(h, m) sfxcnv_IsNeedMakeTableX(m, h)"),
}
REPL["all"] = REPL["iud"] + REPL["ut"] + REPL["mt"] + REPL["inm"]
SCORE = ["fn_803CFF44"]
