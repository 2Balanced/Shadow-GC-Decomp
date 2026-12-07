"""Wave 54 (agent G3): InterpolateHermite with the weights as locals: the tangents' load order."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """inline float Hermite(float t, float v0, float in, float d, float out, float v1) {
    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));
}"""
SIG = "inline float Hermite(float t, float v0, float in, float d, float out, float v1) {\n"
DI = "    float di = d * in;\n"
DA = "    float a = -2.0f * (v1 - v0) + d * (in + out);\n"
DB = "    float b = 3.0f * (v1 - v0) - d * (2.0f * in + out);\n"
DT = "    float t2 = t * t;\n"
RET = "    return v0 + (di * t + (a * (t2 * t) + b * t2));\n}"
CALL = """Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
REPL = {"base": []}
def body(da=DA, db=DB, sig=SIG, pre=""):
    return sig + pre + DI + da + db + DT + RET
REPL["outin_a"] = [(H, body(da=DA.replace("(in + out)", "(out + in)")))]
REPL["outin_b"] = [(H, body(db=DB.replace("(2.0f * in + out)", "(out + 2.0f * in)")))]
REPL["outin_ab"] = [(H, body(da=DA.replace("(in + out)", "(out + in)"), db=DB.replace("(2.0f * in + out)", "(out + 2.0f * in)")))]
REPL["in2_b"] = [(H, body(db=DB.replace("(2.0f * in + out)", "(in * 2.0f + out)")))]
REPL["inin_b"] = [(H, body(db=DB.replace("(2.0f * in + out)", "(in + in + out)")))]
# key pointer for the tangents
SIGK = "inline float Hermite(float t, float v0, const SKey *k, float d, float v1) {\n"
PREK = "    float in = k->m_tangentIn;\n    float out = k->m_tangentOut;\n"
CALLK = "Hermite(t, k0->m_value.m_float, k0, (float)(k1->m_frame - k0->m_frame), k1->m_value.m_float);"
REPL["key_locals"] = [(H, body(sig=SIGK, pre=PREK)), (CALL, CALLK)]
REPL["key_fields"] = [(H, body(sig=SIGK, da=DA.replace("in", "k->m_tangentIn").replace("out", "k->m_tangentOut"),
                               db=DB.replace("in", "k->m_tangentIn").replace("out", "k->m_tangentOut")).replace("d * in", "d * k->m_tangentIn")), (CALL, CALLK)]
REPL["call_locals"] = [(H, body()), (CALL, "Hermite(t, k0->m_value.m_float, in, (float)(k1->m_frame - k0->m_frame), out, k1->m_value.m_float);"),
                       ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite", "    float t = KeyRatio(frame, k0, k1);\n    float in = k0->m_tangentIn;\n    float out = k0->m_tangentOut;\n    CValue v;\n    v.m_float = Hermite")]
REPL["call_locals2"] = [(H, body()), (CALL, "Hermite(t, k0->m_value.m_float, in, (float)(k1->m_frame - k0->m_frame), out, k1->m_value.m_float);"),
                       ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite", "    float in = k0->m_tangentIn;\n    float out = k0->m_tangentOut;\n    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite")]
