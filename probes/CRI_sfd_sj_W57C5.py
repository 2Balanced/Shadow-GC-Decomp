"""fn_803EF790 at optimization_level 1: a second variable for the first call's count (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
FN = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
assert FN in OLD
BODY = """    s32 err;
    SfdSjHn *h;
    SfdTrnIo *io;
    SfdSj *sj;
    SfdChunk ck1;
    SfdChunk ck2;
    s32 rest;
    s32 c;
    err = 0;
    h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    sj = io->u.s.cprm.sj;
    if (LEN == 0) {
        return err;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, ARG, &ck2);
    sj->vt->putchunk(sj, 1, &ck2);
    if (ck2.len < LEN) {
        rest = LEN - ck2.len;
        sj->vt->getchunk(sj, 0, rest, &ck1);
        sj->vt->putchunk(sj, 1, &ck1);
        if (ck1.len < rest) {
            err = fn_803F1478(hn, 0xFF00040B);
        }
    }
    c = io->cnt0;
    if (c >= 0) {
        io->cnt0 = c + LEN;
    }
    hn->x44 = 1;
    return err;
}
"""
def L1(t):
    return [(FN, "#pragma optimization_level 1\n" + t + "#pragma optimization_level reset\n")]
REPL = {}
# direct: the parameter for the call, a local copy for the rest
for pos in ("first", "last"):
    d = "    s32 len = n;\n" if pos == "first" else ""
    b = BODY.replace("LEN", "len").replace("ARG", "n")
    if pos == "last":
        b = b.replace("    s32 c;\n", "    s32 c;\n    s32 len;\n").replace("    err = 0;\n", "    len = n;\n    err = 0;\n")
    REPL["d_" + pos] = L1("s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n" + d + b)
# direct: the parameter for the rest, a local copy for the call
for pos in ("first", "last"):
    d = "    s32 len = n;\n" if pos == "first" else ""
    b = BODY.replace("LEN", "n").replace("ARG", "len")
    if pos == "last":
        b = b.replace("    s32 c;\n", "    s32 c;\n    s32 len;\n").replace("    err = 0;\n", "    len = n;\n    err = 0;\n")
    REPL["e_" + pos] = L1("s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n" + d + b)
INL = """static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n, s32 len) {
""" + BODY.replace("LEN", "len").replace("ARG", "n") + "\n"
REPL = {}
REPL["B"] = [(FN, INL + "#pragma optimization_level 1\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    s32 len = n;\n    return SfdSjPutN9(hn, i, n, len);\n}\n#pragma optimization_level reset\n")]
REPL["A"] = [(FN, INL + "#pragma optimization_level 1\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN9(hn, i, n, n);\n}\n#pragma optimization_level reset\n")]
