"""Wave 45 (w1), RpHAnim fn_80446790 (keyframe multiply by the inverse): the start rotation's
reciprocal, the frame's rotation copied as a structure, the product, the translation difference."""
SCORE = ["fn_80446790"]
import os
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpHAnim.c")
_s = open(_p, "rb").read().decode().replace("\r\n", "\n")
_a = _s.index("void fn_80446790(float *out, const float *q) {")
_b = _s.index("\n}\n", _a) + 3
OLD = _s[_a:_b]
QT = """typedef struct HAnimQuat {
    R1V3d imag;
    float real;
} HAnimQuat;

static inline float HAnimDot(const R1V3d *a, const R1V3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}

"""
MUL = """    out->real = inv.real * copy.real - (inv.imag.x * copy.imag.x + inv.imag.y * copy.imag.y + inv.imag.z * copy.imag.z);
    out->imag.x = inv.imag.y * copy.imag.z - inv.imag.z * copy.imag.y;
    out->imag.y = inv.imag.z * copy.imag.x - inv.imag.x * copy.imag.z;
    out->imag.z = inv.imag.x * copy.imag.y - inv.imag.y * copy.imag.x;
    out->imag.x += copy.imag.x * inv.real;
    out->imag.y += copy.imag.y * inv.real;
    out->imag.z += copy.imag.z * inv.real;
    out->imag.x += inv.imag.x * copy.real;
    out->imag.y += inv.imag.y * copy.real;
    out->imag.z += inv.imag.z * copy.real;
    frame->t.x -= start->t.x;
    frame->t.y -= start->t.y;
    frame->t.z -= start->t.z;
"""
def fn(norm, recip, decl_extra=""):
    return ("void fn_80446790(void *pFrame, void *pStart) {\n"
            "    R1HAnimKeyFrame *frame = (R1HAnimKeyFrame *)pFrame;\n"
            "    R1HAnimKeyFrame *start = (R1HAnimKeyFrame *)pStart;\n"
            "    HAnimQuat inv;\n    HAnimQuat copy;\n    HAnimQuat *out;\n" + decl_extra +
            "    const HAnimQuat *src = (const HAnimQuat *)&start->imag;\n" + norm +
            "    if (modulus > 0.0f) {\n" + recip + "    }\n"
            "    copy = *(HAnimQuat *)&frame->imag;\n    out = (HAnimQuat *)&frame->imag;\n" + MUL + "}\n")
R1 = "        float recip = 1.0f / modulus;\n        inv.real = src->real * recip;\n        recip = -recip;\n        inv.imag.x = src->imag.x * recip;\n        inv.imag.y = src->imag.y * recip;\n        inv.imag.z = src->imag.z * recip;\n"
NORMS = {
 "plain": "    float modulus = src->imag.x * src->imag.x + src->imag.y * src->imag.y + src->imag.z * src->imag.z + src->real * src->real;\n",
 "dotinl": "    float modulus = HAnimDot(&src->imag, &src->imag) + src->real * src->real;\n",
 "prods": "    float xx = src->imag.x * src->imag.x;\n    float yy = src->imag.y * src->imag.y;\n    float zz = src->imag.z * src->imag.z;\n    float ww = src->real * src->real;\n    float modulus = xx + yy + zz + ww;\n",
 "prods2": "    float xx = src->imag.x * src->imag.x;\n    float yy = src->imag.y * src->imag.y;\n    float zz = src->imag.z * src->imag.z;\n    float modulus = xx + yy;\n    modulus = zz + modulus;\n    modulus = src->real * src->real + modulus;\n",
}
REPL = {}
for k, n in NORMS.items():
    REPL[k] = [(OLD, QT + fn(n, R1))]
