"""Wave 54 (agent G4): fn_80024AC8: the plane's point and normal read into named locals (their
declaration order sets the colouring order of the plane test's values)."""
SCORE = ["fn_80024AC8"]
OLD = """                if (plane->m_normal.x * (v[0]->x - plane->m_point.x) + plane->m_normal.y * (v[0]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[0]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[1]->x - plane->m_point.x) + plane->m_normal.y * (v[1]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[1]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[2]->x - plane->m_point.x) + plane->m_normal.y * (v[2]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[2]->z - plane->m_point.z) <
                        0.0001f) {"""
NEW = """                if (nx * (v[0]->x - px) + ny * (v[0]->y - py) + nz * (v[0]->z - pz) < 0.0001f &&
                    nx * (v[1]->x - px) + ny * (v[1]->y - py) + nz * (v[1]->z - pz) < 0.0001f &&
                    nx * (v[2]->x - px) + ny * (v[2]->y - py) + nz * (v[2]->z - pz) < 0.0001f) {"""
D = {"n": "                float n%s = plane->m_normal.%s;\n", "p": "                float p%s = plane->m_point.%s;\n"}
def decl(order):
    return "".join(D[k] % (c, c) for k, c in order)
ORD = {
 "nyxz_pyxz": [("n","y"),("n","x"),("n","z"),("p","y"),("p","x"),("p","z")],
 "pzxy_nzxy": [("p","z"),("p","x"),("p","y"),("n","z"),("n","x"),("n","y")],
 "nxyz_pxyz": [("n","x"),("n","y"),("n","z"),("p","x"),("p","y"),("p","z")],
 "pxyz_nxyz": [("p","x"),("p","y"),("p","z"),("n","x"),("n","y"),("n","z")],
}
REPL = {"cur": []}
for k, o in ORD.items():
    REPL[k] = [(OLD, decl(o) + NEW)]
DECL = "                float ny;\n                float nx;\n                float nz;\n                float py;\n                float px;\n                float pz;\n"
A = {"n": "                n%s = plane->m_normal.%s;\n", "p": "                p%s = plane->m_point.%s;\n"}
def asg(order):
    return "".join(A[k] % (c, c) for k, c in order)
AORD = {
 "a_zzxxyy": [("n","z"),("p","z"),("n","x"),("p","x"),("n","y"),("p","y")],
 "a_yyxxzz": [("p","y"),("n","y"),("p","x"),("n","x"),("p","z"),("n","z")],
 "a_pyxnyz": [("p","y"),("p","x"),("n","y"),("p","z"),("n","x"),("n","z")],
 "a_pxyz_nxyz": [("p","x"),("p","y"),("p","z"),("n","x"),("n","y"),("n","z")],
 "a_nxyz_pxyz": [("n","x"),("n","y"),("n","z"),("p","x"),("p","y"),("p","z")],
}
REPL = {"cur": []}
for k, o in AORD.items():
    REPL[k] = [(OLD, DECL + asg(o) + NEW)]
EMB = """                if ((nx = plane->m_normal.x) * (v[0]->x - (px = plane->m_point.x)) + (ny = plane->m_normal.y) * (v[0]->y - (py = plane->m_point.y)) +
                            (nz = plane->m_normal.z) * (v[0]->z - (pz = plane->m_point.z)) < 0.0001f &&
                    nx * (v[1]->x - px) + ny * (v[1]->y - py) + nz * (v[1]->z - pz) < 0.0001f &&
                    nx * (v[2]->x - px) + ny * (v[2]->y - py) + nz * (v[2]->z - pz) < 0.0001f) {"""
REPL = {"cur": [], "emb": [(OLD, DECL + EMB)]}
