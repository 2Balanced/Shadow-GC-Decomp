"""Wave 45 (w1), RpHAnim: sine polynomial with the cube and the polynomial as locals."""
SCORE = ["fn_80445E08", "fn_8044621C"]
OLD = """    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
"""
P = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
V = {
 "x3p": "    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + x3 * p;\n" % P,
 "px3": "    float x2 = x * x;\n    float p = %s;\n    float x3 = x2 * x;\n    return x + x3 * p;\n" % P,
 "x3p_r": "    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + p * x3;\n" % P,
 "p_r": "    float x2 = x * x;\n    float p = %s;\n    return x + p * x2 * x;\n" % P,
 "p_r2": "    float x2 = x * x;\n    float p = %s;\n    return x + p * (x2 * x);\n" % P,
 "p_x": "    float x2 = x * x;\n    float p = %s;\n    return x + x * x2 * p;\n" % P,
 "p_last": "    float p;\n    float x2;\n    x2 = x * x;\n    p = %s;\n    return x + x2 * x * p;\n" % P,
 "x2last": "    float x2 = x * x;\n    float p = %s;\n    float r = x2 * x * p;\n    return x + r;\n" % P,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
