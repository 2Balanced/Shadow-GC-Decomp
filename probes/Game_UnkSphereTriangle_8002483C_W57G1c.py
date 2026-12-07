"""Wave 57 (agent G1): fn_80025E2C written after fn_800259C0's statements (its out-of-line twin).
Results (the tables below are reassigned in turn; each REPL block was run on its own):
- m as a Vec3f, s0 named for the first dot (v110000): 10 rows, block 2's a->y/a->z and m.y right;
  every other combination of m as Vec3f, s0, t0 negated in place, ca named, eps reused and no
  propagation pragma: 17 to 92 rows.
- eps declared after ab as in fn_800259C0 (e00/e10, reused or not): 3 rows (t1's three products
  come out (m, c - a)); with ca named 20.
- t1 spelled m * (c - a): 3; ca as a Vec3f before t0, by constructor, with t0 = -t0: 20 to 28; t1
  through an inline DotR of a temporary or of ca: 24 to 31; t1 negated (a - c): 6.
- the second cross product written out in t0 and t1 (m2e) or in t1 only (m2e_t1): 0 rows. Then:
  without the propagation pragma 89, the nearest point through Abs() 9, the maxima without the
  float() casts 0 (kept: the plain form)."""
import itertools, os, re
SCORE = ["fn_80025E2C"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "UnkSphereTriangle_8002483C.cpp")).read()
_m = re.search(r"#pragma opt_propagation off\r?\nextern \"C\" bool fn_80025E2C.*?#pragma opt_propagation reset\r?\n", _src, re.S)
OLD = _m.group(0).replace("\r\n", "\n")
MDECL = "    Vec3f n;\n    float mz;\n    float my;\n    float mx;\n"
M1 = """    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;
    if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {
"""
M2 = """    mx = b->y * n.z - b->z * n.y;
    my = b->z * n.x - b->x * n.z;
    mz = b->x * n.y - b->y * n.x;
    float t0 = -(a->x * mx + a->y * my + a->z * mz);
    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;
"""
E2 = "        float eps2 = 0.0001f * (mc * ma);\n        if (Abs(n.x) <= eps2 && Abs(n.y) <= eps2 && Abs(n.z) <= eps2) {\n"
E2R = "        eps = 0.0001f * (mc * ma);\n        if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {\n"
P = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
R = "#pragma opt_propagation reset\n"
REPL = {"cur": []}
for vm, s0, t0n, ca, er, np in itertools.product(range(2), repeat=6):
    if not (vm or s0 or t0n or ca or er or np):
        continue
    def M(s):
        return s.replace("mx", "m.x").replace("my", "m.y").replace("mz", "m.z") if vm else s
    r = []
    first = ""
    if vm:
        r.append((MDECL, "    Vec3f n;\n"))
        first = "    Vec3f m;\n"
    m1 = M(M1)
    if s0:
        m1 = m1.replace("    if ((a->x", "    float s0 = a->x").replace(") * (ab.x", ";\n    if (s0 * (ab.x")
        m1 = M(m1.replace("    float s0 = a->x * mx + a->y * my + a->z * mz;", "    float s0 = a->x * mx + a->y * my + a->z * mz;")) if False else m1
    r.append((M1, first + m1))
    m2 = M(M2)
    if ca:
        m2 = m2.replace(M("    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n"),
                        "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n" + M("    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n"))
        if not t0n:
            pass
    if t0n:
        m2 = m2.replace(M("    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n"), M("    float t0 = a->x * mx + a->y * my + a->z * mz;\n    t0 = -t0;\n"))
    r.append((M2, m2))
    if er:
        r.append((E2, E2R))
    if np:
        r += [(P, "extern \"C\" bool fn_80025E2C"), (R, "")]
    REPL["v%d%d%d%d%d%d" % (vm, s0, t0n, ca, er, np)] = r

# From v110000 (10 rows; colsim: eps wants an index above mc's): eps declared after ab as in
# fn_800259C0, reused for the second tolerance or not; ca named or not.
base = REPL["v110000"]
EPS1 = "    float eps = 0.0001f * (mc * mb);\n"
ABD = "    ab.z = a->z + b->z;\n"
REPL = {"cur": [], "v110000": base}
for er in range(2):
    for ca in range(2):
        r = list(base) + [(ABD, ABD + "    float eps;\n"), (EPS1, "    eps = 0.0001f * (mc * mb);\n")]
        if er:
            r.append((E2, E2R))
        if ca:
            r.append(("    float t1 = (c->x - a->x) * m.x + (c->y - a->y) * m.y + (c->z - a->z) * m.z;\n",
                      "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n"))
        REPL["e%d%d" % (er, ca)] = r

