"""Wave 55 (R3): fn_8047E990: loads are shared only inside inline expansions (W55R3b/c), so
the identity error with the right axis in place and the up/at errors through inlines."""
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
"""
INLV = """static inline f32 R5UpError(const RwV3d *v) {
    f32 sqx = v->x * v->x;
    f32 sqz = v->z * v->z;

    return sqx + (v->y - 1.0f) * (v->y - 1.0f) + sqz;
}

static inline f32 R5AtError(const RwV3d *v) {
    f32 sqx = v->x * v->x;
    f32 sqy = v->y * v->y;

    return sqx + sqy + (v->z - 1.0f) * (v->z - 1.0f);
}

static inline f32 R5RightError(const RwV3d *v) {
    f32 sqy = v->y * v->y;
    f32 sqz = v->z * v->z;

    return (v->x - 1.0f) * (v->x - 1.0f) + sqy + sqz;
}

"""
RIGHT_INPL = """        {
            f32 sqy = matrix->right.y * matrix->right.y;
            f32 sqz = matrix->right.z * matrix->right.z;

            rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + sqy + sqz;
        }
"""
POS_INPL = """        {
            f32 sqx = matrix->pos.x * matrix->pos.x;
            f32 sqy = matrix->pos.y * matrix->pos.y;
            f32 sqz = matrix->pos.z * matrix->pos.z;

            posError = sqx + sqy + sqz;
        }
"""
UA = "        upError = R5UpError(&matrix->up);\n        atError = R5AtError(&matrix->at);\n"
REPL = {
 "A": [(FN, INLV + FN), (OLD, RIGHT_INPL + UA + POS_INPL)],
 "B": [(FN, INLV + FN), (OLD, RIGHT_INPL + UA + "        posError = R5LengthSq(&matrix->pos);\n")],
 "C": [(FN, INLV + FN), (OLD, "        rightError = R5RightError(&matrix->right);\n" + UA + "        posError = R5LengthSq(&matrix->pos);\n")],
 "A_old_right": [(FN, INLV + FN), (OLD, OLD.split("        upError")[0] + UA + POS_INPL)],
}
