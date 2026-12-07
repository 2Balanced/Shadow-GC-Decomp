"""Wave 54 (agent G3): every interpolator and EvaluateTrack by value (CValueR, as wave 53's G4k/l), with the
Hermite of _W54G3k: case 6's frame order."""
exec(open("probes/Game_csdLoader_W54G3n.py", encoding="utf-8").read().split('C6 = ')[0])
SCORE = SCORE[:4] + [("EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl", "EvaluateTrack__Q24Chao3CSDFffPCQ34Chao3CSD6STracklPl"), SCORE[5]]
B = B[:-2]
B.append(("void InterpolateColor(float frame, CValue *out, const SKey *k0, const SKey *k1) {", "CValueR InterpolateColor(float frame, const SKey *k0, const SKey *k1) {"))
B.append(("    CValue v;\n    v.m_int = *(s32 *)c;\n    *out = v;\n}", "    CValueR v;\n    *(s32 *)&v = *(s32 *)c;\n    return v;\n}"))
SCORE.append(("InterpolateColor__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey", "InterpolateColor__Q24Chao3CSDFfPCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"))
ETOLD = open("src/Game/csdLoader.cpp", encoding="utf-8").read().replace("\r\n", "\n")
ETOLD = ETOLD[ETOLD.index("void EvaluateTrack("):]
ETOLD = ETOLD[:ETOLD.index("\n}\n") + 2]
ET = (ETOLD.replace("void EvaluateTrack(float frame, float speed, CValue *out, const STrack *track", "CValueR EvaluateTrack(float frame, float speed, const STrack *track")
      .replace("            *out = track->m_keys[track->m_keyCount - 1].m_value;\n            return;", "            return *(CValueR *)&track->m_keys[track->m_keyCount - 1].m_value;")
      .replace("        *out = track->m_keys[0].m_value;\n        return;", "        return *(CValueR *)&track->m_keys[0].m_value;")
      .replace("        InterpolateConst(frame, out, k0, k1);\n        break;\n    case 1:", "        return InterpolateConst(frame, k0, k1);\n    case 1:")
      .replace("        Interpolate(frame, out, k0, k1);\n        break;", "        return Interpolate(frame, k0, k1);")
      .replace("        InterpolateColor(frame, out, k0, k1);\n        break;", "        return InterpolateColor(frame, k0, k1);")
      .replace("    default:\n        InterpolateConst(frame, out, k0, k1);\n        break;\n    }\n}", "    }\n    return InterpolateConst(frame, k0, k1);\n}"))
C6 = "        CValue v;\n        CValue tmp;\n        Interpolate(frame, &tmp, k0, k1);\n        v = tmp;"
R6 = "        CValue r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        *out = r;\n        break;\n    }"
assert C6 in ET and R6 in ET, "case 6"
EC = "                CValue v;\n                EvaluateTrack(frame, speed, &v, &motion->m_tracks[track], i, &playing);\n                values[i] = v;"
B6 = [(ETOLD, ET), (EC, "                values[i] = *(CValue *)&EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);")]
REPL = {"base": []}
def v(c6, r6, extra=""):
    et = ET.replace(C6, c6).replace(R6, r6)
    return B + [(ETOLD, extra + et), B6[1]]
R6A = "        CValueR r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return r;\n    }"
REPL["g4"] = v("        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;", R6A)
C6G = "        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;"
FV = "inline CValue FloatValue(float f) {\n    CValue r;\n    r.m_float = f;\n    return r;\n}\n\n"
FV2 = "inline CValue FloatValue(float f) {\n    CValue r;\n    *(float *)&r = f;\n    return r;\n}\n\n"
MPF = "MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t)"
for fn, fv in (("fv", FV), ("fv2", FV2)):
    REPL[fn + "_a"] = v(C6G, "        return *(CValueR *)&FloatValue(%s);\n    }" % MPF, fv)
    REPL[fn + "_b"] = v(C6G, "        CValue r = FloatValue(%s);\n        return *(CValueR *)&r;\n    }" % MPF, fv)