# From e10 (3 rows: t1's three products have m first): spellings of t1 and the place of ca.
e10 = REPL["e10"]
T0 = "    float t0 = -(a->x * m.x + a->y * m.y + a->z * m.z);\n"
T1 = "    float t1 = (c->x - a->x) * m.x + (c->y - a->y) * m.y + (c->z - a->z) * m.z;\n"
CA = "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n"
T0N = "    float t0 = a->x * m.x + a->y * m.y + a->z * m.z;\n    t0 = -t0;\n"
REPL = {"e10": e10}
REPL["t1m"] = e10 + [(T1, "    float t1 = m.x * (c->x - a->x) + m.y * (c->y - a->y) + m.z * (c->z - a->z);\n")]
REPL["ca_before"] = e10 + [(T0 + T1, CA + T0 + "    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n")]
REPL["ca_before_t0n"] = e10 + [(T0 + T1, CA + T0N + "    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n")]
REPL["ca_after_t0n"] = e10 + [(T0 + T1, T0N + CA + "    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n")]
REPL["ca_ctor"] = e10 + [(T0 + T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n" + T0 + "    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n")]
REPL["ca_ctor_t0n"] = e10 + [(T0 + T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n" + T0N + "    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;\n")]
REPL["t1neg"] = e10 + [(T1, "    float t1 = -((a->x - c->x) * m.x + (a->y - c->y) * m.y + (a->z - c->z) * m.z);\n")]
REPL["t0n"] = e10 + [(T0, T0N)]

# t1 through a dot product of a temporary (colsim on ca_before: ca.x wanted as a late temporary).
DOTR = """inline float DotR(const Vec3f &p, const Vec3f &q) {
    return p.x * q.x + p.y * q.y + p.z * q.z;
}
"""
FN = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
def wh(r, h):
    return r + [(FN, h + FN)]
REPL = {"e10": e10}
REPL["dot_tmp"] = wh(e10 + [(T1, "    float t1 = DotR(Vec3f(c->x - a->x, c->y - a->y, c->z - a->z), m);\n")], DOTR)
REPL["dot_ca"] = wh(e10 + [(T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n    float t1 = DotR(ca, m);\n")], DOTR)
REPL["dot_ca_b"] = wh(e10 + [(T0 + T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n" + T0 + "    float t1 = DotR(ca, m);\n")], DOTR)
REPL["dot_both"] = wh(e10 + [(T0 + T1, "    float t0 = -DotR(*a, m);\n    float t1 = DotR(Vec3f(c->x - a->x, c->y - a->y, c->z - a->z), m);\n")], DOTR)
REPL["dot_both_ca"] = wh(e10 + [(T0 + T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n    float t0 = -DotR(*a, m);\n    float t1 = DotR(ca, m);\n")], DOTR)
REPL["dot_both_ca_n"] = wh(e10 + [(T0 + T1, "    Vec3f ca(c->x - a->x, c->y - a->y, c->z - a->z);\n    float t0 = DotR(*a, m);\n    t0 = -t0;\n    float t1 = DotR(ca, m);\n")], DOTR)

# t1's operands come out (m, c - a): GC/2.7 puts a leaf before an expression in a product. Retail
# has (c - a, m), as if m were an expression too: the second cross product written into t0 and
# t1 (its components then common subexpressions).
M2E = """    m.x = b->y * n.z - b->z * n.y;
    m.y = b->z * n.x - b->x * n.z;
    m.z = b->x * n.y - b->y * n.x;
"""
CX, CY, CZ = "(b->y * n.z - b->z * n.y)", "(b->z * n.x - b->x * n.z)", "(b->x * n.y - b->y * n.x)"
T0E = "    float t0 = -(a->x * %s + a->y * %s + a->z * %s);\n" % (CX, CY, CZ)
T1E = "    float t1 = (c->x - a->x) * %s + (c->y - a->y) * %s + (c->z - a->z) * %s;\n" % (CX, CY, CZ)
REPL = {"e10": e10}
REPL["m2e"] = e10 + [(M2E + T0 + T1, T0E + T1E)]
REPL["m2e_t1"] = e10 + [(T1, T1E)]

# m2e (0 rows): which of the older levers it still needs.
m2e = REPL["m2e"]
REPL = {"m2e": m2e}
REPL["m2e_np"] = m2e + [(P, "extern \"C\" bool fn_80025E2C"), (R, "")]
def absplain(r):
    out = []
    for o, n_ in r:
        out.append((o, n_))
    return out
NEAR = """        nearest->x = c->x * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->y = c->y * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->z = c->z * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
"""
REPL["m2e_nearabs"] = m2e + [(NEAR, """        nearest->x = c->x * Abs(t0 / (t0 - t1));
        nearest->y = c->y * Abs(t0 / (t0 - t1));
        nearest->z = c->z * Abs(t0 / (t0 - t1));
""")]
MAXS = [("    float %s = std::max(std::max(float(Abs(%s->x)), float(Abs(%s->y))), float(Abs(%s->z)));\n" % (v, p, p, p),
         "    float %s = std::max(std::max(Abs(%s->x), Abs(%s->y)), Abs(%s->z));\n" % (v, p, p, p)) for v, p in (("ma", "a"), ("mb", "b"), ("mc", "c"))]
REPL["m2e_maxplain"] = m2e + MAXS
