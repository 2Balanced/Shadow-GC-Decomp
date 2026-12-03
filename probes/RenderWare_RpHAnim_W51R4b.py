"""Wave 51 (R4), RpHAnim slerp: the 1.0 of the reciprocal created after the sine's constants
(alloctrace: the 1.0's temporary v177 is numbered below the polynomial's)."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SIN = """static inline float HAnimSin(float x) {
    float x2 = x * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x2 * x * p;
}"""
POLY = "(-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))))"
OLD = "        recip = 1.0f / HAnimSin(theta);\n"
CS = {
    "cosec": SIN + "\n\nstatic inline float HAnimCosec(float x) {\n    float x2 = x * x;\n    float p = %s;\n    return 1.0f / (x + x2 * x * p);\n}" % POLY,
    "cosec2": SIN + "\n\nstatic inline float HAnimCosec(float x) {\n    return 1.0f / HAnimSin(x);\n}",
    "cosec3": SIN + "\n\nstatic inline float HAnimCosec(float x) {\n    float s = HAnimSin(x);\n    return 1.0f / s;\n}",
    "cosec4": SIN + "\n\nstatic inline float HAnimCosec(float x) {\n    float x2 = x * x;\n    float p = %s;\n    float s = x + x2 * x * p;\n    return 1.0f / s;\n}" % POLY,
}
REPL = {}
for k, s in CS.items():
    REPL[k] = [(SIN, s), (OLD, "        recip = HAnimCosec(theta);\n"), (OLD, "        recip = HAnimCosec(theta);\n")]
