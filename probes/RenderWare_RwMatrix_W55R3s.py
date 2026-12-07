"""Wave 55 (R3): fn_8047E990: the identity inline's x/y/z declaration order, block order and the
right error's spelling."""
import itertools
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("static inline f32 R5IdentityError")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
HEAD = "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n"
RIGHTS = {
 "ra": "        rightError = (x - 1.0f) * (x - 1.0f) + sqy + sqz;\n",
 "rb": "        rightError = sqy + (x - 1.0f) * (x - 1.0f) + sqz;\n",
}
def right(rf, lo):
    return "".join("    %s = right->%s;\n" % (c, c) for c in lo) + "    {\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n" + RIGHTS[rf] + "    }\n"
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
POS = "    {\n        f32 sqx = matrix->pos.x * matrix->pos.x;\n        f32 sqy = matrix->pos.y * matrix->pos.y;\n        f32 sqz = matrix->pos.z * matrix->pos.z;\n\n        posError = sqx + sqy + sqz;\n    }\n"
RET = "    return rightError + upError + atError + posError;\n}\n"
REPL = {}
for dx in itertools.permutations("xyz"):
    decl = "    const RwV3d *right = &matrix->right;\n" + "".join("    f32 %s;\n" % c for c in dx) + "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n"
    for order in ("UAR", "RAU", "URA", "RUA"):
        for rf in RIGHTS:
            for lo in ("xyz", "zyx"):
                bl = {"U": UP, "A": AT, "R": right(rf, lo)}
                body = "".join(bl[c] for c in order) + POS
                REPL["%s_%s_%s_%s" % ("".join(dx), order, rf, lo)] = [(OLD, HEAD + decl + body + RET)]
