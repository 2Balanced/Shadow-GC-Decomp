"""Wave 43: optimizer pragmas scoped to HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f, alone and in pairs."""
import itertools
SCORE = ['HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f']
FD = 'bool RangeCylinder::HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,'
ND = 'bool RangeCylinder::HitTop(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,'
PR = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
      "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        REPL["_".join(p.replace("opt_", "")[:6] for p in combo)] = [(FD, pre + FD), (ND, post + ND)]
