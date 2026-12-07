SCORE = ["fn_803F2BB8"]
H = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {\n"
DS = "    s32 sjin;\n"
TOP = """    w = hn->work;
    sjin = hn->sjin;
    mps = w->mps;
    if (len >= 4) {
        code = fn_803D4874(buf);
        if (code == 0x80000) {
            if (hn->x1f94 < 0) {
                hn->x1f94 = fn_803EF478(hn, sjin) + 4;
            }
            w->x3c = 1;
        } else if (code != 0) {
            w->x3c = 0;
        }
    }
"""
INL_A = """static inline void SfdMpsTopCode(SfdMpsHn *hn, SfdMpsWork *w, u8 *buf, s32 len, s32 *code) {
    s32 sjin;
    sjin = hn->sjin;
    if (len >= 4) {
        *code = fn_803D4874(buf);
        if (*code == 0x80000) {
            if (hn->x1f94 < 0) {
                hn->x1f94 = fn_803EF478(hn, sjin) + 4;
            }
            w->x3c = 1;
        } else if (*code != 0) {
            w->x3c = 0;
        }
    }
}

"""
TOP_A = """    w = hn->work;
    mps = w->mps;
    SfdMpsTopCode(hn, w, buf, len, &code);
"""
TOP_A2 = """    w = hn->work;
    SfdMpsTopCode(hn, w, buf, len, &code);
    mps = w->mps;
"""
INL_B = """static inline s32 SfdMpsSjin(SfdMpsHn *hn) {
    s32 s;
    s = hn->sjin;
    return s;
}

"""
REPL = {"base": []}
REPL["a"] = [(H, INL_A + H), (DS, ""), (TOP, TOP_A)]
REPL["a2"] = [(H, INL_A + H), (DS, ""), (TOP, TOP_A2)]
REPL["b"] = [(H, INL_B + H), ("    sjin = hn->sjin;\n", "    sjin = SfdMpsSjin(hn);\n")]
INL_C = INL_A.replace("s32 *code) {\n    s32 sjin;\n    sjin = hn->sjin;\n", "s32 *code, s32 sjin) {\n")
REPL["c"] = [(H, INL_C + H), (TOP, TOP_A.replace("&code);", "&code, sjin);").replace("    mps = w->mps;\n", "    sjin = hn->sjin;\n    mps = w->mps;\n"))]
