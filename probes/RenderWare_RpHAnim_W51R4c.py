"""Wave 51 (R4), RpHAnim slerp: retail forms the cube x2*x of the beta/alpha sines ahead of the
polynomial's last multiply-add (an order difference, not only registers): the sine's statement
order and products."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
POLY = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
def f(body):
    return "static inline float HAnimSin(float x) {\n" + body + "}"
V = {
    "x3first": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + x3 * p;\n" % POLY),
    "x3first_px3": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + p * x3;\n" % POLY),
    "xx2": f("    float x2 = x * x;\n    float p = %s;\n    return x + x * x2 * p;\n" % POLY),
    "x2xp_paren": f("    float x2 = x * x;\n    float p = %s;\n    return x + x2 * (x * p);\n" % POLY),
    "px2x": f("    float x2 = x * x;\n    float p = %s;\n    return x + p * (x2 * x);\n" % POLY),
    "x3decl_late": f("    float x2 = x * x;\n    float p = %s;\n    float x3 = x2 * x;\n    return x + x3 * p;\n" % POLY),
    "x3_ret": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    return x + x3 * %s;\n" % POLY),
    "x3_ret2": f("    float x2 = x * x;\n    float x3 = x * x2;\n    return x + x3 * %s;\n" % POLY),
}
REPL = {k: [(SIN, v)] for k, v in V.items()}
