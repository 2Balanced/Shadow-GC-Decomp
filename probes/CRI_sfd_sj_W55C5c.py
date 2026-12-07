"""fn_803EFD90: the io pointer kept through an offset local (wave 55, C5)."""
SCORE = ["fn_803EFD90"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
R = """static inline void SfdSjRelease(SfdSjHn *hn, s32 i) {
    SfdTrnIo *io = &hn->ent[i].io;
    if (hn->ent[i].type == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
}

void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelease(hn, 0);
    SfdSjRelease(hn, 1);
    SfdSjRelease(hn, 2);
}
"""
assert R in OLD
REPL = {"base": []}
def V(offexpr, decl_first=True, ty="s32"):
    r = R.replace("    SfdTrnIo *io = &hn->ent[i].io;\n",
                  ("    %s off = %s;\n    SfdTrnIo *io = (SfdTrnIo *)((u8 *)hn + off);\n" % (ty, offexpr)) if decl_first else
                  ("    SfdTrnIo *io;\n    %s off;\n    off = %s;\n    io = (SfdTrnIo *)((u8 *)hn + off);\n" % (ty, offexpr)))
    return [(R, "#pragma opt_propagation off\n" + r + "#pragma opt_propagation reset\n")]
REPL["a"] = V("0x1320 + i * sizeof(SfdTrnEnt)")
REPL["b"] = V("i * sizeof(SfdTrnEnt) + 0x1320")
REPL["c"] = V("0x1320 + i * sizeof(SfdTrnEnt)", False)
REPL["d"] = V("i * sizeof(SfdTrnEnt) + 0x1320", False)
REPL["e"] = V("0x1320 + i * 0x74", True, "u32")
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
L3 = """void fn_803EFD90(SfdSjHn *hn) {
    s32 i;
    s32 off;
    SfdTrnIo *io;
    for (i = 0; i < 3; i++) {
        off = 0x1320 + i * sizeof(SfdTrnEnt);
        io = (SfdTrnIo *)((u8 *)hn + off);
        if (hn->ent[i].type == 5 && io->u.s.cprm.sj != NULL) {
            io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
            io->u.s.cprm.sj = NULL;
        }
    }
}
"""
FN = R[R.index("void fn_803EFD90"):]
for k, b in (("l1", L1), ("l2", L2), ("l3", L3)):
    REPL[k] = [(FN, b)]
    REPL[k + "P"] = [(FN, "#pragma opt_propagation off\n" + b + "#pragma opt_propagation reset\n")]
    REPL[k + "U"] = [(FN, "#pragma opt_unroll_loops on\n" + b + "#pragma opt_unroll_loops reset\n")]
