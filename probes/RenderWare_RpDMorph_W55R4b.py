"""Wave 55 (R4): fn_804443A0. Retail loads the weights into r0 ahead of the state and copies them
into the data pointer's r31 after it: an expanded inline's argument (evaluated right to left)
copied into its parameter. The start loop as an inline taking state and values as parameters."""
SCORE = ["fn_804443A0"]
OLDB = """    {
        float *values;
        u32 i;
        R1DMorphAtomicAnimation *state;
        values = data->m_values;
        state = data->m_animation;
        state->m_animation = animation;
        state->m_time = 0.0f;
"""
LOOPB = """        for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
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
ANCH = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {\n"
INL_BODY = """    u32 i;
    state->m_animation = animation;
    state->m_time = 0.0f;
""" + "".join(l[4:] + "\n" for l in LOOPB.splitlines()[:-1])
PARAMS = {
 "sv": ("R1DMorphAtomicAnimation *state, float *values", "data->m_animation, data->m_values"),
 "vs": ("float *values, R1DMorphAtomicAnimation *state", "data->m_values, data->m_animation"),
}
TAILS = {
 "aa": ("R1Atomic *atomic, R1DMorphAnimation *animation", "atomic, animation"),
 "na": ("R1DMorphAnimation *animation, R1Atomic *atomic", "animation, atomic"),
}
REPL = {}
for pk, (pd, pa) in PARAMS.items():
    for tk, (td, ta) in TAILS.items():
        for order in ("pt", "tp"):
            decl = pd + ", " + td if order == "pt" else td + ", " + pd
            args = pa + ", " + ta if order == "pt" else ta + ", " + pa
            inl = "static inline void R1DMorphAtomicStart(%s) {\n%s}\n\n" % (decl, INL_BODY)
            REPL["%s_%s_%s" % (pk, tk, order)] = [(ANCH, inl + ANCH), (OLDB + LOOPB, "    R1DMorphAtomicStart(%s);\n" % args)]
