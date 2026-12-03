"""Wave 51 (M4): HitRim. An inline function's result assigned to a plain local is a copy the
allocator deletes (fmr, latency 3 in the first pass), so it lengthens the value's chain there:
py's fnmsubs gets the height to beat the store back to p.z."""
SYM = "HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f"
SCORE = [SYM]
NL = chr(10)
PY = "    float py = p.y - k * pz;"
DEF = "bool RangeCylinder::HitRim("
H1 = "inline float MulSub(float a, float k, float z) {" + NL + "    return a - k * z;" + NL + "}" + NL + NL
H2 = "inline float Lowered(float y, float k, float z) {" + NL + "    float r = y - k * z;" + NL + "    return r;" + NL + "}" + NL + NL
REPL = {
    "base": [],
    "py_inl": [(DEF, H1 + DEF), (PY, "    float py = MulSub(p.y, k, pz);")],
    "py_inl2": [(DEF, H2 + DEF), (PY, "    float py = Lowered(p.y, k, pz);")],
    "py_inl_c": [(DEF, H1 + DEF), (PY, "    const float py = MulSub(p.y, k, pz);")],
}
