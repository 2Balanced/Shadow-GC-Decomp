# Wave 42: RwMatrix fn_8047E750 (the orthogonality error): statement and declaration orders of the
# three dot products, and the return's term order.
import itertools
SYMBOLS = {"fn_8047E750": "f32 fn_8047E750(const RwMatrix *matrix) {"}
DOT = {"u": ("upAt", "matrix->up.x * matrix->at.x + matrix->up.y * matrix->at.y + matrix->up.z * matrix->at.z"),
       "a": ("atRight", "matrix->at.x * matrix->right.x + matrix->at.y * matrix->right.y + matrix->at.z * matrix->right.z"),
       "r": ("rightUp", "matrix->right.x * matrix->up.x + matrix->right.y * matrix->up.y + matrix->right.z * matrix->up.z")}
B = {}
for decl in itertools.permutations("uar"):
    for stmt in itertools.permutations("uar"):
        body = "".join("    f32 %s;\n" % DOT[k][0] for k in decl) + "\n" + "".join(
            "    %s = %s;\n" % DOT[k] for k in stmt) + "\n    return upAt * upAt + atRight * atRight + rightUp * rightUp;\n"
        B["d%s_s%s" % ("".join(decl), "".join(stmt))] = body
BODIES = {"fn_8047E750": B}
