"""Wave 51 (R4), RpHAnim slerp round e: orders of the inner polynomial, the cube and the outer term."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
Q = "(0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f))))"
def f(body):
    return "static inline float HAnimSin(float x) {\n" + body + "}"
V = {
    "a": f("    float x2 = x * x;\n    float q = %s;\n    float x3 = x2 * x;\n    return x + (-0.16666667f + x2 * q) * x3;\n" % Q),
    "b": f("    float x2 = x * x;\n    float q = %s;\n    float x3 = x2 * x;\n    float p = -0.16666667f + x2 * q;\n    return x + x3 * p;\n" % Q),
    "c": f("    float x2 = x * x;\n    float q = %s;\n    float x3 = x2 * x;\n    float p = -0.16666667f + x2 * q;\n    return x + p * x3;\n" % Q),
    "d": f("    float x2 = x * x;\n    float x3 = x2 * x;\n    float q = %s;\n    float p = -0.16666667f + x2 * q;\n    return x + p * x3;\n" % Q),
    "e": f("    float x2 = x * x;\n    float q = %s;\n    float p = -0.16666667f + x2 * q;\n    return x + x2 * x * p;\n" % Q),
    "f": f("    float x2 = x * x;\n    float q = %s;\n    return x + (-0.16666667f + x2 * q) * (x2 * x);\n" % Q),
    "g": f("    float x2 = x * x;\n    float q = %s;\n    return x + (x2 * q - 0.16666667f) * x2 * x;\n" % Q),
    "h": f("    float x2 = x * x;\n    float q = %s;\n    return x + x2 * (x * (-0.16666667f + x2 * q));\n" % Q),
}
REPL = {k: [(SIN, v)] for k, v in V.items()}
