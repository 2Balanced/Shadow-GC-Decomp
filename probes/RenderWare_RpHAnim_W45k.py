"""Wave 45 (w1), RpHAnim slerp: const angle and cosecant locals, the products angle first."""
SCORE = ["fn_80445E08", "fn_8044621C"]
OLD = """    if (!(cosTheta >= 0.999f)) {
        float theta = HAnimACos(cosTheta);
        float recip;
        beta *= theta;
        alpha *= theta;
        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
    }
"""
def blk(cond, body):
    return "    if (%s) {\n%s    }\n" % (cond, body)
B1 = """        const float theta = HAnimACos(cosTheta);
        const float cosec = 1.0f / HAnimSin(theta);
        beta = HAnimSin(theta * beta) * cosec;
        alpha = HAnimSin(theta * alpha) * cosec;
"""
B2 = """        const float theta = HAnimACos(cosTheta);
        const float cosec = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta * theta) * cosec;
        alpha = HAnimSin(alpha * theta) * cosec;
"""
B3 = """        float theta = HAnimACos(cosTheta);
        float cosec = 1.0f / HAnimSin(theta);
        beta = HAnimSin(theta * beta) * cosec;
        alpha = HAnimSin(theta * alpha) * cosec;
"""
REPL = {}
for ck, c in (("not", "!(cosTheta >= 0.999f)"), ("lt", "cosTheta < 0.999f")):
    for bk, b in (("b1", B1), ("b2", B2), ("b3", B3)):
        REPL[ck + "_" + bk] = [(OLD, blk(c, b))] * 2
REPL["lt_cur"] = [(OLD, OLD.replace("!(cosTheta >= 0.999f)", "cosTheta < 0.999f"))] * 2
