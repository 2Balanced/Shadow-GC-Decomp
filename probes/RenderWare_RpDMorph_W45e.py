"""Wave 45 (w1), RpDMorph fn_804443A0: one exit for the stop and start paths, the stop loop's
offset as a variable of its own."""
SCORE = ["fn_804443A0"]
STOP = """static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {
    u32 i;
    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
        data->m_animation->m_currentFrames[i] = NULL;
    }
    data->m_animation->m_animation = NULL;
}
"""
S = {
 "s0": STOP,
 "s1": """static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {
    u32 i;
    u32 offset;
    for (i = 0, offset = 0; i < fn_80443A54(atomic->m_geometry); offset += sizeof(R1DMorphFrame *), i++) {
        *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
    }
    data->m_animation->m_animation = NULL;
}
""",
 "s2": """static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {
    u32 offset;
    u32 i;
    for (offset = 0, i = 0; i < fn_80443A54(atomic->m_geometry); offset += sizeof(R1DMorphFrame *), i++) {
        *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
    }
    data->m_animation->m_animation = NULL;
}
""",
 "s3": """static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {
    u32 i;
    u32 offset;
    for (offset = 0, i = 0; i < fn_80443A54(atomic->m_geometry); i++, offset += sizeof(R1DMorphFrame *)) {
        *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
    }
    data->m_animation->m_animation = NULL;
}
""",
}
HEAD = """    if (animation == NULL) {
        if (data->m_animation != NULL) {
            R1DMorphAtomicStopAnimation(atomic, data);
        }
        return atomic;
    }
    if (data->m_animation == NULL && R1DMorphAtomicCreateAnimation(atomic) == NULL) return NULL;
"""
TAIL = """            values++;
        }
    }
    return atomic;
}
"""
R1H = """    if (animation == NULL) {
        if (data->m_animation != NULL) {
            R1DMorphAtomicStopAnimation(atomic, data);
        }
    } else {
    if (data->m_animation == NULL && R1DMorphAtomicCreateAnimation(atomic) == NULL) return NULL;
"""
R1T = """            values++;
        }
    }
    }
    return atomic;
}
"""
REPL = {}
for sk, sv in S.items():
    for rk in ("r0", "r1"):
        r = []
        if sk != "s0":
            r.append((STOP, sv))
        if rk == "r1":
            r += [(HEAD, R1H), (TAIL, R1T)]
        if r:
            REPL[sk + rk] = r
