"""Wave 51 (R4), RpHAnim slerp: schedtrace shows the cube x2*x reaching the scheduler after the
polynomial's last multiply-add (tie: source order) where retail has it between the fourth and the
fifth: the inner polynomial in a local, the cube and the outer term in the return expression."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
Q = "0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))"
def f(body):
    return "static inline float HAnimSin(float x) {\n" + body + "}"
V = {
    "q": f("    float x2 = x * x;\n    float q = %s;\n    return x + x2 * x * (-0.16666667f + x2 * q);\n" % Q),
    "q2": f("    float x2 = x * x;\n    float q = %s;\n    return x + x2 * x * (x2 * q + -0.16666667f);\n" % Q),
    "q3": f("    float x2 = x * x;\n    float q = %s;\n    return x + x2 * x * (x2 * q - 0.16666667f);\n" % Q),
    "q4": f("    float x2 = x * x;\n    float q = %s;\n    float x3 = x2 * x;\n    return x + x3 * (-0.16666667f + x2 * q);\n" % Q),
    "q5": f("    float q;\n    float x2 = x * x;\n    q = %s;\n    return x + x2 * x * (-0.16666667f + x2 * q);\n" % Q),
}
REPL = {k: [(SIN, v)] for k, v in V.items()}
