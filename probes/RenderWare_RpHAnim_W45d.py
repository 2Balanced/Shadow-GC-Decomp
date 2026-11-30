"""Wave 45 (w1), RpHAnim fn_80445E08 / fn_8044621C: the float words read and written through union
temporaries, the sine weights computed in place."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SL = """        float theta = HAnimACos(cosTheta);
        float recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta * theta) * recip;
        alpha = HAnimSin(alpha * theta) * recip;
"""
P = "(-0.16666667f + %s * (0.008333334f + %s * (-0.0001984127f + %s * (2.7557314e-06f + %s * (-2.505076e-08f + %s * 1.589691e-10f)))))"
def poly(v): return P % ((v,) * 5)
SL2 = """        float theta = HAnimACos(cosTheta);
        float recip;
        beta *= theta;
        alpha *= theta;
        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta) * recip;
        alpha = HAnimSin(alpha) * recip;
"""
SL3 = """        float theta = HAnimACos(cosTheta);
        float theta2 = theta * theta;
        float recip;
        float beta2;
        float alpha2;
        beta *= theta;
        alpha *= theta;
        beta2 = beta * beta;
        alpha2 = alpha * alpha;
        recip = 1.0f / (theta + theta2 * theta * %s);
        beta = (beta + beta2 * beta * %s) * recip;
        alpha = (alpha + alpha2 * alpha * %s) * recip;
""" % (poly("theta2"), poly("beta2"), poly("alpha2"))
SL4 = """        float theta = HAnimACos(cosTheta);
        float recip;
        beta *= theta;
        alpha *= theta;
        recip = 1.0f / HANIMSIN(theta);
        beta = HANIMSIN(beta) * recip;
        alpha = HANIMSIN(alpha) * recip;
"""
MAC = "#define HANIMSIN(x) ((x) + (x) * (x) * (x) * " + P % (("(x) * (x)",) * 5) + ")\n\n"
GX_OLD = """    s32 hx = *(s32 *)&x;
    s32 ix = hx & 0x7FFFFFFF;
"""
DF_OLD = """        df = s;
        idf = *(s32 *)&df;
        idf &= 0xFFFFF000;
        df = *(float *)&idf;
"""
UN = """typedef union HAnimFloatWord {
    float value;
    s32 word;
} HAnimFloatWord;

/* The arc cosine"""
GX_NEW = """    s32 hx;
    s32 ix;
    {
        HAnimFloatWord u;
        u.value = x;
        hx = u.word;
    }
    ix = hx & 0x7FFFFFFF;
"""
DF_NEW = """        df = s;
        {
            HAnimFloatWord u;
            u.value = df;
            idf = u.word;
        }
        {
            HAnimFloatWord u;
            u.word = idf & 0xFFFFF000;
            df = u.value;
        }
"""
GX_NEW = """    s32 hx;
    s32 ix;
"""
GX2_OLD = """    float df;

"""
GX2_NEW = """    float df;

    {
        HAnimFloatWord u;
        u.value = x;
        hx = u.word;
    }
    ix = hx & 0x7FFFFFFF;
"""
U = [("/* The arc cosine", UN), (GX_OLD, GX_NEW), (GX2_OLD, GX2_NEW), (DF_OLD, DF_NEW)]
REPL = {
 "u_sl2x": U + [(SL, SL2), (SL, SL2)],
 "u_sl3x": U + [(SL, SL3), (SL, SL3)],
 "sl2x": [(SL, SL2), (SL, SL2)],
 "sl3x": [(SL, SL3), (SL, SL3)],
 "u": U,
 "u_sl2": U + [(SL, SL2)] * 1,
 "u_sl3": U + [(SL, SL3)],
 "u_sl4": U + [(SL, SL4), ("/* The arc cosine", MAC + "/* The arc cosine")],
 "sl2": [(SL, SL2)],
 "sl3": [(SL, SL3)],
}
