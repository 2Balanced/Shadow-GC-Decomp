# Wave 43: RwMatrixOptimize (fn_8047E990): the identity flag's default set after the two tests, and
# spellings of the identity error.
import itertools
SCORE = ["fn_8047E990"]
SYMBOLS = {"fn_8047E990": "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {"}
HEAD = """    RwBool isNormal;
    RwBool isOrthogonal;
    RwBool isIdentity;
    RwBool check;
    u32 flags;

    if (tolerance == 0) {
        tolerance = &R5MATRIXGLOBAL->tolerance;
    }
    isNormal = tolerance->x >= fn_8047E7A8(matrix);
    isOrthogonal = tolerance->y >= fn_8047E750(matrix);
    isIdentity = 0;
    check = isNormal && isOrthogonal;
    if (check) {
"""
TAIL = """    }
    flags = matrix->flags;
    flags = isNormal ? (flags | 1) : (flags & ~1);
    flags = isOrthogonal ? (flags | 2) : (flags & ~2);
    flags = isIdentity ? (flags | 0x20000) : (flags & ~0x20000);
    matrix->flags = flags;
    return matrix;
"""
ERR = {
 "cur": """        f32 rightError;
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
""",
 # the axes' differences from the identity in vectors, their squared lengths summed
 "vec": """        RwV3d right;
        RwV3d up;
        RwV3d at;

        right.x = matrix->right.x - 1.0f;
        right.y = matrix->right.y;
        right.z = matrix->right.z;
        up.x = matrix->up.x;
        up.y = matrix->up.y - 1.0f;
        up.z = matrix->up.z;
        at.x = matrix->at.x;
        at.y = matrix->at.y;
        at.z = matrix->at.z - 1.0f;
        if (tolerance->z >= R5LengthSq(&right) + R5LengthSq(&up) + R5LengthSq(&at) + R5LengthSq(&matrix->pos)) {
            isIdentity = 1;
        }
""",
 "dotv": """        RwV3d right;
        RwV3d up;
        RwV3d at;

        right.x = matrix->right.x - 1.0f;
        right.y = matrix->right.y;
        right.z = matrix->right.z;
        up.x = matrix->up.x;
        up.y = matrix->up.y - 1.0f;
        up.z = matrix->up.z;
        at.x = matrix->at.x;
        at.y = matrix->at.y;
        at.z = matrix->at.z - 1.0f;
        if (tolerance->z >= R5Dot(&right, &right) + R5Dot(&up, &up) + R5Dot(&at, &at) + R5Dot(&matrix->pos, &matrix->pos)) {
            isIdentity = 1;
        }
""",
}
B = {}
for ek, e in ERR.items():
    B["late_" + ek] = HEAD + e + TAIL
    B["early_" + ek] = HEAD.replace("    RwBool isIdentity;\n", "    RwBool isIdentity = 0;\n").replace("    isIdentity = 0;\n", "") + e + TAIL
BODIES = {"fn_8047E990": B}
