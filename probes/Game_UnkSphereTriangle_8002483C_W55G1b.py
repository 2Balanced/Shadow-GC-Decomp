"""Wave 55 (agent G1): fn_80025E2C written as vector macros would expand it: ab, n, m and ca as
Vec3f locals (declaration orders), eps reused or a block local, with and without the propagation
pragma.
Results: 47 rows at best (propagation off, the vectors' declaration order changes nothing); block
2's a->z then shares mc's register as in retail but every saved register is one off (colsim:
24 nodes wrong, greedy down to 2 after five renumberings)."""
import itertools, os, re
SCORE = ["fn_80025E2C"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "UnkSphereTriangle_8002483C.cpp")).read()
_m = re.search(r"#pragma opt_propagation off\r?\nextern \"C\" bool fn_80025E2C.*?#pragma opt_propagation reset\r?\n", _src, re.S)
OLD = _m.group(0)
NL = "\r\n" if "\r\n" in OLD else "\n"

HEAD = "extern \"C\" bool fn_80025E2C(const Vec3f *a, const Vec3f *b, const Vec3f *c, Vec3f *nearest) {\n"
MAX = """    float ma = std::max(std::max(float(Abs(a->x)), float(Abs(a->y))), float(Abs(a->z)));
    float mb = std::max(std::max(float(Abs(b->x)), float(Abs(b->y))), float(Abs(b->z)));
    float mc = std::max(std::max(float(Abs(c->x)), float(Abs(c->y))), float(Abs(c->z)));
"""
AB = "    ab.x = a->x + b->x;\n    ab.y = a->y + b->y;\n    ab.z = a->z + b->z;\n"
N1 = "    n.x = c->y * b->z - c->z * b->y;\n    n.y = c->z * b->x - c->x * b->z;\n    n.z = c->x * b->y - c->y * b->x;\n"
INNER = """        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
        EPS2
        if (Abs(n.x) <= E2 && Abs(n.y) <= E2 && Abs(n.z) <= E2) {
            float da = c->x * a->x + c->y * a->y + c->z * a->z;
            float dab = c->x * ab.x + c->y * ab.y + c->z * ab.z;
            float cc = c->x * c->x + c->y * c->y + c->z * c->z;
            if ((da < 0.0f && dab < 0.0f) || (cc < da && cc < dab)) {
                return false;
            }
            if (0.0f <= da && da <= cc) {
                if (nearest != 0) {
                    *nearest = *a;
                }
                return true;
            }
            if (0.0f <= dab && dab <= cc) {
                if (da < 0.0f) {
                    if (nearest != 0) {
                        nearest->x = 0.0f;
                        nearest->y = 0.0f;
                        nearest->z = 0.0f;
                    }
                    return true;
                }
                if (nearest != 0) {
                    *nearest = *c;
                }
                return true;
            }
            if (da < 0.0f) {
                if (nearest != 0) {
                    nearest->x = nearest->y = nearest->z = 0.0f;
                }
            } else if (nearest != 0) {
                *nearest = *c;
            }
            return true;
        }
    }
"""
TAIL = """    m.x = c->y * n.z - c->z * n.y;
    m.y = c->z * n.x - c->x * n.z;
    m.z = c->x * n.y - c->y * n.x;
    if ((a->x * m.x + a->y * m.y + a->z * m.z) * (ab.x * m.x + ab.y * m.y + ab.z * m.z) > 0.0f) {
        return false;
    }
    m.x = b->y * n.z - b->z * n.y;
    m.y = b->z * n.x - b->x * n.z;
    m.z = b->x * n.y - b->y * n.x;
CALATE    float t0 = -(a->x * m.x + a->y * m.y + a->z * m.z);
    float t1 = ca.x * m.x + ca.y * m.y + ca.z * m.z;
    if (t0 * t1 > 0.0f) {
        return false;
    }
    if (nearest != 0) {
        nearest->x = c->x * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->y = c->y * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->z = c->z * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
    }
    return true;
}
"""
CA = "    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n"


def body(order, eps, prag, maxfirst):
    decl = "".join("    Vec3f %s;\n" % v for v in order)
    s = HEAD + decl
    if maxfirst:
        s += MAX + AB
    else:
        s += AB + MAX
    s += N1
    s += "    float eps = 0.0001f * (mc * mb);\n"
    s += "    if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {\n"
    if eps:
        s += INNER.replace("EPS2", "eps = 0.0001f * (mc * ma);").replace("E2", "eps")
    else:
        s += INNER.replace("EPS2", "float eps2 = 0.0001f * (mc * ma);").replace("E2", "eps2")
    s += TAIL.replace("CALATE", CA)
    if prag:
        s = "#pragma opt_propagation off\n" + s + "#pragma opt_propagation reset\n"
    return s.replace("\n", NL)


REPL = {"cur": []}
for order in itertools.permutations(["ab", "n", "m", "ca"]):
    for eps, prag, mf in itertools.product(range(2), range(2), range(2)):
        REPL["%s_e%d_p%d_m%d" % ("".join(o[0] if o != "ca" else "C" for o in order), eps, prag, mf)] = [(OLD, body(order, eps, prag, mf))]
