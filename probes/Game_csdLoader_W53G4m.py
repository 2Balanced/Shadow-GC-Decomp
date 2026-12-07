"""Wave 53 (agent G4): InterpolateHermite (source now has the polynomial inline): the value difference and t*t numbered differently."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """inline float Hermite(float t, float v0, float in, float d, float out, float v1) {
    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));
}"""
B = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
HD = """inline float Hermite(float t, float v0, float in, float d, float out, float dv) {
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));
}"""
ARGS = "Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame), k0->m_tangentOut, dv);"
DVL = "    float dv = k1->m_value.m_float - k0->m_value.m_float;\n"
REPL = {"base": []}
REPL["x1"] = [(H, HD), (B, DVL + "    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = " + ARGS)]
REPL["x2"] = [(H, HD), (B, "    float t = KeyRatio(frame, k0, k1);\n" + DVL + "    CValue v;\n    v.m_float = " + ARGS)]
REPL["x3"] = [(H, HD), (B, "    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n" + DVL + "    v.m_float = " + ARGS)]
H2 = H.replace("    float dv = v1 - v0;\n", "    float t2 = t * t;\n    float dv = v1 - v0;\n").replace("(t * t * t)", "(t2 * t)").replace("* (t * t)))", "* t2))")
REPL["t2first"] = [(H, H2)]
H3 = H.replace("    float dv = v1 - v0;\n", "    float dv = v1 - v0;\n    float t2 = t * t;\n").replace("(t * t * t)", "(t2 * t)").replace("* (t * t)))", "* t2))")
REPL["t2after"] = [(H, H3)]
H4 = H.replace("    float dv = v1 - v0;\n", "    float dv;\n    float t2 = t * t;\n    dv = v1 - v0;\n").replace("(t * t * t)", "(t * t2)").replace("* (t * t)))", "* t2))")
REPL["t2mid"] = [(H, H4)]
REPL["lifeoff"] = [(H, "#pragma opt_lifetimes off\n" + H), ("    *out = v;\n}\n\nvoid InterpolateLinear", "    *out = v;\n}\n#pragma opt_lifetimes reset\n\nvoid InterpolateLinear")]
REPL["cseoff"] = [(H, "#pragma opt_common_subs off\n" + H), ("    *out = v;\n}\n\nvoid InterpolateLinear", "    *out = v;\n}\n#pragma opt_common_subs reset\n\nvoid InterpolateLinear")]
REPL["propoff"] = [(H, "#pragma opt_propagation off\n" + H), ("    *out = v;\n}\n\nvoid InterpolateLinear", "    *out = v;\n}\n#pragma opt_propagation reset\n\nvoid InterpolateLinear")]
