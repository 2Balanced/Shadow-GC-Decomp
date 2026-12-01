"""Wave 47 (g1): the two-level form (ordinary functions whose body is an expanded inline, under
#pragma inline_depth(2)) with optimizer pragmas around the two wrappers."""
N = chr(10)
exec(open("probes/Game_MotionHalfKeyTrack_W47g1.py").read().split("REPL = {")[0])
SCORE = ["fn_80414120", "fn_804142B0"]
T = (TOP, "#pragma inline_depth(2)" + N + TOP)
def wp(pre, post):
    w = wrap()
    a, b = w[2]
    return w[:2] + [(a, b.replace('extern "C" void fn_804142B0', pre + 'extern "C" void fn_804142B0').replace(N + N + E2, N + post + N + E2)), T]
REPL = {}
for p in ("opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction"):
    REPL[p] = wp("#pragma %s off" % p + N, "#pragma %s reset" % p)
REPL["pa_on"] = wp("#pragma opt_pointer_analysis on" + N, "#pragma opt_pointer_analysis reset")
