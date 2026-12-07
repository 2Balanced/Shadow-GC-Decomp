"""fn_803EF790 at level 4: copy chains of io (a copy whose only use is another copy is refused by
copy propagation, so add propagation should see a move use of io) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
assert A in BODY and C in BODY
def v(decl, cnt):
    return [(BODY, BODY.replace(A, A + decl).replace(C, cnt))]
C2 = "    if (q->cnt0 >= 0) {\n        q->cnt0 += n;\n    }\n"
C1 = "    if (p->cnt0 >= 0) {\n        p->cnt0 += n;\n    }\n"
REPL = {
 "p": v("    SfdTrnIo *p = io;\n", C1),
 "pq": v("    SfdTrnIo *p = io;\n    SfdTrnIo *q = p;\n", C2),
 "pq_late": [(BODY, BODY.replace(C, "    {\n        SfdTrnIo *p = io;\n        SfdTrnIo *q = p;\n" + C2.replace("    ", "        ", 3) + "    }\n"))],
 "pqr": v("    SfdTrnIo *p = io;\n    SfdTrnIo *q = p;\n    SfdTrnIo *r = q;\n", C2.replace("q->", "r->")),
}
