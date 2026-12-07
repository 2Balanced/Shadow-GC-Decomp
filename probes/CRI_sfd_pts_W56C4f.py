SCORE = ["fn_803FBE08"]
OLD = """            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            v = t >= 0 ? t : -1;
            if (v != -1) {"""
FN = "void fn_803FBE08(SfdHn *hn) {"
FNEND = """    TimeInfoUpdate(hn);
}"""
HEADP = "/* Fills in the rate defaults of the timing object from the streams once they are known. */"
INL = """static inline s32 PtsStmRate(SfdStm *stm, s32 i) {
    s32 v;
    s32 t;

    stm = (SfdStm *)stm;
    v = -1;
    t = ((s32 (*)[17])stm)[i][8];
    if (t >= 0) {
        v = t;
    }
    return v;
}

"""
REPL = {"base": []}
for mode in ("off", "once"):
    REPL["s" + mode] = [(FN, "#pragma scheduling %s\n" % mode + FN), (FNEND, FNEND + "\n#pragma scheduling reset")]
    REPL["s%s_inl" % mode] = REPL["s" + mode] + [(HEADP, INL + HEADP),
        (OLD, """            v = PtsStmRate(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            if (v != -1) {""")]
REPL["inl"] = [(HEADP, INL + HEADP),
        (OLD, """            v = PtsStmRate(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            if (v != -1) {""")]
