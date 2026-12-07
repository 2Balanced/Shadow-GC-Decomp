"""Wave 55 (R3): fn_8047E990: generated shapes of the identity inline (block order, pos form,
square scopes), to renumber its float temporaries."""
import itertools, re
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("static inline f32 R5IdentityError")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
HEAD = "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n"
RIGHT = """    x = right->x;
    y = right->y;
    z = right->z;
    {
        f32 sqy = y * y;
        f32 sqz = z * z;

        rightError = (x - 1.0f) * (x - 1.0f) + sqy + sqz;
    }
"""
UP = """    x = matrix->up.x;
    y = matrix->up.y;
    z = matrix->up.z;
    {
        f32 sqx = x * x;
        f32 sqz = z * z;

        upError = sqx + (y - 1.0f) * (y - 1.0f) + sqz;
    }
"""
AT = """    x = matrix->at.x;
    y = matrix->at.y;
    z = matrix->at.z;
    {
        f32 sqx = x * x;
        f32 sqy = y * y;

        atError = sqx + sqy + (z - 1.0f) * (z - 1.0f);
    }
"""
POS = {
 "ls": "    posError = R5LengthSq(&matrix->pos);\n",
 "loc": "    x = matrix->pos.x;\n    y = matrix->pos.y;\n    z = matrix->pos.z;\n    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        posError = sqx + sqy + sqz;\n    }\n",
 "dir": "    {\n        f32 sqx = matrix->pos.x * matrix->pos.x;\n        f32 sqy = matrix->pos.y * matrix->pos.y;\n        f32 sqz = matrix->pos.z * matrix->pos.z;\n\n        posError = sqx + sqy + sqz;\n    }\n",
 "ptr": "    {\n        const RwV3d *pos = &matrix->pos;\n        f32 sqx = pos->x * pos->x;\n        f32 sqy = pos->y * pos->y;\n        f32 sqz = pos->z * pos->z;\n\n        posError = sqx + sqy + sqz;\n    }\n",
}
DECL = "    const RwV3d *right = &matrix->right;\n    f32 x;\n    f32 y;\n    f32 z;\n    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n"
RET = "    return rightError + upError + atError + posError;\n}\n"
BL = {"R": RIGHT, "U": UP, "A": AT}
REPL = {}
for order in itertools.permutations("RUA"):
    for pk, pv in POS.items():
        for pp in range(4):  # position of the pos block among the three
            blocks = [BL[c] for c in order]
            blocks.insert(pp, pv)
            name = "".join(order) + "_" + pk + str(pp)
            REPL[name] = [(OLD, HEAD + DECL + "".join(blocks) + RET)]
