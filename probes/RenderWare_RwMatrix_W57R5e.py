"""Wave 57 (R5): fn_8047E990 identity shapes on top of R5Dot-after-fn_8047E298 (H): @N, order, rows."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5d.py", encoding="utf-8").read().split("REPL = {")[0])
a3 = src.index("/* The identity flag")
b3 = src.index("\n}\n", a3) + 3
ISID = src[a3:b3]
c3 = src.index("RwMatrix *fn_8047E990(")
c3 = src.index("{\n", c3) + 2
d3 = src.index("\n}\n", c3) + 1
BODY = src[c3:d3]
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
    RwBool check;
    u32 flags;

    if (tolerance == 0) {
        tolerance = &R5MATRIXGLOBAL->tolerance;
    }
    isNormal = tolerance->x >= fn_8047E7A8(matrix);
    isOrthogonal = tolerance->y >= fn_8047E750(matrix);
"""
FL = {
 "F1": [],
 "F2": [(ISID, ""), (BODY, PRE + "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n" + FLAGS3)],
 "F3": [(ISID, ""), (BODY, PRE + "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n" + FLAGS3)],
}
def ident(body):
    return "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n" + body + "}\n"
XYZ = "    f32 x;\n    f32 y;\n    f32 z;\n"
def ld(base):
    return "    x = %sx;\n    y = %sy;\n    z = %sz;\n" % (base, base, base)
ER = {
 "E1": IDOLD.replace(HEAD + UP + AT + RI, HEAD + RI + UP + AT).replace(IDOLD[IDOLD.index("    {\n        f32 sqx = matrix->pos.x"):IDOLD.index("    return")], P2),
 # accumulator, no named squares
 "E2": ident(XYZ + "    f32 error;\n\n" + ld("matrix->right.") + "    error = (x - 1.0f) * (x - 1.0f) + y * y + z * z;\n" + ld("matrix->up.") + "    error += x * x + (y - 1.0f) * (y - 1.0f) + z * z;\n" + ld("matrix->at.") + "    error += x * x + y * y + (z - 1.0f) * (z - 1.0f);\n" + ld("matrix->pos.") + "    error += x * x + y * y + z * z;\n    return error;\n"),
 # four errors, no named squares
 "E3": ident(XYZ + "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n" + ld("matrix->right.") + "    rightError = (x - 1.0f) * (x - 1.0f) + y * y + z * z;\n" + ld("matrix->up.") + "    upError = x * x + (y - 1.0f) * (y - 1.0f) + z * z;\n" + ld("matrix->at.") + "    atError = x * x + y * y + (z - 1.0f) * (z - 1.0f);\n" + ld("matrix->pos.") + "    posError = x * x + y * y + z * z;\n    return rightError + upError + atError + posError;\n"),
 # x - 1 stored back
 "E4": ident(XYZ + "    f32 error;\n\n" + ld("matrix->right.") + "    x -= 1.0f;\n    error = x * x + y * y + z * z;\n" + ld("matrix->up.") + "    y -= 1.0f;\n    error += x * x + y * y + z * z;\n" + ld("matrix->at.") + "    z -= 1.0f;\n    error += x * x + y * y + z * z;\n" + ld("matrix->pos.") + "    error += x * x + y * y + z * z;\n    return error;\n"),
 "E5": ident(XYZ + "    f32 error;\n\n" + "    x = matrix->right.x - 1.0f;\n    y = matrix->right.y;\n    z = matrix->right.z;\n    error = x * x + y * y + z * z;\n    x = matrix->up.x;\n    y = matrix->up.y - 1.0f;\n    z = matrix->up.z;\n    error += x * x + y * y + z * z;\n    x = matrix->at.x;\n    y = matrix->at.y;\n    z = matrix->at.z - 1.0f;\n    error += x * x + y * y + z * z;\n" + ld("matrix->pos.") + "    error += x * x + y * y + z * z;\n    return error;\n"),
}
REPL = {}
for fn, fr in FL.items():
    for en, eb in ER.items():
        REPL[fn + en] = H + [(IDOLD, eb)] + fr
