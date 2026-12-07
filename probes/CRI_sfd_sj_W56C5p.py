"""fn_803EF790 at level 4: io spellings not tried in waves 53-55 (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
A = "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n"
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
assert A in BODY
V = {
 "reg": [(A, A.replace("    SfdTrnIo *io", "    register SfdTrnIo *io"))],
 "const": [(A, A.replace("    SfdTrnIo *io", "    SfdTrnIo *const io"))],
 "idx": [(A, "    SfdTrnIo *io = &hn->ent[i].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n"),
         ("h->ent[0].used", "hn->ent[i].used")],
 "inl": [(A, "    SfdTrnIo *io = SfdSjIoOf(hn, i);\n    SfdSj *sj = io->u.s.cprm.sj;\n"),
         ("h->ent[0].used", "hn->ent[i].used")],
 "hreg": [(A, A.replace("    SfdSjHn *h", "    register SfdSjHn *h"))],
 "both": [(A, A.replace("    SfdSjHn *h", "    register SfdSjHn *h").replace("    SfdTrnIo *io", "    register SfdTrnIo *io"))],
}
PRE = "static inline SfdTrnIo *SfdSjIoOf(SfdSjHn *hn, s32 i) {\n    return &hn->ent[i].io;\n}\n\n"
REPL = {}
for k, rs in V.items():
    b = BODY
    for a, c in rs:
        b = b.replace(a, c)
    REPL[k] = [(BODY, (PRE if k == "inl" else "") + b)]
V2 = {
 "idx3": [(A, "    SfdTrnIo *io = &hn->ent[i].io;\n    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;\n"),
          ("h->ent[0].used", "hn->ent[i].used")],
 "idx4": [(A, "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &hn->ent[i].io;\n    SfdSj *sj = h->ent[0].io.u.s.cprm.sj;\n")],
 "idx5": [(A, "    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;\n    SfdTrnIo *io = &hn->ent[i].io;\n"),
          ("h->ent[0].used", "hn->ent[i].used")],
 "idx6": [(A, "    SfdTrnEnt *e = &hn->ent[i];\n    SfdTrnIo *io = &e->io;\n    SfdSj *sj = io->u.s.cprm.sj;\n"),
          ("h->ent[0].used", "e->used")],
 "idx7": [(A, "    SfdTrnIo *io = &hn->ent[i].io;\n    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;\n"),
          ("h->ent[0].used", "hn->ent[i].used"), ("    if (n == 0) {", "    if (n == 0) {")],
}
REPL = {}
for k, rs in V2.items():
    b = BODY
    for a, c in rs:
        b = b.replace(a, c)
    REPL[k] = [(BODY, b)]
    for lv in ("1", "2", "3"):
        REPL[k + "_L" + lv] = [(BODY, b), ("s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n",
            "#pragma optimization_level %s\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n#pragma optimization_level reset\n" % lv)]
