"""Wave 45 (w1), RpHAnim fn_804468D0 (keyframe add): the quaternion product and translation sum
over typed key frames, as RenderWare's macros write them."""
SCORE = ["fn_804468D0"]
import os
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpHAnim.c")
_s = open(_p, "rb").read().decode().replace("\r\n", "\n")
_a = _s.index("void fn_804468D0(float *out, const float *a, const float *b) {")
_b = _s.index("}\n", _a) + 2
OLD = _s[_a:_b]
BODY = """    out->real = in1->real * in2->real - (in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z);
    out->imag.x = in1->imag.y * in2->imag.z - in1->imag.z * in2->imag.y;
    out->imag.y = in1->imag.z * in2->imag.x - in1->imag.x * in2->imag.z;
    out->imag.z = in1->imag.x * in2->imag.y - in1->imag.y * in2->imag.x;
    out->imag.x += in2->imag.x * in1->real;
    out->imag.y += in2->imag.y * in1->real;
    out->imag.z += in2->imag.z * in1->real;
    out->imag.x += in1->imag.x * in2->real;
    out->imag.y += in1->imag.y * in2->real;
    out->imag.z += in1->imag.z * in2->real;
    out->t.x = in1->t.x + in2->t.x;
    out->t.y = in1->t.y + in2->t.y;
    out->t.z = in1->t.z + in2->t.z;
"""
REPL = {
 "void3": [(OLD, "void fn_804468D0(void *pOut, void *pIn1, void *pIn2) {\n    R1HAnimKeyFrame *out = (R1HAnimKeyFrame *)pOut;\n    R1HAnimKeyFrame *in1 = (R1HAnimKeyFrame *)pIn1;\n    R1HAnimKeyFrame *in2 = (R1HAnimKeyFrame *)pIn2;\n\n" + BODY + "}\n")],
 "typed": [(OLD, "void fn_804468D0(R1HAnimKeyFrame *out, R1HAnimKeyFrame *in1, R1HAnimKeyFrame *in2) {\n" + BODY + "}\n")],
 "ctyped": [(OLD, "void fn_804468D0(R1HAnimKeyFrame *out, const R1HAnimKeyFrame *in1, const R1HAnimKeyFrame *in2) {\n" + BODY + "}\n")],
 "floats_nc": [(OLD, OLD.replace("const float *a, const float *b", "float *a, float *b"))],
}
