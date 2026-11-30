# Wave 43: the orthogonality error (fn_8047E750): the dot products' declaration and statement
# orders, as initialisers or assignments, and without locals.
import itertools
SCORE = ["fn_8047E750"]
SYMBOLS = {"fn_8047E750": "f32 fn_8047E750(const RwMatrix *matrix) {"}
E = {"u": "matrix->up.x * matrix->at.x + matrix->up.y * matrix->at.y + matrix->up.z * matrix->at.z",
     "a": "matrix->at.x * matrix->right.x + matrix->at.y * matrix->right.y + matrix->at.z * matrix->right.z",
     "r": "matrix->right.x * matrix->up.x + matrix->right.y * matrix->up.y + matrix->right.z * matrix->up.z"}
N = {"u": "upAt", "a": "atRight", "r": "rightUp"}
RET = "    return upAt * upAt + atRight * atRight + rightUp * rightUp;\n"
B = {}
for dperm in itertools.permutations("uar"):
    for sperm in itertools.permutations("uar"):
        decl = "".join("    f32 %s;\n" % N[k] for k in dperm)
        stm = "".join("    %s = %s;\n" % (N[k], E[k]) for k in sperm)
        B["d%s_s%s" % ("".join(dperm), "".join(sperm))] = decl + "\n" + stm + RET
    B["init_" + "".join(dperm)] = "".join("    f32 %s = %s;\n" % (N[k], E[k]) for k in dperm) + "\n" + RET
B["nolocals"] = "    return (%s) * (%s) + (%s) * (%s) + (%s) * (%s);\n" % (E["u"], E["u"], E["a"], E["a"], E["r"], E["r"])
BODIES = {"fn_8047E750": B}
XTRA = {"fn_8047E750": """static inline f32 R5Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}

"""}
P = {"u": "R5Dot(&matrix->up, &matrix->at)", "a": "R5Dot(&matrix->at, &matrix->right)", "r": "R5Dot(&matrix->right, &matrix->up)"}
for dperm in itertools.permutations("uar"):
    B["inl_" + "".join(dperm)] = "".join("    f32 %s = %s;\n" % (N[k], P[k]) for k in dperm) + "\n" + RET
B["inl_nolocals"] = "    return %s * %s + %s * %s + %s * %s;\n" % (P["u"], P["u"], P["a"], P["a"], P["r"], P["r"])
# axis pointers
B["axes"] = """    const RwV3d *right = &matrix->right;
    const RwV3d *up = &matrix->up;
    const RwV3d *at = &matrix->at;
    f32 upAt = up->x * at->x + up->y * at->y + up->z * at->z;
    f32 atRight = at->x * right->x + at->y * right->y + at->z * right->z;
    f32 rightUp = right->x * up->x + right->y * up->y + right->z * up->z;

""" + RET
