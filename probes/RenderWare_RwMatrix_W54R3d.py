"""Wave 54 (R3): fn_8047E990 (RwMatrixOptimize): the identity error's loads shared with the measures."""
SCORE = ["fn_8047E990"]
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
OLDI = """        rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y;
        rightError = matrix->right.z * matrix->right.z + rightError;
        upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
        upError = matrix->up.z * matrix->up.z + upError;
        atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y;
        atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
        posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y;
        posError = matrix->pos.z * matrix->pos.z + posError;
"""
def m(s, d):
    for k, v in d.items():
        s = s.replace("matrix->" + k + ".", v)
    return s
IDINL = "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n" + OLDI.replace("        ", "    ") + "    return rightError + upError + atError + posError;\n}\n\n"
REPL = {
 "inl": [(FN, IDINL + FN), (OLDI, ""), ("        if (tolerance->z >= rightError + upError + atError + posError) {\n", "        if (tolerance->z >= R5IdentityError(matrix)) {\n")],
 "ptr_all": [(OLDI, "        {\n        const RwV3d *r = &matrix->right;\n        const RwV3d *u = &matrix->up;\n        const RwV3d *a = &matrix->at;\n        const RwV3d *p = &matrix->pos;\n" + m(OLDI, {"right": "r->", "up": "u->", "at": "a->", "pos": "p->"}) + "        }\n")],
 "ptr_ua": [(OLDI, "        {\n        const RwV3d *u = &matrix->up;\n        const RwV3d *a = &matrix->at;\n" + m(OLDI, {"up": "u->", "at": "a->"}) + "        }\n")],
}
CHK = "    check = isNormal && isOrthogonal;\n    if (check) {\n"
REPL["nocheck"] = [(CHK, "    if (isNormal && isOrthogonal) {\n")]
REPL["andand"] = [(FN, IDINL + FN), (CHK + """        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

""" + OLDI + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n",
  "    if (isNormal && isOrthogonal && tolerance->z >= R5IdentityError(matrix)) {\n        isIdentity = 1;\n    }\n")]
REPL["andand2"] = [(FN, IDINL + FN), (CHK + """        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

""" + OLDI + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n",
  "    isIdentity = isNormal && isOrthogonal && tolerance->z >= R5IdentityError(matrix);\n")]
BLK = CHK + """        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

""" + OLDI + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n"
REPL["b_if"] = [(FN, IDINL + FN), (BLK, "    if (isNormal && isOrthogonal) {\n        isIdentity = tolerance->z >= R5IdentityError(matrix);\n    }\n")]
REPL["b_chk"] = [(FN, IDINL + FN), (BLK, CHK + "        isIdentity = tolerance->z >= R5IdentityError(matrix);\n    }\n")]
REPL["b_chkif"] = [(FN, IDINL + FN), (BLK, CHK + "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")]
REPL["b_chkand"] = [(FN, IDINL + FN), (BLK, "    check = isNormal && isOrthogonal;\n    isIdentity = check && tolerance->z >= R5IdentityError(matrix);\n")]
REPL["b_chkand2"] = [(FN, IDINL + FN), (BLK, "    check = isNormal && isOrthogonal;\n    if (check && tolerance->z >= R5IdentityError(matrix)) {\n        isIdentity = 1;\n    }\n")]
