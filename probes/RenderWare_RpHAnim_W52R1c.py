"""Wave 52 (R1), RpHAnim slerp: colsim (x3 sine) wants theta's sine numbered low (a named value) and
the reciprocal's 1.0 numbered after theta's polynomial (v189..v199): result locals x late 1.0."""
SCORE = ["fn_80445E08", "fn_8044621C"]
exec(open("probes/RenderWare_RpHAnim_W52R1.py").read().split("RECIPS = {")[0])
def f(body):
    return "static inline float HAnimSin(float x) {\n" + body + "}"
SINS = {
 "x3": X3,
 "res": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    float r = x + x3 * p;\n    return r;\n" % POLY),
 "res1": f("    float r;\n    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    r = x + x3 * p;\n    return r;\n" % POLY),
 "res2": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    x += x3 * p;\n    return x;\n" % POLY),
}
RECIPS = {
 "cur": OLD,
 "split": "        recip = HAnimSin(theta);\n        recip = 1.0f / recip;\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n",
 "sdiv2": "        {\n            float s = HAnimSin(theta);\n            recip = 1.0f / s;\n        }\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n",
 "sfn": "        float s;\n",
}
REPL = {}
for sk, s in SINS.items():
    for rk, r in RECIPS.items():
        if rk == "sfn":
            REPL[sk + "_sfn"] = [(SIN, s), ("        float recip;\n", "        float recip;\n        float s;\n"), ("        float recip;\n", "        float recip;\n        float s;\n"),
                                 (OLD, "        s = HAnimSin(theta);\n        recip = 1.0f / s;\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
                                 (OLD, "        s = HAnimSin(theta);\n        recip = 1.0f / s;\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n")]
        else:
            REPL[sk + "_" + rk] = [(SIN, s), (OLD, r), (OLD, r)]
