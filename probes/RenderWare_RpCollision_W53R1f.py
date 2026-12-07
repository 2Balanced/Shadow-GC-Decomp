"""Wave 53 (R1): fn_80441188 (30 rows): the tree descent's p1 (and the sector's right) through
inline results, numbered above the declared locals."""
SCORE = ["fn_80441188"]
ANCH = "/* Line query: calls back"
I1 = "static inline float R1LinePoint(float t, float d, float s) {\n    return t * d + s;\n}\n\n"
I2 = "static inline float R1LinePoint(float t, float d, float s) {\n    float p = t * d + s;\n    return p;\n}\n\n"
I3 = "static inline float R1LinePointE(const R1CollLineEntry *e, float d, float s) {\n    return e->t1 * d + s;\n}\n\n"
D1 = "                    float p1 = leaves.top->t1 * delta + start;\n"
D0 = "                    float p0 = leaves.top->t0 * delta + start;\n"
R = "                    float right = split->right.value - epsilon;\n"
SR = "            float right = plane->rightValue - epsilon;\n"
IR = "static inline float R1Sub(float a, float b) {\n    return a - b;\n}\n\n"
REPL = {
 "i1": [(ANCH, I1 + ANCH), (D1, "                    float p1 = R1LinePoint(leaves.top->t1, delta, start);\n")],
 "i2": [(ANCH, I2 + ANCH), (D1, "                    float p1 = R1LinePoint(leaves.top->t1, delta, start);\n")],
 "i3": [(ANCH, I3 + ANCH), (D1, "                    float p1 = R1LinePointE(leaves.top, delta, start);\n")],
 "i1b": [(ANCH, I1 + ANCH), (D1, "                    float p1 = R1LinePoint(leaves.top->t1, delta, start);\n"), (D0, "                    float p0 = R1LinePoint(leaves.top->t0, delta, start);\n")],
 "sr": [(ANCH, IR + ANCH), (SR, "            float right = R1Sub(plane->rightValue, epsilon);\n")],
 "i1sr": [(ANCH, I1 + IR + ANCH), (D1, "                    float p1 = R1LinePoint(leaves.top->t1, delta, start);\n"), (SR, "            float right = R1Sub(plane->rightValue, epsilon);\n")],
}
