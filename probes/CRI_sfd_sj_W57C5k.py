"""fn_803EF790 at level 4: io through an inline getter and an inline counter (two copies in a chain
survive the first copy propagation, so add propagation keeps io) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
assert A in BODY and C in BODY
GET = "static inline SfdTrnIo *SfdSjIoOf(SfdSjHn *h) {\n    return &h->ent[0].io;\n}\n\n"
CNT = "static inline void SfdSjCount0(SfdTrnIo *io, s32 n) {\n    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n}\n\n"
REPL = {
 "get": [(BODY, GET + BODY.replace(A, "    SfdTrnIo *io = SfdSjIoOf(h);\n"))],
 "cnt": [(BODY, CNT + BODY.replace(C, "    SfdSjCount0(io, n);\n"))],
 "both": [(BODY, GET + CNT + BODY.replace(A, "    SfdTrnIo *io = SfdSjIoOf(h);\n").replace(C, "    SfdSjCount0(io, n);\n"))],
}
