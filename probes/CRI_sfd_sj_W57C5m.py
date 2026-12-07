"""fn_803EF790 at level 4: a copy of io under opt_propagation off (the front end keeps the copy, so
add propagation sees a move use of io) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
R = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n"
assert A in BODY and C in BODY and F in OLD and R in BODY
C1 = C.replace("io->", "p->")
VARS = {
 "p": BODY.replace(A, A + "    SfdTrnIo *p = io;\n").replace(C, C1),
 "pq": BODY.replace(A, A + "    SfdTrnIo *p = io;\n    SfdTrnIo *q = p;\n").replace(C, C.replace("io->", "q->")),
 "save": BODY.replace(A, A + "    SfdTrnIo *save = io;\n").replace(R, R + "        io = save;\n"),
}
REPL = {}
for k, b in VARS.items():
    REPL[k + "_F"] = [(BODY, b), (F, "#pragma opt_propagation off\n" + F + "#pragma opt_propagation reset\n")]
    REPL[k + "_BF"] = [(BODY + "\n" + F, "#pragma opt_propagation off\n" + b + "\n" + F + "#pragma opt_propagation reset\n")]
