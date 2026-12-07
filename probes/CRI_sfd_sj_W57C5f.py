"""fn_803EF790 at level 4: a dead value use of io that the back end drops only after add propagation (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
A = "    SfdSj *sj = io->u.s.cprm.sj;\n"
assert A in BODY and F in OLD
def wrapF(p):
    return "#pragma %s off\n%s#pragma %s reset\n" % (p, F, p)
def wrapB(b, p):
    return "#pragma %s off\n%s#pragma %s reset\n" % (p, b, p)
DEAD = {
 "cp": (A + "    SfdTrnIo *keep;\n", "    keep = io;\n"),
 "int": (A + "    s32 keep;\n", "    keep = (s32)io;\n"),
}
REPL = {}
for k, (decl, stmt) in DEAD.items():
    b = BODY.replace(A, decl).replace("    if (n == 0) {\n", stmt + "    if (n == 0) {\n", 1)
    for p in ("opt_dead_assignments", "opt_dead_code", "opt_propagation"):
        REPL["%s_F_%s" % (k, p[4:9])] = [(BODY, b), (F, wrapF(p))]
        REPL["%s_B_%s" % (k, p[4:9])] = [(BODY, wrapB(b, p))]
    REPL["%s_none" % k] = [(BODY, b)]
