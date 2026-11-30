"""Wave 43: opt_pointer_analysis on (alone and with each optimizer pass off) and the other pragmas
GC/2.7 accepts, scoped to fn_80043FB8."""
SCORE = ['fn_80043FB8']
FD = 'extern "C" u32 fn_80043FB8(const u8 *src, u8 *dst) {'
ND = 'TExpandNotice::TExpandNotice(void *owner, Task *parent, ExpandCallback callback, u32 size, void *arg)'
OFF = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
       "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
def wrap(states):
    pre = "".join("#pragma %s %s\n" % (p, s) for p, s in states)
    post = "".join("#pragma %s reset\n" % p for p, s in states)
    return [(FD, pre + FD), (ND, post + ND)] if ND else [(FD, pre + FD)]
REPL = {"pa": wrap([("opt_pointer_analysis", "on")])}
for p in OFF:
    REPL["pa_" + p.replace("opt_", "")[:6]] = wrap([("opt_pointer_analysis", "on"), (p, "off")])
for p in ["float_constants", "pool_strings", "readonly_strings", "ppc_opt_bclr_bcctr"]:
    for s in ("on", "off"):
        REPL[p[:8] + "_" + s] = wrap([(p, s)])
