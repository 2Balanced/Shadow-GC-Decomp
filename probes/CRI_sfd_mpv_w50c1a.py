SCORE = ["fn_803F5AA8"]
A = """            v = tbl[j].a;
            if (v != -1) {
                tbl[k].b = v + tbl[j].b;"""
B = """            if (tbl[j].a != -1) {
                tbl[k].b = tbl[j].a + tbl[j].b;"""
D0 = """void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {
    s32 b;
    s32 a;
    SfdMpvFrm *fr;
    SfdMpvTcRef *e;
"""
REPL = {}
REPL["e_first"] = [(A, B), (D0, """void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {
    SfdMpvTcRef *e;
    s32 b;
    s32 a;
    SfdMpvFrm *fr;
""")]
REPL["e_last"] = [(A, B), (D0, """void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {
    s32 b;
    s32 a;
    SfdMpvFrm *fr;
"""), ("    SfdMpvTcRef *tbl = hn->tm.tbl;\n", "    SfdMpvTcRef *tbl = hn->tm.tbl;\n    SfdMpvTcRef *e;\n")]
REPL["e_after_fr"] = [(A, B), ("    SfdMpvFrm *fr;\n    SfdMpvTcRef *e;\n", "    SfdMpvTcRef *e;\n    SfdMpvFrm *fr;\n")]
REPL["e_blk"] = [(A, B), (D0, """void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {
    s32 b;
    s32 a;
    SfdMpvFrm *fr;
    SfdMpvTcRef *e;
    SfdMpvTcRef *e0;
"""), ("    e = &tbl[k];\n    e->a = hn->tm.tcv.x1c;\n", "    e0 = &tbl[k];\n    e0->a = hn->tm.tcv.x1c;\n"), ("    if (pic->x18 == 3 && e->a != 0) {", "    if (pic->x18 == 3 && e0->a != 0) {"), ("    if (reset != 0) {\n        e->b = 0;", "    if (reset != 0) {\n        e0->b = 0;")]
R_TK = [(A, B), ("    e = &tbl[k];\n    e->a = hn->tm.tcv.x1c;\n", "    tbl[k].a = hn->tm.tcv.x1c;\n"),
        ("    if (reset != 0) {\n        e->b = 0;", "    if (reset != 0) {\n        tbl[k].b = 0;"),
        ("    if (pic->x18 == 3 && e->a != 0) {\n        v = e->a + tbl[k].b;", "    if (pic->x18 == 3 && tbl[k].a != 0) {\n        v = tbl[k].a + tbl[k].b;")]
REPL["tk"] = R_TK
REPL["tk_el"] = R_TK + REPL["e_last"][1:]
REPL["tk_ef"] = R_TK + REPL["e_first"][1:]
REPL["inl"] = [(A, B), ("void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {\n", "static inline SfdMpvTcRef *SfdMpvTcAt(SfdMpvTcRef *tbl, s32 k) {\n    return &tbl[k];\n}\n\nvoid fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {\n"), ("    e = &tbl[k];\n", "    e = SfdMpvTcAt(tbl, k);\n")]
