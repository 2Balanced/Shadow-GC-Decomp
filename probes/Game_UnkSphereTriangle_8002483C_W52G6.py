"""Wave 52 (agent G6): fn_80025E2C float registers after the tail and eps fixes (17 rows)."""
import itertools
SCORE = ["fn_80025E2C"]
DECL = "    Vec3f n;\n    float mz;\n    float my;\n    float mx;\n"
REPL = {"cur": []}
for p in itertools.permutations(["mx", "my", "mz"]):
    REPL["d_" + "".join(x[1] for x in p)] = [(DECL, "    Vec3f n;\n" + "".join("    float %s;\n" % x for x in p))]
    REPL["dn_" + "".join(x[1] for x in p)] = [(DECL, "".join("    float %s;\n" % x for x in p) + "    Vec3f n;\n")]
M2 = "    mx = b->y * n.z - b->z * n.y;\n    my = b->z * n.x - b->x * n.z;\n    mz = b->x * n.y - b->y * n.x;\n    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n    if (t0 * t1"
M2n = "    float kx = b->y * n.z - b->z * n.y;\n    float ky = b->z * n.x - b->x * n.z;\n    float kz = b->x * n.y - b->y * n.x;\n    float t0 = -(a->x * kx + a->y * ky + a->z * kz);\n    float t1 = (c->x - a->x) * kx + (c->y - a->y) * ky + (c->z - a->z) * kz;\n    if (t0 * t1"
REPL["m2sep"] = [(M2, M2n)]
M2z = M2n.replace("    float kx = b->y * n.z - b->z * n.y;\n    float ky = b->z * n.x - b->x * n.z;\n    float kz = b->x * n.y - b->y * n.x;\n",
                  "    float kz = b->x * n.y - b->y * n.x;\n    float ky = b->z * n.x - b->x * n.z;\n    float kx = b->y * n.z - b->z * n.y;\n")
for k in list(REPL):
    if k != "cur" and k != "m2sep":
        del REPL[k]
C2 = "        n.x = c->y * a->z - c->z * a->y;\n        n.y = c->z * a->x - c->x * a->z;\n        n.z = c->x * a->y - c->y * a->x;\n        eps = 0.0001f * (mc * ma);\n"
REPL["c2_cross_inline"] = [(C2, "        Cross(n, *c, *a);\n        eps = 0.0001f * (mc * ma);\n"),
    ("/* The absolute value, inline. */", "inline void Cross(Vec3f &n, const Vec3f &u, const Vec3f &v) {\n    n.x = u.y * v.z - u.z * v.y;\n    n.y = u.z * v.x - u.x * v.z;\n    n.z = u.x * v.y - u.y * v.x;\n}\n/* The absolute value, inline. */")]
REPL["c2_epsfirst_decl"] = [(C2, "        float eps2;\n        n.x = c->y * a->z - c->z * a->y;\n        n.y = c->z * a->x - c->x * a->z;\n        n.z = c->x * a->y - c->y * a->x;\n        eps2 = 0.0001f * (mc * ma);\n"),
    ("        if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {\n            float da", "        if (Abs(n.x) <= eps2 && Abs(n.y) <= eps2 && Abs(n.z) <= eps2) {\n            float da")]
REPL["c2_eps2local"] = [(C2, "        n.x = c->y * a->z - c->z * a->y;\n        n.y = c->z * a->x - c->x * a->z;\n        n.z = c->x * a->y - c->y * a->x;\n        float eps2 = 0.0001f * (mc * ma);\n"),
    ("        if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {\n            float da", "        if (Abs(n.x) <= eps2 && Abs(n.y) <= eps2 && Abs(n.z) <= eps2) {\n            float da")]
REPL["c2_avars"] = [(C2, "        float az = a->z;\n        float ay = a->y;\n        float ax = a->x;\n        n.x = c->y * az - c->z * ay;\n        n.y = c->z * ax - c->x * az;\n        n.z = c->x * ay - c->y * ax;\n        eps = 0.0001f * (mc * ma);\n")]
