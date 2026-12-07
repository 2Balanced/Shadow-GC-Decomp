"""fn_803EF790 at level 4: io saved and restored (a second definition of io that coalesces), by
placement, with and without opt_propagation off, n == 0 returning err or 0 (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
R1 = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n"
R2 = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n    }\n"
Z = "    if (n == 0) {\n        return err;\n    }\n"
assert A in BODY and C in BODY and F in OLD and R2 in BODY and Z in BODY
PL = {
 "r1": (R1, R1 + "        io = save;\n"),
 "r2": (R2, R2[:-6] + "        io = save;\n    }\n"),
 "r3": (C, "    io = save;\n" + C),
}
REPL = {}
for k, (a, b) in PL.items():
    for z in ("err", "0"):
        body = BODY.replace(A, A + "    SfdTrnIo *save = io;\n").replace(a, b)
        if z == "0":
            body = body.replace(Z, Z.replace("return err;", "return 0;"))
        REPL["%s_%s" % (k, z)] = [(BODY, body)]
        REPL["%s_%s_F" % (k, z)] = [(BODY, body), (F, "#pragma opt_propagation off\n" + F + "#pragma opt_propagation reset\n")]
