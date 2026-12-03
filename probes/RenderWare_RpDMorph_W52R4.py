"""Wave 52 (R4): fn_804443A0, the start loop as an inline function that steps the weights pointer
it is passed (a parameter written to keeps the argument a variable: retail's lwz r0 + mr r31,r0)."""
import os
SCORE = ["fn_804443A0"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpDMorph.c"), encoding="utf-8").read().replace("\r\n", "\n")
OLD = """    {
        float *values;
        u32 i;
        R1DMorphAtomicAnimation *state;
        values = data->m_values;
        state = data->m_animation;
        state->m_animation = animation;
        state->m_time = 0.0f;
        for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
            if (i < animation->m_numInterpolators && animation->m_interpolators[i].m_frames != NULL) {
                state->m_currentFrames[i] = animation->m_interpolators[i].m_frames;
                state->m_frameTimes[i] = 0.0f;
                *values = animation->m_interpolators[i].m_frames->m_startValue;
            } else {
                state->m_currentFrames[i] = NULL;
                state->m_frameTimes[i] = 0.0f;
                *values = 0.0f;
            }
            values++;
        }
    }
"""
assert OLD in _o
LOOP = """    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
        if (i < animation->m_numInterpolators && animation->m_interpolators[i].m_frames != NULL) {
            state->m_currentFrames[i] = animation->m_interpolators[i].m_frames;
            state->m_frameTimes[i] = 0.0f;
            *values = animation->m_interpolators[i].m_frames->m_startValue;
        } else {
            state->m_currentFrames[i] = NULL;
            state->m_frameTimes[i] = 0.0f;
            *values = 0.0f;
        }
        values++;
    }
"""
ANCH = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {"
PARAMS = {
    "asav": ("R1Atomic *atomic, R1DMorphAtomicAnimation *state, R1DMorphAnimation *animation, float *values", "atomic, state, animation, data->m_values"),
    "asva": ("R1Atomic *atomic, R1DMorphAtomicAnimation *state, float *values, R1DMorphAnimation *animation", "atomic, state, data->m_values, animation"),
    "avsa": ("R1Atomic *atomic, float *values, R1DMorphAtomicAnimation *state, R1DMorphAnimation *animation", "atomic, data->m_values, state, animation"),
    "aasv": ("R1Atomic *atomic, R1DMorphAnimation *animation, R1DMorphAtomicAnimation *state, float *values", "atomic, animation, state, data->m_values"),
    "vasa": ("float *values, R1Atomic *atomic, R1DMorphAtomicAnimation *state, R1DMorphAnimation *animation", "data->m_values, atomic, state, animation"),
}
REPL = {"cur": []}
for k, (pp, args) in PARAMS.items():
    for where in ("caller", "helper"):
        head = "    u32 i;\n"
        if where == "helper":
            head += "    state->m_animation = animation;\n    state->m_time = 0.0f;\n"
            call = "    {\n        R1DMorphAtomicAnimation *state = data->m_animation;\n        R1DMorphAtomicStartAnimation(%s);\n    }\n" % args
        else:
            call = ("    {\n        R1DMorphAtomicAnimation *state = data->m_animation;\n        state->m_animation = animation;\n"
                    "        state->m_time = 0.0f;\n        R1DMorphAtomicStartAnimation(%s);\n    }\n" % args)
        fn = "static inline void R1DMorphAtomicStartAnimation(%s) {\n%s%s}\n\n" % (pp, head, LOOP)
        REPL["%s_%s" % (k, where)] = [(ANCH, fn + ANCH), (OLD, call)]
        # state read inside from the atomic's data
        if "state" in pp:
            pass
