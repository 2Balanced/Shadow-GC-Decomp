"""Wave 43: fn_80015B60 (retail puts -angle in the dead sum's f26, GC/2.7 in angle's f28) with the
optimizer passes switched off around the one function."""
SCORE = ["fn_80015B60"]
SIG = "float fn_80015B60(Mtx34f *a, Mtx34f *b, Mtx34f *c, const Vec3f *target, const Mtx34f *base,\n"
END = "    fn_8040B884(c, -angle);\n    return distance;\n}\n"
NEG = """    fn_8040B884(b, -angle);
    fn_8040C148(c, b);
    fn_8040B52C(c, 0.0f, 0.0f, -length1);
    fn_8040B884(c, -angle);
"""
NAMED = """    float neg = -angle;
    fn_8040B884(b, neg);
    fn_8040C148(c, b);
    fn_8040B52C(c, 0.0f, 0.0f, -length1);
    fn_8040B884(c, neg);
"""
def scoped(p, extra=()):
    return [(SIG, "#pragma %s\n" % p + SIG), (END, END + "#pragma %s reset\n" % p.split()[0])] + list(extra)
REPL = {
    "base": [],
    "cse": scoped("opt_common_subs off"),
    "cse_named": scoped("opt_common_subs off", [(NEG, NAMED)]),
    "loopinv": scoped("opt_loop_invariants off"),
    "prop_named": scoped("opt_propagation off", [(NEG, NAMED)]),
    "dead_named": scoped("opt_dead_code off", [(NEG, NAMED)]),
    "deadas_named": scoped("opt_dead_assignments off", [(NEG, NAMED)]),
    "ol3": scoped("optimization_level 3"),
    "ol1": scoped("optimization_level 1"),
    "peep": scoped("peephole off"),
}

SUM = """    sum = -angle;
    fn_8040B884(b, sum);
    fn_8040C148(c, b);
    fn_8040B52C(c, 0.0f, 0.0f, -length1);
    fn_8040B884(c, sum);
"""
REPL.update({
    "lt": scoped("opt_lifetimes off"),
    "lt_sum": scoped("opt_lifetimes off", [(NEG, SUM)]),
    "lt_sum_prop": scoped("opt_lifetimes off", [(NEG, SUM), (SIG, "#pragma opt_propagation off\n" + SIG)]),
})

D0 = "    float distance = fn_80016104(a, target, base, true);\n"
SUMD = "    float sum = length0 + length2;\n"
def top(decls, extra=()):
    return scoped("opt_lifetimes off", [(NEG, SUM), (SUMD, "    sum = length0 + length2;\n"), (D0, decls + D0)] + list(extra))
REPL.update({
    "lt_sum_top": top("    float sum;\n"),
    "lt_sum_top2": top("    float diff;\n    float sum;\n", [("    float diff = length2 - length0;\n", "    diff = length2 - length0;\n")]),
    "lt_sum_top3": top("    float sum;\n    float diff;\n", [("    float diff = length2 - length0;\n", "    diff = length2 - length0;\n")]),
})
DI = "    float distance;\n"
REPL["lt_sum_dist_after"] = scoped("opt_lifetimes off", [(NEG, SUM), (SUMD, "    sum = length0 + length2;\n"), (D0, "    float sum;\n    float distance = fn_80016104(a, target, base, true);\n")])

import os as _os
_SRC = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "Game", "ClumpUpdater.cpp"), encoding="utf-8").read()
_s = _SRC.index(SIG)
_e = _SRC.index(END, _s) + len(END)
FN = _SRC[_s:_e]
def fsub(pairs, pr="opt_lifetimes off"):
    t = FN
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b, 1)
    pre = "#pragma %s\n" % pr if pr else ""
    post = "#pragma %s reset\n" % pr.split()[0] if pr else ""
    return [(FN, pre + t + post)]
SUMA = (SUMD, "    sum = length0 + length2;\n")
DIFD = ("    float diff = length2 - length0;\n", "    diff = length2 - length0;\n")
REPL.update({
    "lt_sum_top": fsub([(NEG, SUM), SUMA, (D0, "    float sum;\n" + D0)]),
    "lt_sum_top2": fsub([(NEG, SUM), SUMA, DIFD, (D0, "    float diff;\n    float sum;\n" + D0)]),
    "lt_sum_top3": fsub([(NEG, SUM), SUMA, DIFD, (D0, "    float sum;\n    float diff;\n" + D0)]),
    "lt_sum_dist2": fsub([(NEG, SUM), SUMA, (D0, "    float sum;\n    float distance;\n    distance = fn_80016104(a, target, base, true);\n")]),
    "lt_sum_t": fsub([(NEG, SUM), (SUMD, "    float sum = length0 + length2;\n"), ("    float t = (fn_8000FEE4(disc) - qb) / qa;\n", "    float t = (fn_8000FEE4(disc) - qb) / qa;\n")]),
})
