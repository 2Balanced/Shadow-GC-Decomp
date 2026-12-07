"""Wave 54 (agent G3): InterpolateHermite with the weights as locals (w2 of _W54G3c): the inline's parameter order."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """inline float Hermite(float t, float v0, float in, float d, float out, float v1) {
    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));
}"""
BODY = """    float di = d * in;
    float a = -2.0f * (v1 - v0) + d * (in + out);
    float b = 3.0f * (v1 - v0) - d * (2.0f * in + out);
    float t2 = t * t;
    return v0 + (di * t + (a * (t2 * t) + b * t2));
}"""
CALL = """Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
ARG = {"t": "t", "v0": "k0->m_value.m_float", "in": "k0->m_tangentIn", "d": "(float)(k1->m_frame - k0->m_frame)",
       "out": "k0->m_tangentOut", "v1": "k1->m_value.m_float"}
import itertools
REPL = {"base": []}
for perm in itertools.permutations(["t", "v0", "in", "d", "out", "v1"]):
    name = "o_" + "_".join(perm)
    sig = "inline float Hermite(" + ", ".join("float " + p for p in perm) + ") {\n"
    REPL[name] = [(H, sig + BODY), (CALL, "Hermite(" + ", ".join(ARG[p] for p in perm) + ");")]