FR = "inline CValueR FloatValueR(float f) {\n    CValueR r;\n    r.m_float = f;\n    return r;\n}\n\n"
REPL["fvr"] = v(C6G, "        return FloatValueR(%s);\n    }" % MPF, FR)
REPL["fptr"] = v(C6G, "        float f = %s;\n        return *(CValueR *)&f;\n    }" % MPF)
CTR = ("struct CValueR {\n    CValueR() {}\n", "struct CValueR {\n    CValueR() {}\n    CValueR(const CValue &v) { m_int = v.m_int; }\n")
def ctr(l):
    return [(o, n.replace(*CTR)) for o, n in l]
REPL["conv"] = ctr(v(C6G, "        return FloatValue(%s);\n    }" % MPF, FV))
REPL["conv2"] = ctr(v(C6G, "        return FloatValue(%s);\n    }" % MPF, FV2))
FREF = "inline const CValue &FloatRef(float f) {\n    CValue r;\n    r.m_float = f;\n    return r;\n}\n\n"
REPL["ref"] = v(C6G, "        return *(const CValueR *)&FloatRef(%s);\n    }" % MPF, FREF)
REPL["refc"] = ctr(v(C6G, "        return FloatRef(%s);\n    }" % MPF, FREF))
REPL["cref"] = v(C6G, "        const float &f = %s;\n        return *(const CValueR *)&f;\n    }" % MPF)
AV = "inline const CValueR &AsValue(const float &f) {\n    return *(const CValueR *)&f;\n}\n\n"
REPL["asv"] = v(C6G, "        return AsValue(%s);\n    }" % MPF, AV)
CREF = REPL["cref"]
GA = "                CValue v;\n                GetAttribute(&v, i, info->m_attributes, info->m_values);\n                values[i] = v;"
GT = "inline void GetAttributeTo(CValue *dst, s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    *dst = v;\n}\n\n"
EVC = "void EvaluateCast("
REPL["ga_to"] = CREF + [(GA, "                GetAttributeTo(&values[i], i, info->m_attributes, info->m_values);"), (EVC, GT + EVC)]
GR = "inline const CValue &AttributeRef(s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    return v;\n}\n\n"
REPL["ga_ref"] = CREF + [(GA, "                values[i] = AttributeRef(i, info->m_attributes, info->m_values);"), (EVC, GR + EVC)]
GV = "inline CValue AttributeValue(s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    return v;\n}\n\n"
REPL["ga_val"] = CREF + [(GA, "                values[i] = AttributeValue(i, info->m_attributes, info->m_values);"), (EVC, GV + EVC)]
GT2 = "inline void GetAttributeTo(CValue &dst, s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    dst = v;\n}\n\n"
REPL["ga_ref2"] = CREF + [(GA, "                GetAttributeTo(values[i], i, info->m_attributes, info->m_values);"), (EVC, GT2 + EVC)]
GT3 = "inline void GetAttributeTo(CValue *dst, s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    dst->m_int = v.m_int;\n}\n\n"
REPL["ga_int"] = CREF + [(GA, "                GetAttributeTo(&values[i], i, info->m_attributes, info->m_values);"), (EVC, GT3 + EVC)]
GT4 = "inline CValue *GetAttributeTo(CValue *dst, s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    *dst = v;\n    return dst;\n}\n\n"
REPL["ga_ret"] = CREF + [(GA, "                GetAttributeTo(&values[i], i, info->m_attributes, info->m_values);"), (EVC, GT4 + EVC)]
GT5 = "inline void GetAttributeTo(CValue *values, s32 attr, u32 mask, const CValue *present) {\n    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    values[attr] = v;\n}\n\n"
REPL["ga_arr"] = CREF + [(GA, "                GetAttributeTo(values, i, info->m_attributes, info->m_values);"), (EVC, GT5 + EVC)]
GT6 = "inline void GetAttributeTo(CValue *dst, const SCastInfo *info, s32 attr) {\n    CValue v;\n    GetAttribute(&v, attr, info->m_attributes, info->m_values);\n    *dst = v;\n}\n\n"
REPL["ga_info"] = CREF + [(GA, "                GetAttributeTo(&values[i], info, i);"), (EVC, GT6 + EVC)]
