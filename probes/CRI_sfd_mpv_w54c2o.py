SCORE = ["fn_803F4084", "fn_803F83FC"]
C = "SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);"
XT = """static inline u8 *SfdMpvPtrId(u8 *x) {
    return x;
}

static inline u8 *SfdMpvPtrId2(u8 *x) {
    u8 *r = x;
    return r;
}

s32 fn_803F4084(SfdMpvHn *hn) {"""
F = "s32 fn_803F4084(SfdMpvHn *hn) {"
REPL = {
 "a": [(F, XT), (C, "SfdMpvSetBuf(hn, SfdMpvPtrId(lbl_805CB5F4), lbl_805CB5F0, lbl_805CB5EC);")],
 "b": [(F, XT), (C, "SfdMpvSetBuf(hn, SfdMpvPtrId2(lbl_805CB5F4), lbl_805CB5F0, lbl_805CB5EC);")],
 "c": [(F, XT), (C, "SfdMpvSetBuf(hn, lbl_805CB5F4, SfdMpvResult(lbl_805CB5F0), lbl_805CB5EC);")],
 "d": [(F, XT), (C, "SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, SfdMpvResult(lbl_805CB5EC));")],
 "e": [(F, XT), (C, "SfdMpvSetBuf(hn, SfdMpvPtrId(lbl_805CB5F4), SfdMpvResult(lbl_805CB5F0), SfdMpvResult(lbl_805CB5EC));")],
 "f": [(F, XT), ("    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBuf", "    if (SfdMpvResult(fn_803F9BE0()) != 0) {\n        SfdMpvSetBuf")],
}
