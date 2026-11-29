"""Wave 42, RenderWare/RpDMorph.c: fn_804443A0 (set animation): the loops in inline helpers."""
import os
SCORE = ["fn_804443A0"]
NL = chr(10)
F = 'R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {\n    R1DMorphAtomicData *data = R1DMorphAtomicGetData(atomic);\n    if (animation == NULL) {\n        if (data->m_animation != NULL) {\n            u32 i;\n            for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {\n                data->m_animation->m_currentFrames[i] = NULL;\n            }\n            data->m_animation->m_animation = NULL;\n        }\n        return atomic;\n    }\n    if (data->m_animation == NULL && R1DMorphAtomicCreateAnimation(atomic) == NULL) return NULL;\n    if (data->m_values == NULL && R1DMorphAtomicCreateValues(atomic, R1DMorphAtomicGetData(atomic)) == NULL) {\n        return NULL;\n    }\n    {\n        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        values = data->m_values;\n        state = data->m_animation;\n        state->m_animation = animation;\n        state->m_time = 0.0f;\n        for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {\n            if (i < animation->m_numInterpolators && animation->m_interpolators[i].m_frames != NULL) {\n                state->m_currentFrames[i] = animation->m_interpolators[i].m_frames;\n                state->m_frameTimes[i] = 0.0f;\n                *values = animation->m_interpolators[i].m_frames->m_startValue;\n            } else {\n                state->m_currentFrames[i] = NULL;\n                state->m_frameTimes[i] = 0.0f;\n                *values = 0.0f;\n            }\n            values++;\n        }\n    }\n    return atomic;\n}\n'  # the source snapshot this table was written against
L1 = ("        if (data->m_animation != NULL) {" + NL + "            u32 i;" + NL + "            for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {" + NL +
      "                data->m_animation->m_currentFrames[i] = NULL;" + NL + "            }" + NL + "            data->m_animation->m_animation = NULL;" + NL + "        }" + NL)
H1 = ("static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {" + NL +
      "    u32 i;" + NL + "    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {" + NL +
      "        data->m_animation->m_currentFrames[i] = NULL;" + NL + "    }" + NL + "    data->m_animation->m_animation = NULL;" + NL + "}" + NL + NL)
H1b = ("static inline R1Atomic *R1DMorphAtomicStopAnimation(R1Atomic *atomic) {" + NL +
      "    u32 i;" + NL + "    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {" + NL +
      "        R1DMorphAtomicGetData(atomic)->m_animation->m_currentFrames[i] = NULL;" + NL + "    }" + NL + "    R1DMorphAtomicGetData(atomic)->m_animation->m_animation = NULL;" + NL + "    return atomic;" + NL + "}" + NL + NL)
SIG = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {"
REPL = {
    "base": [],
    "h1": [(F, (H1 + F).replace(L1, "        if (data->m_animation != NULL) {" + NL + "            R1DMorphAtomicStopAnimation(atomic, data);" + NL + "        }" + NL))],
}
