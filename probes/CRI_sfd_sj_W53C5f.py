SCORE = ["fn_803EFBD8"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
s = OLD.index("s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {")
e = OLD.index("\n}\n", s) + 3
FOLD = OLD[s:e]
REPL = {"base": []}
A = """s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {
    s32 idx;
    SfdSjHn *h;
    SfdTrnIo *io;
    s32 used;
    s32 lock[2];
    if (SfdSjCprmBad(cprm) != 0) {
        return fn_803F1478(hn, 0xFF000408);
    }
    idx = SfdSjEntIdx(hn);
    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    if (h->ent[0].type != 4) {
        return fn_803F1478(hn, 0xFF000409);
    }
    used = (cprm->sj != NULL);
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
}
"""
REPL["a"] = [(FOLD, A)]
REPL["b"] = [(FOLD, A.replace("    s32 idx;\n    SfdSjHn *h;\n    SfdTrnIo *io;\n    s32 used;\n", "    s32 used;\n    SfdTrnIo *io;\n    SfdSjHn *h;\n    s32 idx;\n"))]
REPL["c"] = [(FOLD, A.replace("    used = (cprm->sj != NULL);\n    fn_803F1358(lock);\n    h->ent[0].used = used;\n", "    fn_803F1358(lock);\n    h->ent[0].used = (cprm->sj != NULL);\n"))]
B = REPL["b"][0][1]
REPL["d"] = [(FOLD, B.replace("    io = &h->ent[0].io;\n", "    io = (SfdTrnIo *)((u8 *)h + 0x1320);\n"))]
REPL["f"] = [(FOLD, B.replace("    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &h->ent[0].io;\n", "    io = &hn->ent[idx].io;\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"))]
REPL["g"] = [(FOLD, B.replace("    io = &h->ent[0].io;\n    if (h->ent[0].type != 4) {", "    if (h->ent[0].type != 4) {").replace("    used = (cprm->sj != NULL);\n", "    io = &h->ent[0].io;\n    used = (cprm->sj != NULL);\n"))]
REPL["h"] = [(FOLD, B.replace("    io = &h->ent[0].io;\n", "    io = &((SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt)))->ent[0].io;\n"))]
HB = "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &h->ent[0].io;\n"
REPL["i"] = [(FOLD, B.replace(HB, "    io = (SfdTrnIo *)((u8 *)hn + idx * sizeof(SfdTrnEnt) + 0x1320);\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"))]
REPL["j"] = [(FOLD, B.replace(HB, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = (SfdTrnIo *)((u8 *)hn + idx * sizeof(SfdTrnEnt) + 0x1320);\n"))]
REPL["k"] = [(FOLD, B.replace(HB, "    io = &((SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt)))->ent[0].io;\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"))]
REPL["l"] = [(FOLD, B.replace(HB, "    io = &hn->ent[idx].io;\n    h = (SfdSjHn *)&hn->ent[idx];\n").replace("h->ent[0].", "h->ent[-0].") )]
REPL["m"] = [(FOLD, B.replace(HB, "    io = &hn->ent[idx].io;\n    h = (SfdSjHn *)((u8 *)io - 0x1320);\n"))]
REPL["n"] = [(FOLD, B.replace(HB, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &hn->ent[idx].io;\n"))]
F = REPL["f"][0][1]
REPL["o"] = [(FOLD, F.replace("    s32 used;\n    SfdTrnIo *io;\n    SfdSjHn *h;\n    s32 idx;\n", "    s32 used;\n    SfdSjHn *h;\n    SfdTrnIo *io;\n    s32 idx;\n"))]
REPL["p"] = [(FOLD, F.replace("    io = &hn->ent[idx].io;\n", "    io = (SfdTrnIo *)((u8 *)hn + idx * sizeof(SfdTrnEnt) + 0x1320);\n"))]
REPL["q"] = [(FOLD, F.replace("    io = &hn->ent[idx].io;\n", "    io = &hn->ent[idx].io;\n").replace("    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n", "    h = (SfdSjHn *)((u8 *)hn + idx * 0x74);\n"))]
for base in ["b", "f"]:
    src = REPL[base][0][1]
    for p in ["opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_strength_reduction", "opt_dead_assignments", "opt_loop_invariants"]:
        REPL[base + "_" + p[4:9]] = [(FOLD, "#pragma %s off\n" % p + src + "#pragma %s reset\n" % p)]
IO = "static inline SfdTrnIo *SfdSjIo(SfdSjHn *h) {\n    return &h->ent[0].io;\n}\n\n"
FB = "s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {"
REPL["r"] = [(FOLD, IO + B.replace("    io = &h->ent[0].io;\n", "    io = SfdSjIo(h);\n"))]
REPL["s"] = [(FOLD, IO + B.replace("    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &h->ent[0].io;\n", "    io = SfdSjIo(h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt)));\n"))]
IO2 = "static inline SfdSjHn *SfdSjEnt(SfdSjHn *hn, s32 i) {\n    return (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n}\n\n"
REPL["t"] = [(FOLD, IO2 + B.replace("    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n", "    h = SfdSjEnt(hn, idx);\n"))]
REPL["u"] = [(FOLD, IO2 + IO + B.replace("    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &h->ent[0].io;\n", "    h = SfdSjEnt(hn, idx);\n    io = SfdSjIo(h);\n"))]
REPL["v"] = [(FOLD, B.replace("    io = &h->ent[0].io;\n", "    io = &(&h->ent[0])->io;\n"))]
