# Wave 43: the unit-length error (fn_8047E7A8) through inline squared-length helpers, in the
# statement and declaration orders of the three axes.
import itertools
SCORE = ["fn_8047E7A8"]
SYMBOLS = {"fn_8047E7A8": "f32 fn_8047E7A8(const RwMatrix *matrix) {"}
HELPERS = {
 "h1": """static inline f32 R5LengthSq(const RwV3d *v) {
    RwV3d sq;

    sq.x = v->x * v->x;
    sq.y = v->y * v->y;
    sq.z = v->z * v->z;
    return sq.x + sq.y + sq.z;
}

""",
 "h2": """static inline f32 R5LengthSq(const RwV3d *v) {
    f32 x = v->x * v->x;
    f32 y = v->y * v->y;
    f32 z = v->z * v->z;

    return x + y + z;
}

""",
 "h3": """static inline f32 R5LengthSq(const RwV3d *v) {
    RwV3d sq;

    sq.x = v->x * v->x;
    sq.y = v->y * v->y;
    sq.z = v->z * v->z;
    return sq.z + (sq.x + sq.y);
}

""",
}
N = {"r": "rightError", "u": "upError", "a": "atError"}
V = {"r": "&matrix->right", "u": "&matrix->up", "a": "&matrix->at"}
RET = "    return rightError * rightError + upError * upError + atError * atError;\n"
B = {}
X = {}
for dperm in itertools.permutations("rua"):
    for sperm in itertools.permutations("rua"):
        decl = "".join("    f32 %s;\n" % N[k] for k in dperm)
        stm = "".join("    %s = R5LengthSq(%s) - 1.0f;\n" % (N[k], V[k]) for k in sperm)
        B["d%s_s%s" % ("".join(dperm), "".join(sperm))] = decl + "\n" + stm + RET
BODIES = {"fn_8047E7A8": B}
XTRA = {"fn_8047E7A8": HELPERS["h1"]}
