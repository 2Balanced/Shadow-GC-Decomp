SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}"""
REPL = {}
REPL["m1"] = [(F0, """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    s32 *c2;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    c2 = cfg = &hn->f_3554;
    TimeInfoUpdate(hn, hn->tinfo, c2);
}""")]
REPL["m2"] = [(F0, """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    s32 *c2;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, c2 = cfg = &hn->f_3554);
}""")]
REPL["m3"] = [(F0, """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, cfg = &hn->f_3554);
}""")]
REPL["m4"] = [("static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;", "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg0) {\n    s32 *cfg;\n    s32 chg;"), ("    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;", "    cfg = cfg0;\n    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;")]
REPL["m5"] = [("static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;", "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg0) {\n    s32 *cfg;\n    s32 *c2;\n    s32 chg;"), ("    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;", "    c2 = cfg = cfg0;\n    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;")]
REPL["n1"] = [(F0, F0.replace("&hn->f_3554", "(s32 *)((u32)hn + 0x3554)"))]
REPL["n2"] = [(F0, F0.replace("&hn->f_3554", "(s32 *)((u8 *)hn + 0x3554)"))]
REPL["n3"] = [(F0, F0.replace("&hn->f_3554", "hn->f_3554 + 0"))]
