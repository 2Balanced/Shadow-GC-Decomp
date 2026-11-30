"""Wave 45 (w1), RpHAnim fn_80445E08 / fn_8044621C (keyframe interpolate and blend): rewritten as a
spherical blend through an inline arc cosine (the single-precision one: four ranges, the rational
approximation, the square root out of line) and an inline sine polynomial."""
SCORE = ["fn_80445E08", "fn_8044621C"]
import os
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpHAnim.c")
_s = open(_p, "rb").read().decode().replace("\r\n", "\n")
_a = _s.index("static inline float AnglePolynomial(float dot) {")
_b = _s.index("/* Keyframe stream read. NonMatching draft. */")
OLD = _s[_a:_b]

ACOS = """/* The arc cosine (single precision, rational approximations on three ranges). */
static inline float HAnimACos(float x) {
    s32 hx = *(s32 *)&x;
    s32 ix = hx & 0x7FFFFFFF;
    float z;
    float p;
    float q;
    float r;
    float s;
    float w;
    float c;
    float df;

    if (ix >= 0x3F800000) {
        if (hx > 0) {
            return 0.0f;
        }
        return 3.1415927f;
    }
    if (ix < 0x3F000000) {
        if (ix <= 0x23000000) {
            return 1.5707964f;
        }
        z = x * x;
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        r = p / q;
        return 1.5707963f - (x - (7.5497894e-08f - x * r));
    } else if (hx < 0) {
        z = (1.0f + x) * 0.5f;
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        s = fn_80482340(z);
        r = p / q;
        w = r * s - 7.5497894e-08f;
        return 3.1415925f - 2.0f * (s + w);
    } else {
        s32 idf;
        z = (1.0f - x) * 0.5f;
        s = fn_80482340(z);
        df = s;
        idf = *(s32 *)&df;
        idf &= 0xFFFFF000;
        df = *(float *)&idf;
        c = (z - df * df) / (s + df);
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        r = p / q;
        w = r * s + c;
        return 2.0f * (df + w);
    }
}

/* The sine (odd polynomial). */
static inline float HAnimSin(float x) {
    float x2 = x * x;
    return x + x2 * x * (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
}

"""
THR = "const float lbl_805FAFF4 = 0.999f;\n\n"
def body(alpha_expr, sig):
    return sig + """ {
    R1HAnimKeyFrame *out = (R1HAnimKeyFrame *)pOut;
    R1HAnimKeyFrame *in1 = (R1HAnimKeyFrame *)pIn1;
    R1HAnimKeyFrame *in2 = (R1HAnimKeyFrame *)pIn2;
    float alpha = %s;
    float beta;
    float cosTheta;

    out->t.x = in1->t.x + alpha * (in2->t.x - in1->t.x);
    out->t.y = in1->t.y + alpha * (in2->t.y - in1->t.y);
    out->t.z = in1->t.z + alpha * (in2->t.z - in1->t.z);

    cosTheta = in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z + in1->real * in2->real;
    if (cosTheta < 0.0f) {
        cosTheta = -cosTheta;
        in2->imag.x = -in2->imag.x;
        in2->imag.y = -in2->imag.y;
        in2->imag.z = -in2->imag.z;
        in2->real = -in2->real;
    }
    beta = 1.0f - alpha;
    if (!(cosTheta >= lbl_805FAFF4)) {
        float theta = HAnimACos(cosTheta);
        float recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta * theta) * recip;
        alpha = HAnimSin(alpha * theta) * recip;
    }
    out->imag.x = beta * in1->imag.x + alpha * in2->imag.x;
    out->imag.y = beta * in1->imag.y + alpha * in2->imag.y;
    out->imag.z = beta * in1->imag.z + alpha * in2->imag.z;
    out->real = beta * in1->real + alpha * in2->real;
}

""" % alpha_expr
NEW = (ACOS +
       "/* Keyframe interpolate: a spherical blend of the rotations, a linear one of the translations,\n * at the time's fraction between the two frames. */\n" +
       body("(time - in1->time) / (in2->time - in1->time)", "void fn_80445E08(void *pOut, void *pIn1, void *pIn2, float time)") +
       "/* Keyframe blend: the same at a given fraction. */\n" +
       body("fraction", "void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float fraction)"))
REPL = {"v1": [(OLD, NEW), ("s32 lbl_805F1440[2];\n", "s32 lbl_805F1440[2];\n" + THR)]}
T3 = """    out->t.x = in1->t.x + alpha * (in2->t.x - in1->t.x);
    out->t.y = in1->t.y + alpha * (in2->t.y - in1->t.y);
    out->t.z = in1->t.z + alpha * (in2->t.z - in1->t.z);

"""
D = """    cosTheta = in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z + in1->real * in2->real;
"""
NEW2 = NEW.replace(T3 + D, D + T3)
REPL["v2"] = [(OLD, NEW2), ("s32 lbl_805F1440[2];\n", "s32 lbl_805F1440[2];\n" + THR)]
def v3(src):
    src = src.replace("""        df = s;
        idf = *(s32 *)&df;
        idf &= 0xFFFFF000;
        df = *(float *)&idf;""", """        idf = *(s32 *)&s;
        idf &= 0xFFFFF000;
        df = *(float *)&idf;""")
    src = src.replace("void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float fraction)", "void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float alpha)")
    a = src.index("void fn_8044621C(")
    src = src[:a] + src[a:].replace("    float alpha = fraction;\n", "", 1)
    return src
NEW3 = v3(NEW2)
REPL["v3"] = [(OLD, NEW3), ("s32 lbl_805F1440[2];\n", "s32 lbl_805F1440[2];\n" + THR)]
def alpha_param(src):
    src = src.replace("void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float fraction)", "void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float alpha)")
    a = src.index("void fn_8044621C(")
    return src[:a] + src[a:].replace("    float alpha = fraction;\n", "", 1)
NEW4 = alpha_param(NEW2)
REPL["v4"] = [(OLD, NEW4), ("s32 lbl_805F1440[2];\n", "s32 lbl_805F1440[2];\n" + THR)]
