"""Wave 53 (agent G4): InterpolateHermite with the ratio and the polynomial in inlines."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
HEAD = "void InterpolateHermite(float frame, CValue *out, const SKey *k0, const SKey *k1) {\n"
T = """    float t;
    if (k1->m_frame - k0->m_frame <= 0) {
        t = 0.0f;
    } else {
        t = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
"""
REST = """    float d = (float)(k1->m_frame - k0->m_frame);
    float dv = k1->m_value.m_float - k0->m_value.m_float;
    float t2 = t * t;
    float t3 = t2 * t;
    CValue v;
    v.m_float = k0->m_value.m_float +
                (d * k0->m_tangentIn * t +
                 ((-2.0f * dv + d * (k0->m_tangentIn + k0->m_tangentOut)) * t3 +
                  (3.0f * dv - d * (2.0f * k0->m_tangentIn + k0->m_tangentOut)) * t2));
    *out = v;
}
"""
OLD = HEAD + T + REST
RATIO = """inline float KeyRatio(float frame, const SKey *k0, const SKey *k1) {
    if (k1->m_frame - k0->m_frame <= 0) {
        return 0.0f;
    }
    return (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
}
"""
RATIO2 = """inline float KeyRatio(float frame, const SKey *k0, const SKey *k1) {
    float t;
    if (k1->m_frame - k0->m_frame <= 0) {
        t = 0.0f;
    } else {
        t = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
    return t;
}
"""
HER = """inline float Hermite(float t, float d, float v0, float v1, float in, float out) {
    float dv = v1 - v0;
    float t2 = t * t;
    float t3 = t2 * t;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * t3 + (3.0f * dv - d * (2.0f * in + out)) * t2));
}
"""
CALLH = """    CValue v;
    v.m_float = Hermite(t, (float)(k1->m_frame - k0->m_frame), k0->m_value.m_float, k1->m_value.m_float, k0->m_tangentIn, k0->m_tangentOut);
    *out = v;
}
"""
CALLH2 = """    CValue v;
    v.m_float = Hermite(t, (float)(k1->m_frame - k0->m_frame), k0->m_value.m_float, k1->m_value.m_float, k0->m_tangentIn, k0->m_tangentOut);
    *out = v;
}
"""
TR = "    float t = KeyRatio(frame, k0, k1);\n"
REPL = {"base": []}
REPL["ratio"] = [(OLD, RATIO + HEAD + TR + REST)]
REPL["ratio2"] = [(OLD, RATIO2 + HEAD + TR + REST)]
REPL["her"] = [(OLD, HER + HEAD + T + CALLH)]
REPL["ratio_her"] = [(OLD, RATIO + HER + HEAD + TR + CALLH)]
REPL["ratio2_her"] = [(OLD, RATIO2 + HER + HEAD + TR + CALLH)]
REPL["inl_t"] = [(OLD, RATIO + HER + HEAD + "    CValue v;\n    v.m_float = Hermite(KeyRatio(frame, k0, k1), (float)(k1->m_frame - k0->m_frame), k0->m_value.m_float, k1->m_value.m_float, k0->m_tangentIn, k0->m_tangentOut);\n    *out = v;\n}\n")]
HERK = """inline float Hermite(float t, const SKey *k0, const SKey *k1) {
    float d = (float)(k1->m_frame - k0->m_frame);
    float dv = k1->m_value.m_float - k0->m_value.m_float;
    float t2 = t * t;
    float t3 = t2 * t;
    return k0->m_value.m_float + (d * k0->m_tangentIn * t + ((-2.0f * dv + d * (k0->m_tangentIn + k0->m_tangentOut)) * t3 + (3.0f * dv - d * (2.0f * k0->m_tangentIn + k0->m_tangentOut)) * t2));
}
"""
REPL["herk"] = [(OLD, HERK + HEAD + T + "    CValue v;\n    v.m_float = Hermite(t, k0, k1);\n    *out = v;\n}\n")]
REPL["ratio_herk"] = [(OLD, RATIO + HERK + HEAD + "    CValue v;\n    v.m_float = Hermite(KeyRatio(frame, k0, k1), k0, k1);\n    *out = v;\n}\n")]
REPL["ratio2_herk"] = [(OLD, RATIO2 + HERK + HEAD + "    CValue v;\n    v.m_float = Hermite(KeyRatio(frame, k0, k1), k0, k1);\n    *out = v;\n}\n")]
