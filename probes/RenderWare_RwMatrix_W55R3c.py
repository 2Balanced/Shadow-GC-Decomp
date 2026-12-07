"""Wave 55 (R3): fn_8047E990: the identity error as an inline whose components are locals
(loads in inline form, squares on locals) and variants on which axes go through locals."""
SCORE = ["fn_8047E990"]
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
OLD = """        rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y;
        rightError = matrix->right.z * matrix->right.z + rightError;
        upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
        upError = matrix->up.z * matrix->up.z + upError;
        atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y;
        atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
        posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y;
        posError = matrix->pos.z * matrix->pos.z + posError;
        if (tolerance->z >= rightError + upError + atError + posError) {
"""
NEWCALL = "        if (tolerance->z >= R5IdentityError(matrix)) {\n"
def comp(axes):
    s = "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n    f32 x;\n    f32 y;\n    f32 z;\n    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n"
    terms = {"right": ("x - 1.0f", "y", "z"), "up": ("x", "y - 1.0f", "z"), "at": ("x", "y", "z - 1.0f"), "pos": ("x", "y", "z")}
    forms = {"right": "    rightError = (x - 1.0f) * (x - 1.0f) + y * y;\n    rightError = z * z + rightError;\n",
             "up": "    upError = x * x + (y - 1.0f) * (y - 1.0f);\n    upError = z * z + upError;\n",
             "at": "    atError = x * x + y * y;\n    atError = (z - 1.0f) * (z - 1.0f) + atError;\n",
             "pos": "    posError = x * x + y * y;\n    posError = z * z + posError;\n"}
    for a in ("right", "up", "at", "pos"):
        if a in axes:
            s += "    x = matrix->%s.x;\n    y = matrix->%s.y;\n    z = matrix->%s.z;\n" % (a, a, a) + forms[a]
        else:
            f = forms[a].replace("x", "matrix->%s.x" % a).replace("y", "matrix->%s.y" % a).replace("z", "matrix->%s.z" % a)
            f = f.replace("matrix->%s.matrix->%s.x" % (a, a), "x")  # none expected
            s += f
    return s + "    return rightError + upError + atError + posError;\n}\n\n"
REPL = {}
for n, axes in (("all", ("right", "up", "at", "pos")), ("ua", ("up", "at")), ("r", ("right",)), ("rp", ("right", "pos")), ("none", ())):
    REPL["inl_" + n] = [(FN, comp(axes) + FN), (OLD, NEWCALL)]
