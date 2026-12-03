SCORE = ["fn_803F1CB0"]
L0 = """    w = hn->work;
    mps = w->mps;
    n8 = n4 = 0;
    for (i = 0; i < 3; i++) {
        fn_803D4A08(mps, &st, i);
        n8 = (n8 > st.x08) ? n8 : st.x08;
        n4 = (n4 > st.x0c) ? n4 : st.x0c;
    }
    w->x08 = n8;
    w->x04 = n4;
    a = fn_803EF2A0(hn, hn->sja);"""
D0 = """    SfdMpsStm st;
    s32 n8;
    s32 n4;
    s32 i;
    s32 a;"""
REPL = {}
REPL["g1"] = [(D0, "    s32 a;"), (L0, "    SfdMpsUpdNum(hn);\n    a = fn_803EF2A0(hn, hn->sja);")]
S0 = """    fn_803D4A08(mps, &stm, 1);
    if (stm.x10 != -1) {
        hn->x928 = stm.x10;
    }"""
INL = """static inline void SfdMpsRate(SfdMpsHn *hn, void *mps) {
    SfdMpsStm stm;
    fn_803D4A08(mps, &stm, 1);
    if (stm.x10 != -1) {
        hn->x928 = stm.x10;
    }
}

void fn_803F1CB0(SfdMpsHn *hn) {"""
REPL["g2"] = REPL["g1"] + [(S0, "    SfdMpsRate(hn, mps);"), ("void fn_803F1CB0(SfdMpsHn *hn) {", INL), ("    SfdMpsSys sys;\n    SfdMpsStm stm;\n", "    SfdMpsSys sys;\n")]
