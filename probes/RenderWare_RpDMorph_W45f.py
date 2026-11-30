"""Wave 45 (w1), RpDMorph fn_804443A0 on top of W45e's s3r1: the stop loop in place, the weights'
pointer read through a converting getter or after the state."""
SCORE = ["fn_804443A0"]
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpDMorph_W45e.py")).read().split("REPL = {}")[0])
BASE = [(STOP, S["s3"]), (HEAD, R1H), (TAIL, R1T)]
VAL = """        values = data->m_values;
        state = data->m_animation;
"""
INPLACE_OLD = """        if (data->m_animation != NULL) {
            R1DMorphAtomicStopAnimation(atomic, data);
        }
    } else {"""
INPLACE = """        if (data->m_animation != NULL) {
            u32 i;
            u32 offset;
            for (offset = 0, i = 0; i < fn_80443A54(atomic->m_geometry); i++, offset += sizeof(R1DMorphFrame *)) {
                *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
            }
            data->m_animation->m_animation = NULL;
        }
    } else {"""
INPLACE2 = INPLACE.replace("""            u32 i;
            u32 offset;
            for (offset = 0, i = 0; i < fn_80443A54(atomic->m_geometry); i++, offset += sizeof(R1DMorphFrame *)) {
                *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
            }""", """            u32 i;
            for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
                data->m_animation->m_currentFrames[i] = NULL;
            }""")
GET = "static inline void *DMorphValues(R1DMorphAtomicData *data) {\n    return data->m_values;\n}\n\nR1Atomic *fn_804443A0("
REPL = {
 "base": BASE,
 "inplace": BASE + [(INPLACE_OLD, INPLACE)],
 "inplace2": BASE + [(INPLACE_OLD, INPLACE2)],
 "val_after": BASE + [(VAL, "        state = data->m_animation;\n        values = data->m_values;\n")],
 "val_get": BASE + [("R1Atomic *fn_804443A0(", GET), (VAL, "        values = (float *)DMorphValues(data);\n        state = data->m_animation;\n")],
 "val_get_after": BASE + [("R1Atomic *fn_804443A0(", GET), (VAL, "        state = data->m_animation;\n        values = (float *)DMorphValues(data);\n")],
}
