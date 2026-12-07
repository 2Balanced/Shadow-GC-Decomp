SCORE = ["fn_803EFD90"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
F = """void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelease(hn, 0);
    SfdSjRelease(hn, 1);
    SfdSjRelease(hn, 2);
}
"""
REPL = {"base": []}
L1 = """void fn_803EFD90(SfdSjHn *hn) {
    s32 i;
    for (i = 0; i < 3; i++) {
        SfdSjRelease(hn, i);
    }
}
"""
L2 = """void fn_803EFD90(SfdSjHn *hn) {
    s32 i;
    SfdTrnIo *io;
    for (i = 0; i < 3; i++) {
        io = &hn->ent[i].io;
        if (hn->ent[i].type == 5 && io->u.s.cprm.sj != NULL) {
            io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
            io->u.s.cprm.sj = NULL;
        }
    }
}
"""
REPL["l1"] = [(F, L1)]
REPL["l2"] = [(F, L2)]
REPL["l1u"] = [(F, "#pragma opt_unroll_loops on\n" + L1 + "#pragma opt_unroll_loops reset\n")]
REPL["l2u"] = [(F, "#pragma opt_unroll_loops on\n" + L2 + "#pragma opt_unroll_loops reset\n")]
REPL["l2c"] = [(F, "#pragma opt_unroll_loops on\n#pragma opt_unroll_count 3\n" + L2 + "#pragma opt_unroll_count reset\n#pragma opt_unroll_loops reset\n")]
R1 = """static inline void SfdSjRelEnt(SfdTrnEnt *ent) {
    SfdTrnIo *io = &ent->io;
    if (ent->type == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
}

void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelEnt(&hn->ent[0]);
    SfdSjRelEnt(&hn->ent[1]);
    SfdSjRelEnt(&hn->ent[2]);
}
"""
REPL["e1"] = [(F, R1)]
R2 = """static inline void SfdSjRelIo(s32 type, SfdTrnIo *io) {
    if (type == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
}

void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelIo(hn->ent[0].type, &hn->ent[0].io);
    SfdSjRelIo(hn->ent[1].type, &hn->ent[1].io);
    SfdSjRelIo(hn->ent[2].type, &hn->ent[2].io);
}
"""
REPL["e2"] = [(F, R2)]
R3 = R1.replace("static inline void SfdSjRelEnt(SfdTrnEnt *ent) {\n    SfdTrnIo *io = &ent->io;\n", "static inline void SfdSjRelEnt(SfdTrnEnt *ent) {\n    SfdTrnIo *io;\n    io = &ent->io;\n")
REPL["e3"] = [(F, R3)]
R4 = """static inline void SfdSjRelIo(SfdTrnIo *io, s32 type) {
    if (type == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
}

void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelIo(&hn->ent[0].io, hn->ent[0].type);
    SfdSjRelIo(&hn->ent[1].io, hn->ent[1].type);
    SfdSjRelIo(&hn->ent[2].io, hn->ent[2].type);
}
"""
REPL["e4"] = [(F, R4)]
W1 = """void fn_803EFD90(SfdSjHn *hn) {
    s32 i;
    SfdTrnEnt *ent = hn->ent;
    for (i = 0; i < 3; i++, ent++) {
        if (ent->type == 5 && ent->io.u.s.cprm.sj != NULL) {
            ent->io.u.s.cprm.sj->vt->destroy(ent->io.u.s.cprm.sj);
            ent->io.u.s.cprm.sj = NULL;
        }
    }
}
"""
REPL["w1"] = [(F, W1)]
for nm, pr in [("a", "#pragma opt_unroll_loops on\n"), ("b", "#pragma opt_unroll_loops on\n#pragma opt_unroll_count 8\n#pragma opt_unroll_instr_count 100\n"), ("c", "#pragma opt_unroll_count 8\n#pragma opt_unroll_instr_count 400\n")]:
    REPL["w1" + nm] = [(F, pr + W1 + "#pragma opt_unroll_loops reset\n")]
    REPL["l2" + nm] = [(F, pr + L2 + "#pragma opt_unroll_loops reset\n")]
