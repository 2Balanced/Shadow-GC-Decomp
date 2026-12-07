"""Wave 54 (agent G3): InterpolateHermite written out (best of _W54G3i, 1 row): the cube t*t*t's operand order."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
OLD = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
HEAD = """    float t = KeyRatio(frame, k0, k1);
    float v0 = k0->m_value.m_float;
    float in = k0->m_tangentIn;
    float d = (float)(k1->m_frame - k0->m_frame);
    float tout = k0->m_tangentOut;
"""
DV = "    float dv = k1->m_value.m_float - v0;\n"
DI = "    float di = d * in;\n"
A = "    float a = -2.0f * dv + d * (in + tout);\n"
B = "    float b = 3.0f * dv - d * (2.0f * in + tout);\n"
REPL = {"base": []}
for nm, t3decl, cube in [("t3a", "    float t3 = t * t * t;\n", "t3"), ("t3b", "    float t3 = t * (t * t);\n", "t3"),
                          ("t3c", "    float t3 = (t * t) * t;\n", "t3")]:
    for pos in range(5):
        parts = [DV, DI, A, B]
        parts.insert(pos, t3decl)
        body = HEAD + "".join(parts) + "    CValue v;\n    v.m_float = v0 + (di * t + (a * %s + b * (t * t)));" % cube
        REPL["%s_%d" % (nm, pos)] = [(OLD, body)]
for nm, ex in [("e1", "v0 + (di * t + (a * (t * t) * t + b * (t * t)))"), ("e2", "v0 + (di * t + (t * a * (t * t) + b * (t * t)))"),
               ("e3", "v0 + (di * t + ((t * t) * t * a + (t * t) * b))"), ("e4", "v0 + (di * t + (b * (t * t) + a * (t * t * t)))")]:
    REPL[nm] = [(OLD, HEAD + DV + DI + A + B + "    CValue v;\n    v.m_float = " + ex + ";")]
