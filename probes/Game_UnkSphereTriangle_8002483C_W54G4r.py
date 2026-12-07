"""Wave 54 (agent G4): fn_80025E2C: the m products in inline functions (their locals are numbered
above the CSE temporaries)."""
SCORE = ["fn_80025E2C"]
OLD1 = """    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;
    if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {
        return false;
    }"""
NEW1 = """    if (Apart(c, n, a, ab)) {
        return false;
    }"""
H1 = """/* Whether a and ab lie on the same side of the plane through the origin that holds c and is
 * perpendicular to n (meaning inferred). */
inline bool Apart(const Vec3f *c, const Vec3f &n, const Vec3f *a, const Vec3f &ab) {
    float mx = c->y * n.z - c->z * n.y;
    float my = c->z * n.x - c->x * n.z;
    float mz = c->x * n.y - c->y * n.x;
    return (a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f;
}

/* ---- The tests ---- */"""
H1b = H1.replace("""    float mx = c->y * n.z - c->z * n.y;
    float my = c->z * n.x - c->x * n.z;
    float mz = c->x * n.y - c->y * n.x;""", """    float mz;
    float my;
    float mx;
    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;""")
T = "/* ---- The tests ---- */"
REPL = {"cur": [], "apart": [(T, H1), (OLD1, NEW1)], "apartb": [(T, H1b), (OLD1, NEW1)]}
