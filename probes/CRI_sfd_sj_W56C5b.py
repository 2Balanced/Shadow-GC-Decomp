"""fn_803EFD90 under optimization_level 1 with the sj load written once (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EFD90"]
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
FN = "void fn_803EFD90(SfdSjHn *hn) {\n    SfdSjRelease(hn, 0);\n    SfdSjRelease(hn, 1);\n    SfdSjRelease(hn, 2);\n}\n"
L1 = "#pragma optimization_level 1\n" + FN + "#pragma optimization_level 4\n"
REPL = {"base": [], "L1": [(FN, L1)]}
B = {
"a": """    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj;
    if (hn->ent[i].type == 5 && (sj = io->u.s.cprm.sj) != NULL) {
        sj->vt->destroy(sj);
        io->u.s.cprm.sj = NULL;
    }
""",
"b": """    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj;
    if (hn->ent[i].type == 5) {
        sj = io->u.s.cprm.sj;
        if (sj != NULL) {
            sj->vt->destroy(sj);
            io->u.s.cprm.sj = NULL;
        }
    }
""",
"c": """    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj = io->u.s.cprm.sj;
    if (hn->ent[i].type == 5 && sj != NULL) {
        sj->vt->destroy(sj);
        io->u.s.cprm.sj = NULL;
    }
""",
}
RB = R[R.index("{") + 2:R.index("\n}\n") + 1]
for k, b in B.items():
    REPL[k] = [(RB, b), (FN, L1)]
