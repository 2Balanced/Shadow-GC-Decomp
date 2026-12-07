"""fn_803EF790 at optimization_level 1: declaration orders of the inline's locals (wave 56, C5)."""
import itertools
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
FN = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
assert FN in OLD
DECL = {"err": "    s32 err;\n", "len": "    s32 len;\n", "h": "    SfdSjHn *h;\n", "io": "    SfdTrnIo *io;\n",
        "sj": "    SfdSj *sj;\n", "rest": "    s32 rest;\n"}
BODY = """    SfdChunk ck1;
    SfdChunk ck2;
    s32 got;
    s32 c;
    err = 0;
    len = n;
    h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    sj = io->u.s.cprm.sj;
    if (len == 0) {
        return err;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck2);
    sj->vt->putchunk(sj, 1, &ck2);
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
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN9(hn, i, n);\n}\n"
REPL = {"base": []}
for perm in itertools.permutations(list(DECL)):
    inl = "static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n) {\n" + "".join(DECL[k] for k in perm) + BODY
    REPL["_".join(perm)] = [(FN, inl + "#pragma optimization_level 1\n" + F + "#pragma optimization_level 4\n")]
