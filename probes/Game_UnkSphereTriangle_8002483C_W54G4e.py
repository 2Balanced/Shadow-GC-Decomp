"""Wave 54 (agent G4): fn_80024AC8: the normal's components read once for dn and nn (CSE off)."""
SCORE = ["fn_80024AC8"]
A = """    float dn = dx * normal.x + dy * normal.y + dz * normal.z;"""
NN = """    float nn = normal.x * normal.x + normal.y * normal.y + normal.z * normal.z;"""
F = """        py = normal.y * f;
        px = normal.x * f;
        pz = normal.z * f;"""
def mk(decl, dn=True, f=True):
    r = [(A, decl + ("    float dn = dx * nx + dy * ny + dz * nz;" if dn else A)),
         (NN, "    float nn = nx * nx + ny * ny + nz * nz;")]
    if f:
        r.append((F, "        py = ny * f;\n        px = nx * f;\n        pz = nz * f;"))
    return r
XYZ = "    float nx = normal.x;\n    float ny = normal.y;\n    float nz = normal.z;\n"
YXZ = "    float ny = normal.y;\n    float nx = normal.x;\n    float nz = normal.z;\n"
ZYX = "    float nz = normal.z;\n    float ny = normal.y;\n    float nx = normal.x;\n"
REPL = {"cur": [], "xyz": mk(XYZ), "yxz": mk(YXZ), "zyx": mk(ZYX), "xyz_nof": mk(XYZ, f=False),
        "xyz_nodn": mk(XYZ, dn=False), "yxz_nof": mk(YXZ, f=False)}
