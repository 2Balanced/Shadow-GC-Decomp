# Wave 51 (agent M8): fn_8040BCD4 row-0 values as an inline's parameters.
OLD = "    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;"
D1 = ("inline float Det3(float a0, float a1, float a2, const Mtx34f *m) {\n"
      "    return a0 * (m11 * m22 - m12 * m21) + a1 * (m12 * m20 - m10 * m22) + a2 * (m10 * m21 - m11 * m20);\n}\n\n")
D2 = ("inline float Det3b(const Mtx34f *m, float a0, float a1, float a2) {\n"
      "    return a0 * (m11 * m22 - m12 * m21) + a1 * (m12 * m20 - m10 * m22) + a2 * (m10 * m21 - m11 * m20);\n}\n\n")
ANCH = "void fn_8040BCD4(Mtx34f *m) {\n    float r00;"
def v(call, pre):
    return [(ANCH, pre + ANCH), (OLD, "    float det = " + call + ";\n    if (det == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;")]
REPL = {
    "p_first": v("Det3(m00, m01, m02, m)", D1),
    "p_last": v("Det3b(m, m00, m01, m02)", D2),
    "p_firstc": v("Det3(M(c0, 0, 0), M(c0, 0, 1), M(c0, 0, 2), m)", D1),
}
REPL["p_firstc"][1] = (OLD, "    const Mtx34f *c0 = m;\n    float det = Det3(M(c0, 0, 0), M(c0, 0, 1), M(c0, 0, 2), m);\n    if (det == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;")
SCORE = ["fn_8040BCD4"]
