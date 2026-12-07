SCORE = ["fn_803FBE08"]
OLD = """            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);
            v = t >= 0 ? t : -1;"""
HEADP = "/* Fills in the rate defaults of the timing object from the streams once they are known. */"
REPL = {"base": []}
INL1 = """static inline s32 PtsStmF20b(SfdStm *stm, SfdHn *hn) {
    stm = (SfdStm *)stm;
    return ((s32 (*)[17])stm)[hn->pts[stm[0].f_14].f_38][8];
}

"""
INL2 = """static inline s32 PtsStmF20b(SfdStm *stm, SfdHn *hn) {
    stm = (SfdStm *)stm;
    return ((s32 (*)[17])stm)[hn->pts[stm->f_14].f_38][8];
}

"""
INL3 = """static inline s32 PtsStmF20b(SfdStm *stm, SfdHn *hn) {
    s32 i;
    stm = (SfdStm *)stm;
    i = hn->pts[stm->f_14].f_38;
    return ((s32 (*)[17])stm)[i][8];
}

"""
for n, inl in (("i1", INL1), ("i2", INL2), ("i3", INL3)):
    REPL[n] = [(HEADP, inl + HEADP), (OLD, """            t = PtsStmF20b(hn->stm, hn);
            v = t >= 0 ? t : -1;""")]
    REPL[n + "v"] = [(HEADP, inl + HEADP), (OLD, """            v = -1;
            t = PtsStmF20b(hn->stm, hn);
            if (t >= 0) {
                v = t;
            }""")]
REPL["loc"] = [(OLD, """            {
                SfdStm *stm = hn->stm;
                t = ((s32 (*)[17])stm)[hn->pts[stm->f_14].f_38][8];
            }
            v = t >= 0 ? t : -1;""")]
