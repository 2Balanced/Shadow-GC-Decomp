"""fn_803EF790 at optimization_level 1, form A: the first call's argument copy (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
FN = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
assert FN in OLD
HEAD = """static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n, s32 len) {
    s32 rest;
    s32 err;
    SfdSjHn *h;
    SfdTrnIo *io;
    SfdSj *sj;
    SfdChunk ck1;
    SfdChunk ck2;
    s32 got;
    s32 c;
    err = 0;
    h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    sj = io->u.s.cprm.sj;
    if (len == 0) {
        return err;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
"""
CALL1 = "    sj->vt->getchunk(sj, 0, n, &ck2);\n"
TAIL = """    sj->vt->putchunk(sj, 1, &ck2);
    got = ck2.len;
    if (got < len) {
        rest = len - got;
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
F = "#pragma optimization_level 1\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN9(hn, i, n, n);\n}\n#pragma optimization_level reset\n"
CALLS = {
 "a": CALL1,
 "len": "    sj->vt->getchunk(sj, 0, len, &ck2);\n",
 "vt": "    {\n        SfdSjIf *vt = sj->vt;\n        vt->getchunk(sj, 0, n, &ck2);\n    }\n",
}
REPL = {k: [(FN, HEAD + c + TAIL + F)] for k, c in CALLS.items()}
