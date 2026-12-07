"""Wave 53 (agent G4): the interpolators and EvaluateTrack return by value through a type with a
constructor (wave 39's shape, the type local to the unit; EvaluateCast keeps its out-parameter call
to GetAttribute)."""
exec(open("probes/Game_csdLoader_W53G4i.py", encoding="utf-8").read().split("REPL = {")[0])
SCORE = SCORE[:4] + [("EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl", "EvaluateTrack__Q24Chao3CSDFffPCQ34Chao3CSD6STracklPl"),
                     ("InterpolateColor__" + P + OLDK, "InterpolateColor__" + P + "f" + K),
                     "EvaluateCast__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD10SSceneInfo"]
B = byval("v", True)[:-2]  # without the EvaluateTrack edits
ET = [
    ("void EvaluateTrack(float frame, float speed, CValue *out, const STrack *track, s32 attr, s32 *playing) {",
     "CValueR EvaluateTrack(float frame, float speed, const STrack *track, s32 attr, s32 *playing) {"),
    ("            *out = track->m_keys[track->m_keyCount - 1].m_value;\n            return;",
     "            return *(const CValueR *)&track->m_keys[track->m_keyCount - 1].m_value;"),
    ("        *out = track->m_keys[0].m_value;\n        return;", "        return *(const CValueR *)&track->m_keys[0].m_value;"),
    ("    case 14:\n        InterpolateConst(frame, out, k0, k1);\n        break;", "    case 14:\n        return InterpolateConst(frame, k0, k1);"),
    ("    case 5:\n        Interpolate(frame, out, k0, k1);\n        break;", "    case 5:\n        return Interpolate(frame, k0, k1);"),
    ("    case 11:\n        InterpolateColor(frame, out, k0, k1);\n        break;\n    default:\n        InterpolateConst(frame, out, k0, k1);\n        break;\n    }\n}",
     "    case 11:\n        return InterpolateColor(frame, k0, k1);\n    }\n    return InterpolateConst(frame, k0, k1);\n}"),
    ("void InterpolateColor(float frame, " + S, "CValueR InterpolateColor(float frame, const SKey *k0, const SKey *k1) {"),
    ("    CValue v;\n    v.m_int = *(s32 *)c;\n    *out = v;\n}", "    CValueR v;\n    *(s32 *)&v = *(s32 *)c;\n    return v;\n}"),
    ("                CValue v;\n                EvaluateTrack(frame, speed, &v, &motion->m_tracks[track], i, &playing);\n                values[i] = v;",
     "                CValueR v = EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);\n                values[i] = *(CValue *)&v;"),
]
C6 = "        CValue v;\n        CValue tmp;\n        Interpolate(frame, &tmp, k0, k1);\n        v = tmp;"
R6 = "        CValueR r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        *out = r;\n        break;\n    }"
REPL = {"base": []}
for cn, c6 in {"a": "        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;",
               "b": "        CValueR v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v = tmp;",
               "c": "        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v = *(CValue *)&tmp;"}.items():
    for rn, r6 in {"a": "        CValueR r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return r;\n    }",
                   "b": "        CValue r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return *(CValueR *)&r;\n    }"}.items():
        REPL[cn + rn] = B + ET + [(C6, c6), ("        CValue r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        *out = r;\n        break;\n    }", r6)]
