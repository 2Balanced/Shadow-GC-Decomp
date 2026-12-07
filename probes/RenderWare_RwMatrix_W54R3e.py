"""Wave 54 (R3): fn_8047E990: identity error shapes under `if (isNormal && isOrthogonal)`."""
exec(open("probes/RenderWare_RwMatrix_W54R3d.py").read().split("REPL = {")[0])
CHK = "    check = isNormal && isOrthogonal;\n    if (check) {\n"
BLK = CHK + """        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

""" + OLDI + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n"
def body(e):
    return "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n" + e + "}\n\n"
Z = """    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + (matrix->right.y - 0.0f) * (matrix->right.y - 0.0f);
    rightError = (matrix->right.z - 0.0f) * (matrix->right.z - 0.0f) + rightError;
    upError = (matrix->up.x - 0.0f) * (matrix->up.x - 0.0f) + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
    upError = (matrix->up.z - 0.0f) * (matrix->up.z - 0.0f) + upError;
    atError = (matrix->at.x - 0.0f) * (matrix->at.x - 0.0f) + (matrix->at.y - 0.0f) * (matrix->at.y - 0.0f);
    atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
    posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y;
    posError = matrix->pos.z * matrix->pos.z + posError;
    return rightError + upError + atError + posError;
"""
V = """    RwV3d d;
    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    d.x = matrix->right.x - 1.0f;
    d.y = matrix->right.y;
    d.z = matrix->right.z;
    rightError = R5Dot(&d, &d);
    d.x = matrix->up.x;
    d.y = matrix->up.y - 1.0f;
    d.z = matrix->up.z;
    upError = R5Dot(&d, &d);
    d.x = matrix->at.x;
    d.y = matrix->at.y;
    d.z = matrix->at.z - 1.0f;
    atError = R5Dot(&d, &d);
    posError = R5Dot(&matrix->pos, &matrix->pos);
    return rightError + upError + atError + posError;
"""
IFB = "    if (isNormal && isOrthogonal) {\n        isIdentity = tolerance->z >= R5IdentityError(matrix);\n    }\n"
IFB2 = "    if (isNormal && isOrthogonal && tolerance->z >= R5IdentityError(matrix)) {\n        isIdentity = 1;\n    }\n"
REPL = {}
for n, e in (("z", Z), ("v", V)):
    REPL[n + "_if"] = [(FN, body(e) + FN), (BLK, IFB)]
    REPL[n + "_and"] = [(FN, body(e) + FN), (BLK, IFB2)]
    REPL[n + "_chk"] = [(FN, body(e) + FN), (BLK, CHK + "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")]
