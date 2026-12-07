"""fn_803EF790 at level 4: an unreachable value use of io kept to the back end (mechanism test, wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
END = "    hn->x44 = 1;\n    return err;\n}\n"
assert END in BODY
U = {
 "after": END.replace("    return err;\n}\n", "    return err;\n    fn_803FB7E0(io);\n}\n"),
 "if0": END.replace("    hn->x44 = 1;\n", "    hn->x44 = 1;\n    if (0) {\n        fn_803FB7E0(io);\n    }\n"),
 "cmp0": END.replace("    hn->x44 = 1;\n", "    hn->x44 = 1;\n    if (io == NULL) {\n    }\n"),
}
REPL = {}
for k, e in U.items():
    b = BODY.replace(END, e)
    REPL[k] = [(BODY, b)]
    for p in ("opt_dead_code", "opt_dead_assignments", "opt_propagation"):
        REPL[k + "_B_" + p[4:10]] = [(BODY, "#pragma %s off\n%s#pragma %s reset\n" % (p, b, p))]
        REPL[k + "_F_" + p[4:10]] = [(BODY, b), (F, "#pragma %s off\n%s#pragma %s reset\n" % (p, F, p))]
