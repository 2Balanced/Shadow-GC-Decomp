"""Wave 52 (R4): fn_804443A0, spellings of the weights pointer's read that could leave the load in
a temporary copied into the variable (retail lwz r0 ... mr r31,r0)."""
import os
SCORE = ["fn_804443A0"]
V = "        values = data->m_values;\n        state = data->m_animation;\n"
D = "        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n"
ANCH = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {"
GV = "static inline void *R1DMorphValuesV(R1DMorphAtomicData *d) { return d->m_values; }\nstatic inline float *R1DMorphValuesF(R1DMorphAtomicData *d) { float *v = d->m_values; return v; }\n\n"
REPL = {
    "cur": [],
    "voidcast": [(V, "        values = (float *)(void *)data->m_values;\n        state = data->m_animation;\n")],
    "idx0": [(V, "        values = &data->m_values[0];\n        state = data->m_animation;\n")],
    "tmp": [(V, "        {\n            float *v = data->m_values;\n            values = v;\n        }\n        state = data->m_animation;\n")],
    "getV": [(ANCH, GV + ANCH), (V, "        values = (float *)R1DMorphValuesV(data);\n        state = data->m_animation;\n")],
    "getF": [(ANCH, GV + ANCH), (V, "        values = R1DMorphValuesF(data);\n        state = data->m_animation;\n")],
    "getV_after": [(ANCH, GV + ANCH), (V, "        state = data->m_animation;\n        values = (float *)R1DMorphValuesV(data);\n")],
    "u8p": [(D, "        u8 *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n"),
            (V, "        values = (u8 *)data->m_values;\n        state = data->m_animation;\n"),
            ("                *values = animation->m_interpolators[i].m_frames->m_startValue;", "                *(float *)values = animation->m_interpolators[i].m_frames->m_startValue;"),
            ("                *values = 0.0f;\n            }\n            values++;", "                *(float *)values = 0.0f;\n            }\n            values += sizeof(float);")],
    "u32p": [(D, "        u32 *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n"),
            (V, "        values = (u32 *)data->m_values;\n        state = data->m_animation;\n"),
            ("                *values = animation->m_interpolators[i].m_frames->m_startValue;", "                *(float *)values = animation->m_interpolators[i].m_frames->m_startValue;"),
            ("                *values = 0.0f;\n            }\n            values++;", "                *(float *)values = 0.0f;\n            }\n            values++;")],
}
