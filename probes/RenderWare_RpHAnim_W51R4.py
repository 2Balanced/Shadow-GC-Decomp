"""Wave 51 (R4), RpHAnim slerp: the sine inline's shape (locals, one expression) x the reciprocal."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
POLY = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
SINS = {
    "cur": SIN,
    "x2only": "static inline float HAnimSin(float x) {\n    float x2 = x * x;\n    return x + x2 * x * %s;\n}" % POLY,
    "x2x3": "static inline float HAnimSin(float x) {\n    float x2 = x * x;\n    float x3 = x2 * x;\n    return x + x3 * %s;\n}" % POLY,
    "pfirst": "static inline float HAnimSin(float x) {\n    float p;\n    float x2 = x * x;\n    p = %s;\n    return x + x2 * x * p;\n}" % POLY,
    "res": "static inline float HAnimSin(float x) {\n    float x2 = x * x;\n    float p = %s;\n    float r = x + x2 * x * p;\n    return r;\n}" % POLY,
    "noloc": "static inline float HAnimSin(float x) {\n    return x + (x * x) * x * %s;\n}" % POLY.replace("x2", "(x * x)"),
}
OLD = """        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
"""
RECIPS = {
    "cur": OLD,
    "late": """        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        recip = 1.0f / HAnimSin(theta);
""",
    "split": """        recip = HAnimSin(theta);
        recip = 1.0f / recip;
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
""",
    "splitlate": """        recip = HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        recip = 1.0f / recip;
""",
    "one": """        recip = 1.0f;
        recip /= HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
""",
}
REPL = {}
for sk, s in SINS.items():
    for rk, r in RECIPS.items():
        if sk == "cur" and rk == "cur":
            continue
        REPL[sk + "_" + rk] = [(SIN, s), (OLD, r), (OLD, r)]
