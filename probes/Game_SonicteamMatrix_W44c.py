"""Wave 44, fn_8040BCD4, fifth round: with the twelve results in named locals (formed left to
right) the instructions are retail's one for one and only the float registers differ: retail has
the row-0 loads of the determinant in f9-f11 above the six cofactor loads (f3-f8) and the third
cofactor in f2; GC/2.7 puts m01, m00, the cofactor and m02 in f2-f5 below them. This table varies
how the determinant is spelled."""
SCORE = ['fn_8040BCD4']
CALL = "    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;\n"
HEADFN = "void fn_8040BCD4(Mtx34f *m) {\n"
REPL = {"base": []}
def v(name, inl, call):
    REPL[name] = [(HEADFN + CALL, inl + HEADFN + call)]
C0 = "(m11 * m22 - m12 * m21)"; C1 = "(m12 * m20 - m10 * m22)"; C2 = "(m10 * m21 - m11 * m20)"
TAIL = "    if (det == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;\n"
# row 0 in locals inside the inline
v("row_locals", "inline float DetX(const Mtx34f *m) {\n    float a = m00;\n    float b = m01;\n    float c = m02;\n    return a * %s + b * %s + c * %s;\n}\n" % (C0, C1, C2),
  "    float det = DetX(m);\n" + TAIL)
v("row_locals_rev", "inline float DetX(const Mtx34f *m) {\n    float c = m02;\n    float b = m01;\n    float a = m00;\n    return a * %s + b * %s + c * %s;\n}\n" % (C0, C1, C2),
  "    float det = DetX(m);\n" + TAIL)
# cofactors in locals inside the inline
v("cof_locals", "inline float DetX(const Mtx34f *m) {\n    float c0 = %s;\n    float c1 = %s;\n    float c2 = %s;\n    return m00 * c0 + m01 * c1 + m02 * c2;\n}\n" % (C0, C1, C2),
  "    float det = DetX(m);\n" + TAIL)
v("cof_locals_rev", "inline float DetX(const Mtx34f *m) {\n    float c2 = %s;\n    float c1 = %s;\n    float c0 = %s;\n    return m00 * c0 + m01 * c1 + m02 * c2;\n}\n" % (C2, C1, C0),
  "    float det = DetX(m);\n" + TAIL)
# triple product through float-argument inlines
v("dot3", "inline float Dot3(float ax, float ay, float az, float bx, float by, float bz) {\n    return ax * bx + ay * by + az * bz;\n}\n",
  "    float det = Dot3(m00, m01, m02, %s, %s, %s);\n" % (C0, C1, C2) + TAIL)
v("dot3_cof_first", "inline float Dot3(float bx, float by, float bz, float ax, float ay, float az) {\n    return ax * bx + ay * by + az * bz;\n}\n",
  "    float det = Dot3(%s, %s, %s, m00, m01, m02);\n" % (C0, C1, C2) + TAIL)
# the determinant from vectors: row 0 . (row 1 x row 2)
VEC = """inline float DotRow(const Vec3f *a, float x, float y, float z) {
    return a->x * x + a->y * y + a->z * z;
}
"""
v("vec_row0", VEC, "    float det = DotRow(reinterpret_cast<const Vec3f *>(&m00), %s, %s, %s);\n" % (C0, C1, C2) + TAIL)
# determinant written in place through a const alias declared first
v("inplace_const", "", "    const Mtx34f *d = m;\n    float det = M(d, 0, 0) * (M(d, 1, 1) * M(d, 2, 2) - M(d, 1, 2) * M(d, 2, 1)) + M(d, 0, 1) * (M(d, 1, 2) * M(d, 2, 0) - M(d, 1, 0) * M(d, 2, 2)) + M(d, 0, 2) * (M(d, 1, 0) * M(d, 2, 1) - M(d, 1, 1) * M(d, 2, 0));\n" + TAIL)
# reference parameter
v("ref_param", "inline float DetX(const Mtx34f &r) {\n    const Mtx34f *m = &r;\n    return m00 * %s + m01 * %s + m02 * %s;\n}\n" % (C0, C1, C2), "    float det = DetX(*m);\n" + TAIL)
# the alias first, determinant from the parameter
v("alias_first", "", "    const Mtx34f *c = m;\n    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n")
# the determinant from the alias, the results from the parameter cast const
v("det_alias", "", "    const Mtx34f *d = m;\n    float det = Determinant(d);\n" + TAIL)

# row 0 handed to the inline as arguments (inline arguments are evaluated right to left, ahead of
# the body: m02, m01, m00 and then the cofactors' loads)
BODY = "    return a * %s + b * %s + c * %s;\n}\n" % (C0, C1, C2)
v("args_abc_m", "inline float DetX(float a, float b, float c, const Mtx34f *m) {\n" + BODY, "    float det = DetX(m00, m01, m02, m);\n" + TAIL)
v("args_m_abc", "inline float DetX(const Mtx34f *m, float a, float b, float c) {\n" + BODY, "    float det = DetX(m, m00, m01, m02);\n" + TAIL)
v("args_cba_m", "inline float DetX(float c, float b, float a, const Mtx34f *m) {\n" + BODY, "    float det = DetX(m02, m01, m00, m);\n" + TAIL)
v("args_m_cba", "inline float DetX(const Mtx34f *m, float c, float b, float a) {\n" + BODY, "    float det = DetX(m, m02, m01, m00);\n" + TAIL)
VB = "    return a->x * %s + a->y * %s + a->z * %s;\n}\n" % (C0, C1, C2)
v("args_vec_m", "inline float DetX(const Vec3f *a, const Mtx34f *m) {\n" + VB, "    float det = DetX(reinterpret_cast<const Vec3f *>(&m00), m);\n" + TAIL)
