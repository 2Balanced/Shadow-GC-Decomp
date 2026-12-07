"""Wave 56 (agent G1): fn_80025E2C. colsim on the traced graph (build/t searches): retail's three
float registers need my, block 2's a->y, mc, mz and block 2's a->z numbered above the struct
fields (the band of an expanded inline's locals), in the order a->z/mz < mc < a->y < my, with mx,
block 3's a->y and the eps values where they are; no declaration order, no 1-2 renumberings among
v37-v54 and no added coalesced neighbours (1-2 nodes, 1-6 each) reach them. These variants put the
cross products' operands and results into expanded inlines."""
import os, re
SCORE = ["fn_80025E2C"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "UnkSphereTriangle_8002483C.cpp")).read()
_m = re.search(r"#pragma opt_propagation off\r?\nextern \"C\" bool fn_80025E2C.*?#pragma opt_propagation reset\r?\n", _src, re.S)
OLD = _m.group(0).replace("\r\n", "\n")
B2 = """        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
"""
M1 = """    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;
"""
HELP = {
 # cross product with the second operand's components as the inline's locals
 "crossq": """inline void CrossQ(Vec3f &r, const Vec3f *p, const Vec3f *q) {
    float qx = q->x;
    float qy = q->y;
    float qz = q->z;
    r.x = p->y * qz - p->z * qy;
    r.y = p->z * qx - p->x * qz;
    r.z = p->x * qy - p->y * qx;
}
""",
}
REPL = {"cur": []}
def add(name, helpers, reps):
    new = OLD
    for a, b in reps:
        assert a in new, (name, a)
        new = new.replace(a, b, 1)
    REPL[name] = [(OLD, "".join(HELP[h] for h in helpers) + new)]
add("b2q", ["crossq"], [(B2, "        CrossQ(n, c, a);\n")])

# the statement orders of block 2's cross product and of the first m (36 variants)
import itertools
B2L = B2.splitlines(True)
M1L = M1.splitlines(True)
REPL = {"cur": []}
for p2 in itertools.permutations(range(3)):
    for p3 in itertools.permutations(range(3)):
        if p2 == (0, 1, 2) and p3 == (0, 1, 2):
            continue
        add("o%s_%s" % ("".join(map(str, p2)), "".join(map(str, p3))), [],
            [(B2, "".join(B2L[i] for i in p2)), (M1, "".join(M1L[i] for i in p3))])

# the three maxima through an inline (their results numbered as an expansion's)
HELP["maxabs"] = """inline float MaxAbs(const Vec3f *v) {
    return std::max(std::max(float(Abs(v->x)), float(Abs(v->y))), float(Abs(v->z)));
}
"""
HELP["maxabs2"] = """inline float MaxAbs(const Vec3f *v) {
    float m = std::max(std::max(float(Abs(v->x)), float(Abs(v->y))), float(Abs(v->z)));
    return m;
}
"""
MA = "    float ma = std::max(std::max(float(Abs(a->x)), float(Abs(a->y))), float(Abs(a->z)));\n"
MB = "    float mb = std::max(std::max(float(Abs(b->x)), float(Abs(b->y))), float(Abs(b->z)));\n"
MC = "    float mc = std::max(std::max(float(Abs(c->x)), float(Abs(c->y))), float(Abs(c->z)));\n"
REPL = {"cur": []}
for h in ("maxabs", "maxabs2"):
    add(h + "_all", [h], [(MA, "    float ma = MaxAbs(a);\n"), (MB, "    float mb = MaxAbs(b);\n"), (MC, "    float mc = MaxAbs(c);\n")])
    add(h + "_c", [h], [(MC, "    float mc = MaxAbs(c);\n")])
    add(h + "_all_np", [h], [(MA, "    float ma = MaxAbs(a);\n"), (MB, "    float mb = MaxAbs(b);\n"), (MC, "    float mc = MaxAbs(c);\n"),
                              ("#pragma opt_propagation off\n", ""), ("#pragma opt_propagation reset\n", "")])

# block 2's a->y and a->z in the first m's variables (retail: a->y and my share f28, a->z and mz
# f27), with lifetimes off so a variable keeps one register; the second m in its own variables
B2V = """        my = a->y;
        mz = a->z;
        n.x = c->y * mz - c->z * my;
        n.y = c->z * a->x - c->x * mz;
        n.z = c->x * my - c->y * a->x;
"""
M2 = """    mx = b->y * n.z - b->z * n.y;
    my = b->z * n.x - b->x * n.z;
    mz = b->x * n.y - b->y * n.x;
    float t0 = -(a->x * mx + a->y * my + a->z * mz);
    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;
"""
M2B = """    float wx = b->y * n.z - b->z * n.y;
    float wy = b->z * n.x - b->x * n.z;
    float wz = b->x * n.y - b->y * n.x;
    float t0 = -(a->x * wx + a->y * wy + a->z * wz);
    float t1 = (c->x - a->x) * wx + (c->y - a->y) * wy + (c->z - a->z) * wz;
"""
P = "#pragma opt_propagation off\n"
REPL = {"cur": []}
add("lt_b2v", [], [(B2, B2V), (P, P + "#pragma opt_lifetimes off\n"), ("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")])
add("lt_b2v_m2", [], [(B2, B2V), (M2, M2B), (P, P + "#pragma opt_lifetimes off\n"), ("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")])
add("b2v", [], [(B2, B2V)])
add("b2v_m2", [], [(B2, B2V), (M2, M2B)])
