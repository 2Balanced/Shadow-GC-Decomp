"""Wave 43: BuildVertices with optimizer passes switched off around the one function."""
import os
SCORE = ["BuildVertices__Q36Effect3RW314EffectLocusRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectLocusRW3.cpp"), encoding="utf-8").read()
S = "void EffectLocusRW3::BuildVertices() {\n"
i = _src.index(S)
j = _src.index("\n}\n", i) + 3
FN = _src[i:j]
def sc(*ps):
    pre = "".join("#pragma %s\n" % p for p in ps)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    return [(FN, pre + FN + post)]
REPL = {
    "base": [],
    "lt": sc("opt_lifetimes off"),
    "li": sc("opt_loop_invariants off"),
    "cs": sc("opt_common_subs off"),
    "pr": sc("opt_propagation off"),
    "lt_li": sc("opt_lifetimes off", "opt_loop_invariants off"),
    "lt_pr": sc("opt_lifetimes off", "opt_propagation off"),
    "li_pr": sc("opt_loop_invariants off", "opt_propagation off"),
    "da": sc("opt_dead_assignments off"),
    "sr": sc("opt_strength_reduction off"),
}
