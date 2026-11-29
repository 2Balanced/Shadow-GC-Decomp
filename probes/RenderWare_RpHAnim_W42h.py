"""Wave 42, RenderWare/RpHAnim.c: fn_80445CF4 (key frame apply), the rotation in an inline helper."""
import os
SCORE = ["fn_80445CF4"]
NL = chr(10)
F = 'void fn_80445CF4(R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame) {\n    float x = frame->imag.x;\n    float y = frame->imag.y;\n    float z = frame->imag.z;\n    float w = frame->real;\n    matrix->right.x = 1.0f - 2.0f * (y * y + z * z);\n    matrix->right.y = 2.0f * (x * y + w * z);\n    matrix->right.z = 2.0f * (z * x - w * y);\n    matrix->up.x = 2.0f * (x * y - w * z);\n    matrix->up.y = 1.0f - 2.0f * (x * x + z * z);\n    matrix->up.z = 2.0f * (y * z + w * x);\n    matrix->at.x = 2.0f * (z * x + w * y);\n    matrix->at.y = 2.0f * (y * z - w * x);\n    matrix->at.z = 1.0f - 2.0f * (x * x + y * y);\n    matrix->pos.x = 0.0f;\n    matrix->pos.y = 0.0f;\n    matrix->pos.z = 0.0f;\n    matrix->flags = 3;\n    matrix->pos.x = frame->t.x;\n    matrix->pos.y = frame->t.y;\n    matrix->pos.z = frame->t.z;\n}\n'  # the source snapshot this table was written against
ROT = F[F.index("    float x = frame->imag.x;"):F.index("    matrix->pos.x = 0.0f;")]
REST = F[F.index("    matrix->pos.x = 0.0f;"):]
def helper(sig, args, getq):
    body = ROT
    for a, b in getq:
        body = body.replace(a, b)
    return ("static inline void R1QuatToMatrix(" + sig + ") {" + NL + body + "}" + NL + NL +
            "void fn_80445CF4(R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame) {" + NL + "    R1QuatToMatrix(" + args + ");" + NL + REST)
Q = [("frame->imag.x", "imag->x"), ("frame->imag.y", "imag->y"), ("frame->imag.z", "imag->z"), ("frame->real", "real")]
Q2 = [("frame->imag.x", "frame->imag.x"), ("frame->imag.y", "frame->imag.y"), ("frame->imag.z", "frame->imag.z"), ("frame->real", "frame->real")]
REPL = {
    "base": [],
    "h1": [(F, helper("R1HAnimMatrix *matrix, R1V3d *imag, float real", "matrix, &frame->imag, frame->real", Q))],
    "h2": [(F, helper("R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame", "matrix, frame", Q2))],
    "h3": [(F, helper("R1HAnimKeyFrame *frame, R1HAnimMatrix *matrix", "frame, matrix", Q2))],
    "h4": [(F, helper("R1HAnimMatrix *matrix, const R1HAnimKeyFrame *frame", "matrix, frame", Q2))],
}
