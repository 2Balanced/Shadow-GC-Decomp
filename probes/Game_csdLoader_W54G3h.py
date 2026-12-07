"""Wave 54 (agent G3): InterpolateHermite written out in the function with the weights as locals (no Hermite inline)."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
OLD = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
import itertools
REPL = {"base": []}
L = {"in": "    float in = k0->m_tangentIn;\n", "out": "    float tout = k0->m_tangentOut;\n",
     "d": "    float d = (float)(k1->m_frame - k0->m_frame);\n", "v0": "    float v0 = k0->m_value.m_float;\n"}
W = """    float di = d * in;
    float a = -2.0f * (k1->m_value.m_float - v0) + d * (in + tout);
    float b = 3.0f * (k1->m_value.m_float - v0) - d * (2.0f * in + tout);
    float t2 = t * t;
    CValue v;
    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));"""
for perm in itertools.permutations(["in", "out", "d", "v0"]):
    for tp in range(2):
        decl = "".join(L[p] for p in perm)
        T = "    float t = KeyRatio(frame, k0, k1);\n"
        decl = T + decl if tp == 0 else decl + T
        REPL["x%d_" % tp + "_".join(perm)] = [(OLD, decl + W)]
