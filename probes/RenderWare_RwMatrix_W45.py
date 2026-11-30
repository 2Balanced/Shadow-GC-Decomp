"""Wave 45 (w2): RwMatrixOptimize (fn_8047E990): retail reuses the up and at axes the inlined
error measures loaded in its identity test; the test as an inline function of its own, through
axis pointers, or through the vector helpers."""
SCORE = ["fn_8047E990"]
SIG = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
OLDT = """        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

        rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y;
        rightError = matrix->right.z * matrix->right.z + rightError;
        upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
        upError = matrix->up.z * matrix->up.z + upError;
        atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y;
        atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
        posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y;
        posError = matrix->pos.z * matrix->pos.z + posError;
        if (tolerance->z >= rightError + upError + atError + posError) {
            isIdentity = 1;
        }
"""
BODY = """    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    rightError = (M right.x - 1.0f) * (M right.x - 1.0f) + M right.y * M right.y;
    rightError = M right.z * M right.z + rightError;
    upError = M up.x * M up.x + (M up.y - 1.0f) * (M up.y - 1.0f);
    upError = M up.z * M up.z + upError;
    atError = M at.x * M at.x + M at.y * M at.y;
    atError = (M at.z - 1.0f) * (M at.z - 1.0f) + atError;
    posError = M pos.x * M pos.x + M pos.y * M pos.y;
    posError = M pos.z * M pos.z + posError;
    return rightError + upError + atError + posError;
"""
def helper(m, par):
    return "static inline f32 R5IdentityError(%s) {\n" % par + BODY.replace("M ", m) + "}\n\n"
CALL = "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n"
REPL = {"base": []}
for par in ("const RwMatrix *matrix", "RwMatrix *matrix"):
    REPL["inl_" + par[:5]] = [(OLDT, CALL), (SIG, helper("matrix->", par) + SIG)]
# axis pointers
VB = """    f32 e;

    e = (v->x - x) * (v->x - x) + (v->y - y) * (v->y - y);
    return (v->z - z) * (v->z - z) + e;
"""
REPL["vec"] = [(OLDT, """        f32 rightError = R5UnitError(&matrix->right);
        f32 upError;
        f32 atError;
        f32 posError;

        rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y;
        rightError = matrix->right.z * matrix->right.z + rightError;
        upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
        upError = matrix->up.z * matrix->up.z + upError;
        atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y;
        atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
        posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y;
        posError = matrix->pos.z * matrix->pos.z + posError;
        if (tolerance->z >= rightError + upError + atError + posError) {
            isIdentity = 1;
        }
""".replace("        f32 rightError = R5UnitError(&matrix->right);\n", "        f32 rightError;\n").replace("matrix->right.", "right->").replace("matrix->up.", "up->").replace("matrix->at.", "at->").replace("matrix->pos.", "pos->")
                .replace("        f32 rightError;\n", "        const RwV3d *right = &matrix->right;\n        const RwV3d *up = &matrix->up;\n        const RwV3d *at = &matrix->at;\n        const RwV3d *pos = &matrix->pos;\n        f32 rightError;\n", 1))]
HV = """static inline f32 R5ErrorX(const RwV3d *v) {
    f32 e;

    e = (v->x - 1.0f) * (v->x - 1.0f) + v->y * v->y;
    return v->z * v->z + e;
}

static inline f32 R5ErrorY(const RwV3d *v) {
    f32 e;

    e = v->x * v->x + (v->y - 1.0f) * (v->y - 1.0f);
    return v->z * v->z + e;
}

static inline f32 R5ErrorZ(const RwV3d *v) {
    f32 e;

    e = v->x * v->x + v->y * v->y;
    return (v->z - 1.0f) * (v->z - 1.0f) + e;
}

static inline f32 R5ErrorO(const RwV3d *v) {
    f32 e;

    e = v->x * v->x + v->y * v->y;
    return v->z * v->z + e;
}

"""
CALLV = """        f32 rightError = R5ErrorX(&matrix->right);
        f32 upError = R5ErrorY(&matrix->up);
        f32 atError = R5ErrorZ(&matrix->at);
        f32 posError = R5ErrorO(&matrix->pos);

        if (tolerance->z >= rightError + upError + atError + posError) {
            isIdentity = 1;
        }
"""
REPL["hv"] = [(OLDT, CALLV), (SIG, HV + SIG)]
REPL["hv2"] = [(OLDT, "        if (tolerance->z >= R5ErrorX(&matrix->right) + R5ErrorY(&matrix->up) + R5ErrorZ(&matrix->at) + R5ErrorO(&matrix->pos)) {\n            isIdentity = 1;\n        }\n"), (SIG, HV + SIG)]
D0 = "    RwBool isIdentity = 0;\n"
I0 = "    isOrthogonal = tolerance->y >= fn_8047E750(matrix);\n"
for nm, extra in (("late", []), ("late_hv", [(OLDT, CALLV), (SIG, HV + SIG)]), ("late_inl", [(OLDT, CALL), (SIG, helper("matrix->", "RwMatrix *matrix") + SIG)])):
    REPL[nm] = [(D0, "    RwBool isIdentity;\n"), (I0, I0 + "    isIdentity = 0;\n")] + extra
