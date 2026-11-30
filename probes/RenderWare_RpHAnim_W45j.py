"""Wave 45 (w1), RpHAnim fn_80445CF4 (keyframe apply): the unit quaternion's matrix through vector
temporaries (squares, cross terms, w times the imaginary part)."""
SCORE = ["fn_80445CF4"]
import os, itertools
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpHAnim.c")
_s = open(_p, "rb").read().decode().replace("\r\n", "\n")
_a = _s.index("void fn_80445CF4(R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame) {")
_b = _s.index("\n}\n", _a) + 3
OLD = _s[_a:_b]
ASSIGN = """    matrix->right.x = 1.0f - 2.0f * (square.y + square.z);
    matrix->right.y = 2.0f * (cross.z + wimag.z);
    matrix->right.z = 2.0f * (cross.y - wimag.y);
    matrix->up.x = 2.0f * (cross.z - wimag.z);
    matrix->up.y = 1.0f - 2.0f * (square.x + square.z);
    matrix->up.z = 2.0f * (cross.x + wimag.x);
    matrix->at.x = 2.0f * (cross.y + wimag.y);
    matrix->at.y = 2.0f * (cross.x - wimag.x);
    matrix->at.z = 1.0f - 2.0f * (square.x + square.y);
    matrix->pos.x = 0.0f;
    matrix->pos.y = 0.0f;
    matrix->pos.z = 0.0f;
    matrix->flags = 3;
    matrix->pos.x = frame->t.x;
    matrix->pos.y = frame->t.y;
    matrix->pos.z = frame->t.z;
}
"""
FILL = {"sq": "    square.x = x * x;\n    square.y = y * y;\n    square.z = z * z;\n",
        "cr": "    cross.x = y * z;\n    cross.y = z * x;\n    cross.z = x * y;\n",
        "wi": "    wimag.x = w * x;\n    wimag.y = w * y;\n    wimag.z = w * z;\n"}
REPL = {}
for order in itertools.permutations(["sq", "cr", "wi"]):
    for cst in ("const", ""):
        head = "void fn_80445CF4(R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame) {\n"
        head += "".join("    %sfloat %s = frame->%s;\n" % (cst + " " if cst else "", v, f) for v, f in (("x", "imag.x"), ("y", "imag.y"), ("z", "imag.z"), ("w", "real")))
        head += "    R1V3d square;\n    R1V3d cross;\n    R1V3d wimag;\n\n"
        REPL["".join(o[0] for o in order) + "_" + (cst or "nc")] = [(OLD, head + "".join(FILL[o] for o in order) + "\n" + ASSIGN)]
