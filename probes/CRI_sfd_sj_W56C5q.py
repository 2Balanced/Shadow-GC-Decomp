"""fn_803EF790 at level 4: io reached through the address of a caller local (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
A = "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n"
assert A in BODY and F in OLD
B1 = BODY.replace("static inline s32 SfdSjPutN(SfdSjHn *hn, s32 i, s32 n) {", "static inline s32 SfdSjPutNp(SfdSjHn *hn, SfdSjHn *h, SfdTrnIo **pio, s32 n) {")
B1 = B1.replace(A, "    SfdTrnIo *io = *pio;\n    SfdSj *sj = io->u.s.cprm.sj;\n")
F1 = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n    return SfdSjPutNp(hn, h, &io, n);\n}\n"
B2 = BODY.replace(A, "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io;\n    SfdSj *sj;\n    SfdTrnIo **pio = &io;\n    *pio = &h->ent[0].io;\n    sj = io->u.s.cprm.sj;\n")
B3 = BODY.replace(A, "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = (h != NULL) ? &h->ent[0].io : &h->ent[0].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n")
REPL = {
 "pio": [(BODY, BODY + B1), (F, F1)],
 "pio_in": [(BODY, B2)],
 "merge": [(BODY, B3)],
}
