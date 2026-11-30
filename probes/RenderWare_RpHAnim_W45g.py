"""Wave 45 (w1), RpHAnim fn_80445E08 / fn_8044621C: spellings of the sine polynomial."""
SCORE = ["fn_80445E08", "fn_8044621C"]
OLD = """    float x2 = x * x;
    return x + x2 * x * (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
"""
P = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
V = {
 "x3": "    float x2 = x * x;\n    float x3 = x2 * x;\n    return x + x3 * %s;\n" % P,
 "p": "    float x2 = x * x;\n    float p = %s;\n    return x + x2 * x * p;\n" % P,
 "p2": "    float p;\n    float x2 = x * x;\n    p = %s;\n    return x + x2 * x * p;\n" % P,
 "rev": "    float x2 = x * x;\n    return x2 * x * %s + x;\n" % P,
 "x_x2": "    float x2 = x * x;\n    return x + x * x2 * %s;\n" % P,
 "res": "    float x2 = x * x;\n    float result = x + x2 * x * %s;\n    return result;\n" % P,
 "horner": "    float x2 = x * x;\n    float p = 1.589691e-10f;\n    p = p * x2 + -2.505076e-08f;\n    p = p * x2 + 2.7557314e-06f;\n    p = p * x2 + -0.0001984127f;\n    p = p * x2 + 0.008333334f;\n    p = p * x2 + -0.16666667f;\n    return x + x2 * x * p;\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
