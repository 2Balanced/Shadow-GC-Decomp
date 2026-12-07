"""Wave 57 (R5): @N cost of fn_8047E990's parts (window between the .rodata and .data names)."""
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("RwMatrix *fn_8047E990(")
a = src.index("{\n", a) + 2
b = src.index("\n}\n", a) + 1
BODY = src[a:b]
DOT = src[src.index("static inline f32 R5Dot"):src.index("/* The squared length")]
LSQ = src[src.index("static inline f32 R5LengthSq"):src.index("/* The matrix module's own multiply")]
DM = "#define R5Dot(a, b) ((a)->x * (b)->x + (a)->y * (b)->y + (a)->z * (b)->z)\n\n"
LM = "#define R5LengthSq(v) ((v)->x * (v)->x + (v)->y * (v)->y + (v)->z * (v)->z)\n\n"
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
NORM_ONLY = MEAS_ONLY.replace("    isOrthogonal = tolerance->y >= fn_8047E750(matrix);\n", "    isOrthogonal = 0;\n")
REPL = {
 "triv": [(BODY, "    return matrix;\n")],
 "meas": [(BODY, MEAS_ONLY)],
 "norm": [(BODY, NORM_ONLY)],
 "measM": [(BODY, MEAS_ONLY), (DOT, DM), (LSQ, LM)],
 "normM": [(BODY, NORM_ONLY), (DOT, DM), (LSQ, LM)],
 "fullM": [(DOT, DM), (LSQ, LM)],
 "full": [],
}
a2 = src.index("static inline f32 R5IdentityError")
b2 = src.index("\n}\n", a2) + 3
IDOLD = src[a2:b2]
HEAD = IDOLD[:IDOLD.index("    x = matrix->up.x;")]
UP = IDOLD[IDOLD.index("    x = matrix->up.x;"):IDOLD.index("    x = matrix->at.x;")]
AT = IDOLD[IDOLD.index("    x = matrix->at.x;"):IDOLD.index("    x = right->x;")]
RI = IDOLD[IDOLD.index("    x = right->x;"):IDOLD.index("    {\n        f32 sqx = matrix->pos.x")]
RET = IDOLD[IDOLD.index("    return"):]
PXYZ = "    x = matrix->pos.x;\n    y = matrix->pos.y;\n    z = matrix->pos.z;\n"
P1 = PXYZ + "    posError = x * x + y * y + z * z;\n"
P2 = PXYZ + "    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        posError = sqx + sqy + sqz;\n    }\n"
M = [(DOT, DM), (LSQ, LM)]
REPL["iRUAp2"] = M + [(IDOLD, HEAD + RI + UP + AT + P2 + RET)]
REPL["iRUAp1"] = M + [(IDOLD, HEAD + RI + UP + AT + P1 + RET)]
# no block-local squares at all
def nosq(t):
    import re
    t = t.replace("    {\n        f32 sqx = x * x;\n        f32 sqz = z * z;\n\n        upError = sqx + (y - 1.0f) * (y - 1.0f) + sqz;\n    }\n", "    upError = x * x + (y - 1.0f) * (y - 1.0f) + z * z;\n")
    t = t.replace("    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n\n        atError = sqx + sqy + (z - 1.0f) * (z - 1.0f);\n    }\n", "    atError = x * x + y * y + (z - 1.0f) * (z - 1.0f);\n")
    t = t.replace("    {\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        rightError = (x - 1.0f) * (x - 1.0f) + sqy + sqz;\n    }\n", "    rightError = (x - 1.0f) * (x - 1.0f) + y * y + z * z;\n")
    return t
REPL["iRUAnosq"] = M + [(IDOLD, nosq(HEAD + RI + UP + AT + P1 + RET))]
