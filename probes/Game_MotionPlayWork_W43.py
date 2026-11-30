"""Wave 43: fn_8041CFB0 with optimizer passes switched off around it."""
import os
SCORE = ["fn_8041CFB0"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "MotionPlayWork.cpp"), encoding="utf-8").read()
S = 'extern "C" int fn_8041CFB0(const MotionModel *model, int index, u32 key, float scale, float offset) {\n'
i = _src.index(S)
j = _src.index("\n}\n", i) + 3
FN = _src[i:j]
def sc(*ps, body=None):
    pre = "".join("#pragma %s\n" % p for p in ps)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    return [(FN, pre + (body or FN) + post)]
REPL = {
    "base": [],
    "lt": sc("opt_lifetimes off"),
    "li": sc("opt_loop_invariants off"),
    "cs": sc("opt_common_subs off"),
    "pr": sc("opt_propagation off"),
    "lt_pr": sc("opt_lifetimes off", "opt_propagation off"),
    "da": sc("opt_dead_assignments off"),
    "sched": sc("scheduling off"),
}
