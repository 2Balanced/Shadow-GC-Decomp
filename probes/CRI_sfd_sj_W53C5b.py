SCORE = ["fn_803EF168"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("s32 fn_803EF168(SfdSjHn *hn, s32 i) {")
_e = OLD.index("\n}\n", _s) + 3
FOLD = OLD[_s:_e]
REPL = {"base": []}
REPL["a"] = [(FOLD, FOLD.replace("    n2 = n1 = 0;\n", "    n1 = 0;\n    n2 = n1;\n"))]
REPL["b"] = [(FOLD, FOLD.replace("    n2 = n1 = 0;\n", "    n1 = n2 = 0;\n"))]
INL = """static inline s32 SfdSjSum(SfdSj *sj, s32 used) {
    SfdChunk c2;
    SfdChunk c1;
    s32 n1;
    s32 n2;
    n2 = n1 = 0;
    if (used != 0 && sj != NULL) {
        SfdSjGetAll(sj, 1, &c1, &c2);
        n1 = c1.len;
        n2 = c2.len;
    }
    return n1 + n2;
}

s32 fn_803EF168(SfdSjHn *hn, s32 i) {
    return SfdSjSum(hn->ent[i].io.u.s.cprm.sj, hn->ent[i].used);
}
"""
REPL["c"] = [(FOLD, INL)]
REPL["d"] = [(FOLD, INL.replace("    n2 = n1 = 0;\n", "    n1 = 0;\n    n2 = n1;\n"))]
REPL["e"] = [(FOLD, FOLD.replace("    s32 n1;\n    s32 n2;\n    n2 = n1 = 0;\n", "    s32 n1 = 0;\n    s32 n2 = n1;\n"))]
D = REPL["d"][0][1]
REPL["f"] = [(FOLD, D.replace("    SfdChunk c2;\n    SfdChunk c1;\n", "    SfdChunk c1;\n    SfdChunk c2;\n"))]
INL2 = """static inline s32 SfdSjSum(SfdSjHn *hn, s32 i) {
    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;
    SfdChunk c1;
    SfdChunk c2;
    s32 n1;
    s32 n2;
    n1 = 0;
    n2 = n1;
    if (hn->ent[i].used != 0 && sj != NULL) {
        SfdSjGetAll(sj, 1, &c1, &c2);
        n1 = c1.len;
        n2 = c2.len;
    }
    return n1 + n2;
}

s32 fn_803EF168(SfdSjHn *hn, s32 i) {
    return SfdSjSum(hn, i);
}
"""
REPL["g"] = [(FOLD, INL2)]
REPL["h"] = [(FOLD, INL2.replace("    SfdChunk c1;\n    SfdChunk c2;\n", "    SfdChunk c2;\n    SfdChunk c1;\n"))]
REPL["i"] = [(FOLD, INL2.replace("    s32 n1;\n    s32 n2;\n", "    s32 n2;\n    s32 n1;\n"))]
REPL["j"] = [(FOLD, D.replace("    SfdChunk c2;\n    SfdChunk c1;\n", "    SfdChunk c1;\n    SfdChunk c2;\n").replace("    s32 n1;\n    s32 n2;\n", "    s32 n2;\n    s32 n1;\n"))]
