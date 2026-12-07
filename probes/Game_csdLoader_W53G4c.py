"""Wave 53 (agent G4): InterpolateHermite's polynomial inline: parameter orders and operand orders."""
import itertools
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
ARGS = {"d": "(float)(k1->m_frame - k0->m_frame)", "v0": "k0->m_value.m_float", "v1": "k1->m_value.m_float",
        "in": "k0->m_tangentIn", "out": "k0->m_tangentOut"}
EXPRS = {
    "e0": "v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * t3 + (3.0f * dv - d * (2.0f * in + out)) * t2))",
    "e1": "v0 + (t * (d * in) + (t3 * (-2.0f * dv + d * (in + out)) + t2 * (3.0f * dv - d * (2.0f * in + out))))",
    "e2": "v0 + (d * in * t + (t3 * (-2.0f * dv + d * (in + out)) + t2 * (3.0f * dv - d * (2.0f * in + out))))",
    "e3": "v0 + (t * (d * in) + ((-2.0f * dv + d * (in + out)) * t3 + t2 * (3.0f * dv - d * (2.0f * in + out))))",
}
REPL = {"base": []}
for perm in itertools.permutations(["d", "v0", "v1", "in", "out"]):
    for en, e in EXPRS.items():
        her = ("inline float Hermite(float t, " + ", ".join("float " + p for p in perm) + ") {\n"
               "    float dv = v1 - v0;\n    float t2 = t * t;\n    float t3 = t2 * t;\n    return " + e + ";\n}\n")
        call = ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite(t, " + ", ".join(ARGS[p] for p in perm) +
                ");\n    *out = v;\n}\n")
        REPL["_".join(perm) + "_" + en] = [(OLD, RATIO + her + HEAD + call)]
