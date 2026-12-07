"""Wave 54 (agent G3): InterpolateHermite written out: t*t as a named local, its declaration position."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
OLD = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
P = ["    float t = KeyRatio(frame, k0, k1);\n", "    float v0 = k0->m_value.m_float;\n", "    float in = k0->m_tangentIn;\n",
     "    float d = (float)(k1->m_frame - k0->m_frame);\n", "    float tout = k0->m_tangentOut;\n",
     "    float dv = k1->m_value.m_float - v0;\n", "    float di = d * in;\n",
     "    float a = -2.0f * dv + d * (in + tout);\n", "    float b = 3.0f * dv - d * (2.0f * in + tout);\n"]
REPL = {"base": []}
for split in (0, 1):
    for pos in range(1, 10):
        for ci, cube in enumerate(["(t2 * t)", "(t * t2)"]):
            parts = list(P)
            if split:
                parts.insert(pos, "    float t2;\n")
                pre = "".join(parts)
                body = pre + "    t2 = t * t;\n"
            else:
                parts.insert(pos, "    float t2 = t * t;\n")
                body = "".join(parts)
            body += "    CValue v;\n    v.m_float = v0 + (di * t + (a * %s + b * t2));" % cube
            REPL["s%d_p%d_c%d" % (split, pos, ci)] = [(OLD, body)]
