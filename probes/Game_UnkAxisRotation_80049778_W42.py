"""Wave 42: fn_80049778 (callers take the matrix as a return value): the matrix built by a
constructor from its twelve elements (the elements computed as the constructor's arguments), or
through other element orders."""
SCORE = ["fn_80049778"]
OLD = """extern "C" void fn_80049778(Mtx34f *m, const Vec3f *axis, float angle) {
    float x = axis->x;
    float y = axis->y;
    float z = axis->z;
    float s = std::sin(angle);
    float c = std::cos(angle);
    float t = 1.0f - c;
    m->values[0][0] = t * (x * x) + c;
    m->values[0][1] = t * (x * y) - z * s;
    m->values[0][2] = t * (z * x) + y * s;
    m->values[0][3] = 0.0f;
    m->values[1][0] = t * (x * y) + z * s;
    m->values[1][1] = t * (y * y) + c;
    m->values[1][2] = t * (y * z) - x * s;
    m->values[1][3] = 0.0f;
    m->values[2][0] = t * (z * x) - y * s;
    m->values[2][1] = t * (y * z) + x * s;
    m->values[2][2] = t * (z * z) + c;
    m->values[2][3] = 0.0f;
}"""
CTOR = """struct AxisMatrix_ {
    AxisMatrix_(float m00, float m01, float m02, float m03, float m10, float m11, float m12,
                float m13, float m20, float m21, float m22, float m23) {
        values[0][0] = m00;
        values[0][1] = m01;
        values[0][2] = m02;
        values[0][3] = m03;
        values[1][0] = m10;
        values[1][1] = m11;
        values[1][2] = m12;
        values[1][3] = m13;
        values[2][0] = m20;
        values[2][1] = m21;
        values[2][2] = m22;
        values[2][3] = m23;
    }
    float values[3][4];
};
"""
HEAD = """    float x = axis->x;
    float y = axis->y;
    float z = axis->z;
    float s = std::sin(angle);
    float c = std::cos(angle);
    float t = 1.0f - c;
"""
ARGS = """t * (x * x) + c, t * (x * y) - z * s, t * (z * x) + y * s, 0.0f,
                       t * (x * y) + z * s, t * (y * y) + c, t * (y * z) - x * s, 0.0f,
                       t * (z * x) - y * s, t * (y * z) + x * s, t * (z * z) + c, 0.0f"""
REPL = {
    "ctor_ret": [(OLD, CTOR + 'extern "C" AxisMatrix_ fn_80049778(const Vec3f *axis, float angle) {\n' + HEAD +
                  "    return AxisMatrix_(" + ARGS + ");\n}")],
    "ctor_ret_named": [(OLD, CTOR + 'extern "C" AxisMatrix_ fn_80049778(const Vec3f *axis, float angle) {\n' + HEAD +
                        "    AxisMatrix_ m(" + ARGS + ");\n    return m;\n}")],
    "ctor_placement": [(OLD, CTOR + 'inline void *operator new(unsigned long, void *p) { return p; }\nextern "C" void fn_80049778(Mtx34f *m, const Vec3f *axis, float angle) {\n' + HEAD +
                        "    new (m) AxisMatrix_(" + ARGS + ");\n}")],
}
