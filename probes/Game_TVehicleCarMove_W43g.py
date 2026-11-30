"""Wave 43: opt_pointer_analysis on (alone and with each optimizer pass off) and the other pragmas
GC/2.7 accepts, scoped to Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff."""
SCORE = ['Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff']
FD = 'static bool Sweep(TVehicleBase *vehicle, u32 mask, Vec3f *position, Vec3f *velocity, bool slide,'
ND = 'bool TVehicleCarMove::SweepWheel(Vec3f *ground, Vec3f *normal, TVehicleBase *vehicle, Vec3f *position,'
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
