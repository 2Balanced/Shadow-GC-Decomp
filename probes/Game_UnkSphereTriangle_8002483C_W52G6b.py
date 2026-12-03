"""Wave 52 (agent G6): fn_80025E2C, operand orders of the second cross product (13 rows)."""
SCORE = ["fn_80025E2C"]
C2 = ["        n.x = c->y * a->z - c->z * a->y;\n", "        n.y = c->z * a->x - c->x * a->z;\n", "        n.z = c->x * a->y - c->y * a->x;\n"]
SW = ["        n.x = a->z * c->y - a->y * c->z;\n", "        n.y = a->x * c->z - a->z * c->x;\n", "        n.z = a->y * c->x - a->x * c->y;\n"]
REPL = {"cur": []}
import itertools
for mask in range(1, 8):
    REPL["sw%d" % mask] = [(C2[i], SW[i]) for i in range(3) if mask >> i & 1]
for p in itertools.permutations(range(3)):
    if p != (0, 1, 2):
        REPL["ord" + "".join(map(str, p))] = [("".join(C2), "".join(C2[i] for i in p))]
T0 = "    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n"
REPL["t0sw"] = [(T0, "    float t0 = -(mx * a->x + my * a->y + mz * a->z);\n")]
T1 = "    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n"
REPL["t1first"] = [(T0 + T1, T1 + T0)]
REPL["ca"] = [(T1, "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n")]
REPL["t0neg"] = [(T0, "    float t0 = a->x * mx + a->y * my + a->z * mz;\n    t0 = -t0;\n")]
