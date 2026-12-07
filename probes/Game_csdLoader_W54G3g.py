"""Wave 54 (agent G3): InterpolateHermite with the weights as locals: a tangent read into the caller's local first."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """inline float Hermite(float t, float v0, float in, float d, float out, float v1) {
    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));
}"""
BODY = """inline float Hermite(float t, float v0, float in, float d, float out, float v1) {
    float di = d * in;
    float a = -2.0f * (v1 - v0) + d * (in + out);
    float b = 3.0f * (v1 - v0) - d * (2.0f * in + out);
    float t2 = t * t;
    return v0 + (di * t + (a * (t2 * t) + b * t2));
}"""
OLD = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
REPL = {"base": []}
T = "    float t = KeyRatio(frame, k0, k1);\n"
for nm, decls, args in [
    ("in_tfirst", T + "    float tin = k0->m_tangentIn;\n", "tin, D, k0->m_tangentOut"),
    ("in_tlast", "    float tin = k0->m_tangentIn;\n" + T, "tin, D, k0->m_tangentOut"),
    ("both_tfirst", T + "    float tin = k0->m_tangentIn;\n    float tout = k0->m_tangentOut;\n", "tin, D, tout"),
    ("both_tlast", "    float tin = k0->m_tangentIn;\n    float tout = k0->m_tangentOut;\n" + T, "tin, D, tout"),
    ("out_tfirst", T + "    float tout = k0->m_tangentOut;\n", "k0->m_tangentIn, D, tout"),
    ("out_tlast", "    float tout = k0->m_tangentOut;\n" + T, "k0->m_tangentIn, D, tout"),
]:
    for cv in range(2):
        body = decls + "    CValue v;\n" if cv == 0 else "    CValue v;\n" + decls
        body += "    v.m_float = Hermite(t, k0->m_value.m_float, %s, k1->m_value.m_float);" % args.replace("D", "(float)(k1->m_frame - k0->m_frame)")
        REPL[nm + str(cv)] = [(H, BODY), (OLD, body)]
