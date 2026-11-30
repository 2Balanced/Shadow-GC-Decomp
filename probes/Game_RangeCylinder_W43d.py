"""Wave 43: RangeCylinder::HitRim with copy propagation off and named copies (the ArkCannon lever)
of the values whose float registers differ (the lowered z, the 1, k2, py)."""
import itertools
SCORE = ["HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f"]
FD = "bool RangeCylinder::HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,"
ND = "bool RangeCylinder::HitTop(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,"
A = """    float pz = p.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
    p.z = pz;
    float inv = 1.0f / (k2 * k2);
"""
V = {
 "pzc_store": A.replace("    p.z = pz;\n", "    float zc = pz;\n    p.z = zc;\n"),
 "pzc_py": A.replace("    float py = p.y - k * pz;\n", "    float zc = pz;\n    float py = p.y - k * zc;\n"),
 "k2c": A.replace("    float inv = 1.0f / (k2 * k2);\n", "    float kk = k2;\n    float inv = 1.0f / (kk * kk);\n"),
 "kc": A.replace("    float py = p.y - k * pz;\n", "    float kc = k;\n    float py = p.y - kc * pz;\n"),
 "one": A.replace("    float k2 = k * k + 1.0f;\n", "    float one = 1.0f;\n    float k2 = k * k + one;\n").replace("1.0f / (k2", "one / (k2"),
 "base": A,
}
REPL = {}
for k, v in V.items():
    REPL["p_" + k] = [(A, v), (FD, "#pragma opt_propagation off\n" + FD), (ND, "#pragma opt_propagation reset\n" + ND)]
    REPL["d_" + k] = [(A, v), (FD, "#pragma opt_dead_assignments off\n" + FD), (ND, "#pragma opt_dead_assignments reset\n" + ND)]
