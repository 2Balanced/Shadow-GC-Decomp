"""Wave 55 (agent G1): fn_80025E2C with c - a as a named Vec3f (ca): retail's operand order in t1
(sub, m); combined with the m form, t0's form, the eps form and the propagation pragma.
Results: ca after t0 with float m (ca0_t0_p1_e0) 27 rows, retail's operand order in t1 but more
float registers off (autowant/colsim: ca.x as a late temporary and t0's partial sum as a low node
leave the old three, a->z, a->y and my); eps reused 31; ca before t0 or at the top 39; t0 = -t0
43; without the pragma 52 and more; m as a Vec3f (v*) 48, 92 without the pragma."""
import itertools
SCORE = ["fn_80025E2C"]
T0 = "    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n"
T1 = "    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n"
CA = "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n"
T1CA = "    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n"
T0NEG = "    float t0 = a->x * mx + a->y * my + a->z * mz;\n    t0 = -t0;\n"
P = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
R = "#pragma opt_propagation reset\n"
MDECL = "    Vec3f n;\n    float mz;\n    float my;\n    float mx;\n"
E2 = "        float eps2 = 0.0001f * (mc * ma);\n        if (Abs(n.x) <= eps2 && Abs(n.y) <= eps2 && Abs(n.z) <= eps2) {\n"
E2R = "        eps = 0.0001f * (mc * ma);\n        if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {\n"
M2 = "    mx = b->y * n.z - b->z * n.y;\n    my = b->z * n.x - b->x * n.z;\n    mz = b->x * n.y - b->y * n.x;\n"


def mk(capos, t0, mform, prag, eps):
    r = []
    t0s = T0NEG if t0 else T0
    if capos == 0:  # after t0, before t1
        r.append((T0 + T1, t0s + CA + T1CA))
    elif capos == 1:  # before t0
        r.append((T0 + T1, CA + t0s + T1CA))
    else:  # declared at the top, assigned before t0
        r.append((MDECL, MDECL + "    Vec3f ca;\n"))
        r.append((T0 + T1, CA.replace("    Vec3f ca;\n", "") + t0s + T1CA))
    if not prag:
        r += [(P, "extern \"C\" bool fn_80025E2C"), (R, "")]
    if eps:
        r.append((E2, E2R))
    return r, mform


REPL = {"cur": []}
for capos, t0, prag, eps in itertools.product(range(3), range(2), range(2), range(2)):
    r, _ = mk(capos, t0, 0, prag, eps)
    REPL["ca%d_t%d_p%d_e%d" % (capos, t0, prag, eps)] = r

# m as a Vec3f (declared where the floats were, or at its first assignment)
M1 = ("    mx = c->y * n.z - c->z * n.y;\n    my = c->z * n.x - c->x * n.z;\n    mz = c->x * n.y - c->y * n.x;\n"
      "    if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {\n")


def vm(s):
    return s.replace("mx", "m.x").replace("my", "m.y").replace("mz", "m.z")


for name, decl, first in (("vtop", "    Vec3f n;\n    Vec3f m;\n", ""), ("vlate", "    Vec3f n;\n", "    Vec3f m;\n"),
                          ("vtop2", "    Vec3f m;\n    Vec3f n;\n", "")):
    for e in range(2):
        r = [(MDECL, decl), (M1, first + vm(M1)), (M2, vm(M2)), (T0 + T1, vm(T0) + CA + vm(T1CA))]
        if e:
            r.append((E2, E2R))
        REPL["%s_e%d" % (name, e)] = r
        REPL["%s_e%d_np" % (name, e)] = r + [(P, "extern \"C\" bool fn_80025E2C"), (R, "")]
