"""Wave 43: RangeCylinder::HitRim's coefficients (retail: the lowered z f5, 1.0f f4, k2 f9, py f8):
the lowered z, the 1 and the store back to p in other spellings."""
SCORE = ["HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f"]
A = """    float pz = p.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
    p.z = pz;
"""
V = {
    "one_named": """    float pz = p.z;
    pz -= height;
    float one = 1.0f;
    float k2 = k * k + one;
    float py = p.y - k * pz;
    p.z = pz;
""",
    "pz_ref": """    float &pz = p.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
""",
    "pz_member": """    p.z -= height;
    float pz = p.z;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
""",
    "k2_first": """    float k2 = k * k + 1.0f;
    float pz = p.z;
    pz -= height;
    float py = p.y - k * pz;
    p.z = pz;
""",
    "py_sub": """    float pz = p.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float py = p.y;
    py -= k * pz;
    p.z = pz;
""",
    "store_first": """    float pz = p.z;
    pz -= height;
    p.z = pz;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
""",
    "pz_minus": """    float pz = p.z - height;
    float k2 = k * k + 1.0f;
    float py = p.y - k * pz;
    p.z = pz;
""",
    "py_local_y": """    float pz = p.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float y = p.y;
    float py = y - k * pz;
    p.z = pz;
""",
    "pref": """    Fn8040CopyVector3 &pv = p;
    float pz = pv.z;
    pz -= height;
    float k2 = k * k + 1.0f;
    float py = pv.y - k * pz;
    pv.z = pz;
""",
}
REPL = {k: [(A, v)] for k, v in V.items()}
