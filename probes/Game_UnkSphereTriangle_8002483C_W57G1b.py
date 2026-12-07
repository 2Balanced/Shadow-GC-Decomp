"""Wave 57 (agent G1): fn_80025E2C. Dot and cross products through leaf inlines taking pointers
(d3, d3r, c2, c12, c2d3, c12d3): 13 rows each, the code unchanged (an inline's pointer parameters
are transparent). b2q (block 2's cross product with q's components as the inline's locals): 31,
the locals coalesce into the loads' CSE temporaries. nest/nestmax: an inline that calls an inline
is emitted out of line under -inline level=1 (362/348 rows), so retail's inlines are leaves.
apart_before/apart_after: W54G4r's Apart defined before or after Abs, 53 rows both, its float
locals numbered v96-v98 (above every Abs expansion) either way."""
import os, re
SCORE = ["fn_80025E2C"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "UnkSphereTriangle_8002483C.cpp")).read()
_m = re.search(r"#pragma opt_propagation off\r?\nextern \"C\" bool fn_80025E2C.*?#pragma opt_propagation reset\r?\n", _src, re.S)
OLD = _m.group(0).replace("\r\n", "\n")
H = {
"dot": """inline float Dot(const Vec3f *p, const Vec3f *q) {
    return p->x * q->x + p->y * q->y + p->z * q->z;
}
""",
"dotr": """inline float Dot(const Vec3f &p, const Vec3f &q) {
    return p.x * q.x + p.y * q.y + p.z * q.z;
}
""",
"cross": """inline void Cross(Vec3f *r, const Vec3f *p, const Vec3f *q) {
    r->x = p->y * q->z - p->z * q->y;
    r->y = p->z * q->x - p->x * q->z;
    r->z = p->x * q->y - p->y * q->x;
}
""",
}
D3 = """            float da = c->x * a->x + c->y * a->y + c->z * a->z;
            float dab = c->x * ab.x + c->y * ab.y + c->z * ab.z;
            float cc = c->x * c->x + c->y * c->y + c->z * c->z;
"""
B1 = """    n.x = c->y * b->z - c->z * b->y;
    n.y = c->z * b->x - c->x * b->z;
    n.z = c->x * b->y - c->y * b->x;
"""
B2 = """        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
"""
REPL = {"cur": []}
def add(name, hs, reps):
    new = OLD
    for a_, b_ in reps:
        assert a_ in new, (name, a_)
        new = new.replace(a_, b_, 1)
    REPL[name] = [(OLD, "".join(H[h] for h in hs) + new)]
add("d3", ["dot"], [(D3, "            float da = Dot(c, a);\n            float dab = Dot(c, &ab);\n            float cc = Dot(c, c);\n")])
add("d3r", ["dotr"], [(D3, "            float da = Dot(*c, *a);\n            float dab = Dot(*c, ab);\n            float cc = Dot(*c, *c);\n")])
add("c2", ["cross"], [(B2, "        Cross(&n, c, a);\n")])
add("c12", ["cross"], [(B1, "    Cross(&n, c, b);\n"), (B2, "        Cross(&n, c, a);\n")])
add("c2d3", ["dot", "cross"], [(B2, "        Cross(&n, c, a);\n"), (D3, "            float da = Dot(c, a);\n            float dab = Dot(c, &ab);\n            float cc = Dot(c, c);\n")])
add("c12d3", ["dot", "cross"], [(B1, "    Cross(&n, c, b);\n"), (B2, "        Cross(&n, c, a);\n"), (D3, "            float da = Dot(c, a);\n            float dab = Dot(c, &ab);\n            float cc = Dot(c, c);\n")])

# Inlines with float locals (an expansion's locals are numbered above the CSE temporaries and the
# struct fields): which band each expansion takes.
H["crossq"] = """inline void CrossQ(Vec3f &r, const Vec3f *p, const Vec3f *q) {
    float qx = q->x;
    float qy = q->y;
    float qz = q->z;
    r.x = p->y * qz - p->z * qy;
    r.y = p->z * qx - p->x * qz;
    r.z = p->x * qy - p->y * qx;
}
"""
add("b2q", ["crossq"], [(B2, "        CrossQ(n, c, a);\n")])

# Nested inlines under -inline level=1: is an inline that calls an inline expanded?
H["abs2"] = """inline float Abs2(float x) {
    return Abs(x);
}
"""
add("nest", ["abs2"], [("Abs(n.x) <= eps &&", "Abs2(n.x) <= eps &&")])
H["maxabs"] = """inline float MaxAbs(const Vec3f *v) {
    return std::max(std::max(float(Abs(v->x)), float(Abs(v->y))), float(Abs(v->z)));
}
"""
add("nestmax", ["maxabs"], [("float mc = std::max(std::max(float(Abs(c->x)), float(Abs(c->y))), float(Abs(c->z)));", "float mc = MaxAbs(c);")])

# Where an expansion's float locals are numbered: Apart (W54G4r) defined before or after Abs.
H["apart"] = """inline bool Apart(const Vec3f *c, const Vec3f &n, const Vec3f *a, const Vec3f &ab) {
    float mx = c->y * n.z - c->z * n.y;
    float my = c->z * n.x - c->x * n.z;
    float mz = c->x * n.y - c->y * n.x;
    return (a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f;
}
"""
M1T = """    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;
    if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {
"""
add("apart_after", ["apart"], [(M1T, "    if (Apart(c, n, a, ab)) {\n")])
REPL["apart_before"] = [(OLD, OLD.replace(M1T, "    if (Apart(c, n, a, ab)) {\n")), ("/* The absolute value, inline. */", H["apart"] + "/* The absolute value, inline. */")]
