"""Wave 54 (agent G3): Interpolate: the interpolators return their out pointer (`return out;`), Interpolate returns theirs."""
P = "Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = ["Interpolate__" + P, "InterpolateConst__" + P, "InterpolateLinear__" + P, "InterpolateHermite__" + P,
         "EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl"]
OLD = """void Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {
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
}"""
BASE = [("void InterpolateHermite(float frame, CValue *out", "CValue *InterpolateHermite(float frame, CValue *out"),
        ("void InterpolateLinear(float frame, CValue *out", "CValue *InterpolateLinear(float frame, CValue *out"),
        ("void InterpolateConst(float frame, CValue *out, const SKey *k0, const SKey *k1) {\n    *out = k0->m_value;\n}",
         "CValue *InterpolateConst(float frame, CValue *out, const SKey *k0, const SKey *k1) {\n    *out = k0->m_value;\n    return out;\n}"),
        ("    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));\n    *out = v;\n}", "    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));\n    *out = v;\n    return out;\n}"),
        ("    v.m_float = k0->m_value.m_float * (1.0f - t) + k1->m_value.m_float * t;\n    *out = v;\n}",
         "    v.m_float = k0->m_value.m_float * (1.0f - t) + k1->m_value.m_float * t;\n    *out = v;\n    return out;\n}")]
REPL = {"base": []}
REPL["sw_def"] = BASE + [(OLD, """CValue *Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {
    switch (k0->m_interp) {
    case 0:
        return InterpolateConst(frame, out, k0, k1);
    case 1:
        return InterpolateLinear(frame, out, k0, k1);
    case 2:
        return InterpolateHermite(frame, out, k0, k1);
    default:
        return InterpolateConst(frame, out, k0, k1);
    }
}""")]
REPL["sw_after"] = BASE + [(OLD, """CValue *Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {
    switch (k0->m_interp) {
    case 0:
        return InterpolateConst(frame, out, k0, k1);
    case 1:
        return InterpolateLinear(frame, out, k0, k1);
    case 2:
        return InterpolateHermite(frame, out, k0, k1);
    }
    return InterpolateConst(frame, out, k0, k1);
}""")]
