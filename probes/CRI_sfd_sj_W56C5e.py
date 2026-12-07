"""fn_803EF790 written out under optimization_level 1 (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
FN = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
assert FN in OLD
def L1(body):
    return [(FN, "#pragma optimization_level 1\n" + body + "#pragma optimization_level 4\n")]
A = """s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {
    s32 err = 0;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io = &h->ent[0].io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdChunk ck1;
    SfdChunk ck2;
    s32 rest;
    s32 c;
    if (n == 0) {
        return err;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck2);
    sj->vt->putchunk(sj, 1, &ck2);
    if (ck2.len < n) {
        rest = n - ck2.len;
        sj->vt->getchunk(sj, 0, rest, &ck1);
        sj->vt->putchunk(sj, 1, &ck1);
        if (ck1.len < rest) {
            err = fn_803F1478(hn, 0xFF00040B);
        }
    }
    c = io->cnt0;
    if (c >= 0) {
        io->cnt0 = c + n;
    }
    hn->x44 = 1;
    return err;
}
"""
REPL = {"base": [], "inl": L1(FN), "A": L1(A)}
REPL["B"] = L1(A.replace("""    if (ck2.len < n) {
        rest = n - ck2.len;""", """    rest = ck2.len;
    if (rest < n) {
        rest = n - rest;"""))
REPL = {"base": []}
INL = """static inline s32 SfdSjPutN2(SfdSjHn *hn, s32 i, s32 n) {
    s32 err = 0;
    s32 len = n;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io = &h->ent[0].io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdChunk ck2;
    SfdChunk ck1;
    s32 rest;
    s32 c;
    if (len == 0) {
        return err;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck2);
    sj->vt->putchunk(sj, 1, &ck2);
    if (ck2.len < len) {
        rest = len - ck2.len;
        sj->vt->getchunk(sj, 0, rest, &ck1);
        sj->vt->putchunk(sj, 1, &ck1);
        if (ck1.len < rest) {
            err = fn_803F1478(hn, 0xFF00040B);
        }
    }
    c = io->cnt0;
    if (c >= 0) {
        io->cnt0 = c + len;
    }
    hn->x44 = 1;
    return err;
}

"""
F2 = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN2(hn, i, n);\n}\n"
REPL["i1"] = [(FN, INL + "#pragma optimization_level 1\n" + F2 + "#pragma optimization_level 4\n")]
REPL["i2"] = [(FN, INL.replace("    if (ck2.len < len) {\n        rest = len - ck2.len;", "    rest = ck2.len;\n    if (rest < len) {\n        rest = len - rest;") + "#pragma optimization_level 1\n" + F2 + "#pragma optimization_level 4\n")]
REPL["i3"] = [(FN, INL.replace("    c = io->cnt0;\n    if (c >= 0) {\n        io->cnt0 = c + len;\n    }\n", "    if (io->cnt0 >= 0) {\n        io->cnt0 += len;\n    }\n") + "#pragma optimization_level 1\n" + F2 + "#pragma optimization_level 4\n")]
D = A.replace("    SfdChunk ck1;\n    SfdChunk ck2;\n", "    SfdChunk ck2;\n    SfdChunk ck1;\n").replace("    s32 err = 0;\n", "    s32 err = 0;\n    s32 len = n;\n")
D = D.replace("    if (n == 0) {\n        return err;\n    }\n    if (h->ent[0].used == 0 || sj == NULL) {\n        return 0;\n    }\n",
              "    if (len == 0) {\n        goto end;\n    }\n    if (h->ent[0].used == 0 || sj == NULL) {\n        err = 0;\n        goto end;\n    }\n")
D = D.replace("    if (ck2.len < n) {\n        rest = n - ck2.len;", "    if (ck2.len < len) {\n        rest = len - ck2.len;").replace("io->cnt0 = c + n;", "io->cnt0 = c + len;")
D = D.replace("    hn->x44 = 1;\n    return err;\n", "    hn->x44 = 1;\nend:\n    return err;\n")
REPL["d1"] = L1(D)
REPL = {"base": []}
INL2 = INL.replace("    SfdChunk ck2;\n    SfdChunk ck1;\n", "    SfdChunk ck1;\n    SfdChunk ck2;\n").replace(
    "    if (ck2.len < len) {\n        rest = len - ck2.len;", "    got = ck2.len;\n    if (got < len) {\n        rest = len - got;").replace(
    "    s32 rest;\n", "    s32 rest;\n    s32 got;\n").replace("SfdSjPutN2", "SfdSjPutN3")
F3 = F2.replace("SfdSjPutN2", "SfdSjPutN3")
REPL["j1"] = [(FN, INL2 + "#pragma optimization_level 1\n" + F3 + "#pragma optimization_level 4\n")]
