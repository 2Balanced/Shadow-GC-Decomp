"""fn_803EF790 at level 4: uses of io the back end folds only after add propagation (mechanism test, wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
assert C in BODY
INLW = "static inline void SfdSjCntW(SfdTrnIo *p, s32 n) {\n    if (p->cnt0 >= 0) {\n        p->cnt0 += n;\n    }\n    p = NULL;\n}\n\n"
REPL = {
 "idxk": [(BODY, BODY.replace(C, "    k = 0;\n    if ((&io->cnt0)[k] >= 0) {\n        (&io->cnt0)[k] += n;\n    }\n").replace("    s32 rest;\n", "    s32 rest;\n    s32 k;\n"))],
 "inlw": [(BODY, INLW + BODY.replace(C, "    SfdSjCntW(io, n);\n"))],
}
for k in list(REPL):
    r = REPL[k]
    REPL[k + "_P"] = [(r[0][0], "#pragma opt_propagation off\n" + r[0][1] + "#pragma opt_propagation reset\n")]
    REPL[k + "_PF"] = [r[0], (F, "#pragma opt_propagation off\n" + F + "#pragma opt_propagation reset\n")]
