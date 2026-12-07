"""fn_803EF790 at level 4: io saved and restored in the error branch under opt_propagation off,
n == 0 returning 0, rest declared first (colsim: rest below err) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
R1 = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n"
Z = "    if (n == 0) {\n        return err;\n    }\n"
D = "    s32 rest;\n"
E = "    s32 err = 0;\n"
assert A in BODY and F in OLD and R1 in BODY and Z in BODY and D in BODY and E in BODY
base = BODY.replace(A, A + "    SfdTrnIo *save = io;\n").replace(R1, R1 + "        io = save;\n").replace(Z, Z.replace("return err;", "return 0;"))
FF = (F, "#pragma opt_propagation off\n" + F + "#pragma opt_propagation reset\n")
REPL = {
 "restfirst": [(BODY, base.replace(D, "").replace(E, D + E)), FF],
 "base": [(BODY, base), FF],
}
