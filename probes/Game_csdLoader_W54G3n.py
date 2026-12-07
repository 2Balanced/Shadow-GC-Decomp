"""Wave 54 (agent G3): the interpolators by value through CValueR (wave 39/53 shape) with EvaluateTrack kept in the
out-pointer form, so EvaluateCast is untouched: case 6's temporary as a named object the call writes into."""
P = "Q24Chao3CSDF"
K = "PCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
OLDK = "fPQ34Chao3CSD6CValue" + K
SCORE = [("Interpolate__" + P + OLDK, "Interpolate__" + P + "f" + K),
         ("InterpolateHermite__" + P + OLDK, "InterpolateHermite__" + P + "f" + K),
         ("InterpolateLinear__" + P + OLDK, "InterpolateLinear__" + P + "f" + K),
         ("InterpolateConst__" + P + OLDK, "InterpolateConst__" + P + "f" + K),
         "EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl",
         "EvaluateCast__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD10SSceneInfo"]
S = "CValue *out, const SKey *k0, const SKey *k1) {"
B = [("void InterpolateColor(", "struct CValueR {\n    CValueR() {}\n    union {\n        s32 m_int;\n        f32 m_float;\n    };\n};\n\nvoid InterpolateColor(")]
for f in ("InterpolateHermite", "InterpolateLinear"):
    B.append(("void %s(float frame, %s" % (f, S), "CValueR %s(float frame, const SKey *k0, const SKey *k1) {" % f))
B.append(("    CValue v;\n    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));\n    *out = v;\n}",
          "    CValueR v;\n    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));\n    return v;\n}"))
B.append(("    CValue v;\n    v.m_float = k0->m_value.m_float * (1.0f - t) + k1->m_value.m_float * t;\n    *out = v;\n}",
          "    CValueR v;\n    v.m_float = k0->m_value.m_float * (1.0f - t) + k1->m_value.m_float * t;\n    return v;\n}"))
B.append(("void InterpolateConst(float frame, " + S + "\n    *out = k0->m_value;\n}",
          "CValueR InterpolateConst(float frame, const SKey *k0, const SKey *k1) {\n    CValueR v;\n    v.m_int = k0->m_value.m_int;\n    return v;\n}"))
B.append(("""void Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {
    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, out, k0, k1);
        break;
    case 1:
        InterpolateLinear(frame, out, k0, k1);
        break;
    case 2:
        InterpolateHermite(frame, out, k0, k1);
        break;
    default:
        InterpolateConst(frame, out, k0, k1);
        break;
    }
}""", """CValueR Interpolate(float frame, const SKey *k0, const SKey *k1) {
    switch (k0->m_interp) {
    case 0:
        return InterpolateConst(frame, k0, k1);
    case 1:
        return InterpolateLinear(frame, k0, k1);
    case 2:
        return InterpolateHermite(frame, k0, k1);
    }
    return InterpolateConst(frame, k0, k1);
}"""))
B.append(("        InterpolateConst(frame, out, k0, k1);\n        break;\n    case 1:\n    case 2:\n    case 3:\n    case 4:\n    case 5:\n        Interpolate(frame, out, k0, k1);",
          "        *(CValueR *)out = InterpolateConst(frame, k0, k1);\n        break;\n    case 1:\n    case 2:\n    case 3:\n    case 4:\n    case 5:\n        *(CValueR *)out = Interpolate(frame, k0, k1);"))
B.append(("    default:\n        InterpolateConst(frame, out, k0, k1);\n        break;\n    }\n}", "    default:\n        *(CValueR *)out = InterpolateConst(frame, k0, k1);\n        break;\n    }\n}"))
C6 = "        CValue v;\n        CValue tmp;\n        Interpolate(frame, &tmp, k0, k1);\n        v = tmp;"
REPL = {"base": []}
REPL["named_tmp"] = B + [(C6, "        CValue v;\n        CValue tmp;\n        *(CValueR *)&tmp = Interpolate(frame, k0, k1);\n        v = tmp;")]
REPL["named_tmpR"] = B + [(C6, "        CValue v;\n        CValueR tmp;\n        tmp = Interpolate(frame, k0, k1);\n        v = *(CValue *)&tmp;")]
REPL["named_tmpR2"] = B + [(C6, "        CValue v;\n        CValueR tmp;\n        tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;")]
REPL["init_tmp"] = B + [(C6, "        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;")]
