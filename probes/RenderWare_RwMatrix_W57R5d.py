"""Wave 57 (R5): the squared length as R5Dot(v, v), R5Dot defined after fn_8047E298 (@N windows)."""
SCORE = ["fn_8047E750", "fn_8047E7A8", "fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
DOT = src[src.index("/* RwV3dDotProduct."):src.index("/* The squared length")]
LSQ = src[src.index("/* The squared length"):src.index("/* The matrix module's own multiply")]
E704 = "/* The determinant of the rotation part. */\n"
a2 = src.index("static inline f32 R5IdentityError")
b2 = src.index("\n}\n", a2) + 3
IDOLD = src[a2:b2]
HEAD = IDOLD[:IDOLD.index("    x = matrix->up.x;")]
UP = IDOLD[IDOLD.index("    x = matrix->up.x;"):IDOLD.index("    x = matrix->at.x;")]
AT = IDOLD[IDOLD.index("    x = matrix->at.x;"):IDOLD.index("    x = right->x;")]
RI = IDOLD[IDOLD.index("    x = right->x;"):IDOLD.index("    {\n        f32 sqx = matrix->pos.x")]
RET = IDOLD[IDOLD.index("    return"):]
PXYZ = "    x = matrix->pos.x;\n    y = matrix->pos.y;\n    z = matrix->pos.z;\n"
P2 = PXYZ + "    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        posError = sqx + sqy + sqz;\n    }\n"
H = [(DOT, ""), (LSQ, ""), (E704, DOT + E704),
     ("R5LengthSq(&matrix->right)", "R5Dot(&matrix->right, &matrix->right)"),
     ("R5LengthSq(&matrix->up)", "R5Dot(&matrix->up, &matrix->up)"),
     ("R5LengthSq(&matrix->at)", "R5Dot(&matrix->at, &matrix->at)")]
REPL = {
 "H": H,
 "H_RUAp2": H + [(IDOLD, HEAD + RI + UP + AT + P2 + RET)],
}
a3 = src.index("/* The identity flag")
b3 = src.index("\n}\n", a3) + 3
ISID = src[a3:b3]
c3 = src.index("RwMatrix *fn_8047E990(")
c3 = src.index("{\n", c3) + 2
d3 = src.index("\n}\n", c3) + 1
BODY = src[c3:d3]
MEAS_ONLY = """    RwBool isNormal;
    RwBool isOrthogonal;
    u32 flags;

    if (tolerance == 0) {
        tolerance = &R5MATRIXGLOBAL->tolerance;
    }
    isNormal = tolerance->x >= fn_8047E7A8(matrix);
    isOrthogonal = tolerance->y >= fn_8047E750(matrix);
    flags = matrix->flags;
    flags = isNormal ? (flags | 1) : (flags & ~1);
    flags = isOrthogonal ? (flags | 2) : (flags & ~2);
    matrix->flags = flags;
    return matrix;
"""
REPL["H_meas"] = H + [(BODY, MEAS_ONLY)]
def ident(body):
    return "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n" + body + "}\n"
REPL["H_S1"] = H + [(IDOLD, ident("""    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y + matrix->right.z * matrix->right.z;
    upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f) + matrix->up.z * matrix->up.z;
    atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y + (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f);
    posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y + matrix->pos.z * matrix->pos.z;
    return rightError + upError + atError + posError;
"""))]
REPL["H_S2"] = H + [(IDOLD, ident("""    const RwV3d *right = &matrix->right;
    f32 x;
    f32 y;
    f32 z;
    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    x = right->x;
    y = right->y;
    z = right->z;
    rightError = (x - 1.0f) * (x - 1.0f) + y * y + z * z;
    x = matrix->up.x;
    y = matrix->up.y;
    z = matrix->up.z;
    upError = x * x + (y - 1.0f) * (y - 1.0f) + z * z;
    x = matrix->at.x;
    y = matrix->at.y;
    z = matrix->at.z;
    atError = x * x + y * y + (z - 1.0f) * (z - 1.0f);
    x = matrix->pos.x;
    y = matrix->pos.y;
    z = matrix->pos.z;
    posError = x * x + y * y + z * z;
    return rightError + upError + atError + posError;
"""))]
FLAGS3 = """    flags = matrix->flags;
    flags = isNormal ? (flags | 1) : (flags & ~1);
    flags = isOrthogonal ? (flags | 2) : (flags & ~2);
    flags = isIdentity ? (flags | 0x20000) : (flags & ~0x20000);
    matrix->flags = flags;
    return matrix;
"""
PRE = """    RwBool isIdentity;
    RwBool isNormal;
    RwBool isOrthogonal;
    u32 flags;

    if (tolerance == 0) {
        tolerance = &R5MATRIXGLOBAL->tolerance;
    }
    isNormal = tolerance->x >= fn_8047E7A8(matrix);
    isOrthogonal = tolerance->y >= fn_8047E750(matrix);
"""
REPL["K1"] = H + [(BODY, PRE + "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= matrix->pos.x) {\n            isIdentity = 1;\n        }\n    }\n" + FLAGS3)]
REPL["K2"] = H + [(IDOLD, ident("    return matrix->pos.x;\n")), (BODY, PRE + "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n" + FLAGS3)]
REPL["K3"] = H + [(IDOLD, ident("    return matrix->pos.x;\n"))]
REPL["K4"] = H + [(IDOLD, ident("    f32 e;\n\n    e = matrix->pos.x;\n    return e;\n")), (BODY, PRE + "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n" + FLAGS3)]
