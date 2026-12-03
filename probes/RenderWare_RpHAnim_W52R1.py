"""Wave 52 (R1), RpHAnim slerp: the cube first (x3 local ahead of the polynomial gives retail's
instruction order, schedtrace) combined with the reciprocal's forms (the 1.0's register)."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
POLY = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
X3 = "static inline float HAnimSin(float x) {\n    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + x3 * p;\n}" % POLY
OLD = """        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
"""
RECIPS = {
    "cur": OLD,
    "late": "        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        recip = 1.0f / HAnimSin(theta);\n        beta *= recip;\n        alpha *= recip;\n",
    "split": "        recip = HAnimSin(theta);\n        recip = 1.0f / recip;\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n",
    "splitlate": "        recip = HAnimSin(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        recip = 1.0f / recip;\n        beta *= recip;\n        alpha *= recip;\n",
    "one": "        recip = 1.0f;\n        recip /= HAnimSin(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n",
    "mul": "        recip = 1.0f / HAnimSin(theta);\n        beta = HAnimSin(beta) * recip;\n        alpha = HAnimSin(alpha) * recip;\n",
    "mul2": "        recip = 1.0f / HAnimSin(theta);\n        beta = recip * HAnimSin(beta);\n        alpha = recip * HAnimSin(alpha);\n",
    "div": "        recip = HAnimSin(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta /= recip;\n        alpha /= recip;\n",
    "splitmid": "        recip = HAnimSin(theta);\n        beta = HAnimSin(beta);\n        recip = 1.0f / recip;\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n",
}
REPL = {}
for rk, r in RECIPS.items():
    REPL["x3_" + rk] = [(SIN, X3), (OLD, r), (OLD, r)]
