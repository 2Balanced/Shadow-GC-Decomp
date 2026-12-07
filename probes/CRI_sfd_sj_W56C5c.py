"""fn_803EFBD8 under optimization_level 1 (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EFBD8"]
H = "s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {\n"
i = OLD.index(H)
FN = OLD[i:OLD.index("\n}\n", i) + 3]
TOP = """    s32 used;
    SfdTrnIo *io;
    SfdSjHn *h;
    s32 idx;
    s32 lock[2];
    if (SfdSjCprmBad(cprm) != 0) {
        return fn_803F1478(hn, 0xFF000408);
    }
    idx = SfdSjEntIdx(hn);
"""
MID = {
 "hio": """    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    if (h->ent[0].type != 4) {
        return fn_803F1478(hn, 0xFF000409);
    }
""",
 "hti": """    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    if (h->ent[0].type != 4) {
        return fn_803F1478(hn, 0xFF000409);
    }
    io = &h->ent[0].io;
""",
}
TAIL = {
 "z0": """    used = (cprm->sj != NULL);
    fn_803F1358(lock);
    h->ent[0].used = used;
    io->u.s.cprm = *cprm;
    io->u.s.lo = 0;
    io->u.s.hi = 0;
    io->cnt0 = 0;
    io->cnt1 = 0;
    fn_803FB7E0(io->x28);
    fn_803F1338(lock);
    return 0;
""",
 "z1": """    used = (cprm->sj != NULL);
    fn_803F1358(lock);
    h->ent[0].used = used;
    io->u.s.cprm = *cprm;
    io->u.s.lo = z;
    io->u.s.hi = z;
    io->cnt0 = z;
    io->cnt1 = z;
    fn_803FB7E0(io->x28);
    fn_803F1338(lock);
    return 0;
""",
 "z2": """    used = (cprm->sj != NULL);
    fn_803F1358(lock);
    h->ent[0].used = used;
    z = 0;
    io->u.s.cprm = *cprm;
    io->u.s.lo = z;
    io->u.s.hi = z;
    io->cnt0 = z;
    io->cnt1 = z;
    fn_803FB7E0(io->x28);
    fn_803F1338(lock);
    return 0;
""",
}
REPL = {"base": []}
for mk, m in MID.items():
    for tk, t in TAIL.items():
        top = TOP
        if tk == "z1":
            top = top.replace("    s32 lock[2];\n", "    s32 lock[2];\n    s32 z = 0;\n")
        if tk == "z2":
            top = top.replace("    s32 lock[2];\n", "    s32 lock[2];\n    s32 z;\n")
        body = H + top + m + t + "}\n"
        REPL[mk + "_" + tk] = [(FN, "#pragma optimization_level 1\n" + body + "#pragma optimization_level 4\n")]
REPL = {"base": []}
DECLS = ["    s32 used;\n", "    SfdTrnIo *io;\n", "    SfdSjHn *h;\n", "    s32 idx;\n", "    s32 lock[2];\n"]
T2 = TAIL["z2"]
ZPOS = {
 "zA": T2,
 "zB": T2.replace("    z = 0;\n    io->u.s.cprm = *cprm;\n", "    io->u.s.cprm = *cprm;\n    z = 0;\n"),
 "zC": T2.replace("    z = 0;\n", "").replace("    used = (cprm->sj != NULL);\n", "    z = 0;\n    used = (cprm->sj != NULL);\n"),
 "zD": T2.replace("    z = 0;\n", "").replace("    fn_803F1358(lock);\n", "    fn_803F1358(lock);\n    z = 0;\n"),
}
for zp in range(6):
    decls = DECLS[:zp] + ["    s32 z;\n"] + DECLS[zp:]
    top = TOP.replace("".join(DECLS), "".join(decls))
    for zk, t in ZPOS.items():
        body = H + top + MID["hio"] + t + "}\n"
        REPL["d%d_%s" % (zp, zk)] = [(FN, "#pragma optimization_level 1\n" + body + "#pragma optimization_level 4\n")]
REPL = {"base": []}
T0 = TAIL["z0"]
Z4 = "    io->u.s.lo = 0;\n    io->u.s.hi = 0;\n    io->cnt0 = 0;\n    io->cnt1 = 0;\n"
ZV = {
 "c1": "    io->cnt1 = io->cnt0 = io->u.s.hi = io->u.s.lo = 0;\n",
 "c2": "    io->u.s.lo = io->u.s.hi = io->cnt0 = io->cnt1 = 0;\n",
 "c3": "    SfdSjIoZero(io);\n",
 "c4": "    SfdSjIoZero2(io, 0);\n",
}
ZI = """static inline void SfdSjIoZero(SfdTrnIo *io) {
    s32 z = 0;
    io->u.s.lo = z;
    io->u.s.hi = z;
    io->cnt0 = z;
    io->cnt1 = z;
}

static inline void SfdSjIoZero2(SfdTrnIo *io, s32 z) {
    io->u.s.lo = z;
    io->u.s.hi = z;
    io->cnt0 = z;
    io->cnt1 = z;
}

"""
for k, z in ZV.items():
    body = H + TOP + MID["hio"] + T0.replace(Z4, z) + "}\n"
    REPL[k] = [(FN, ZI + "#pragma optimization_level 1\n" + body + "#pragma optimization_level 4\n")]
