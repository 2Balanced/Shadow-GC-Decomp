"""Wave 43: opt_pointer_analysis on (alone and with each optimizer pass off) and the other pragmas
GC/2.7 accepts, scoped to HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f."""
SCORE = ['HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f']
FD = 'bool RangeCylinder::HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,'
ND = 'bool RangeCylinder::HitTop(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,'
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
