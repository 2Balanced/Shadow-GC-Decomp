"""Wave 45 (w1), RpDMorph fn_804443A0: the weights pointer through inline getters."""
SCORE = ["fn_804443A0"]
A = "R1Atomic *fn_804443A0("
VAL = "        values = data->m_values;\n"
G = {
 "g1": ("static inline float *DMorphGetValues(R1DMorphAtomicData *data) {\n    return data->m_values;\n}\n\n", "        values = DMorphGetValues(data);\n"),
 "g2": ("static inline float *DMorphGetValues(R1Atomic *atomic) {\n    return R1DMorphAtomicGetData(atomic)->m_values;\n}\n\n", "        values = DMorphGetValues(atomic);\n"),
 "g3": ("static inline void *DMorphGetValues(R1Atomic *atomic) {\n    return R1DMorphAtomicGetData(atomic)->m_values;\n}\n\n", "        values = (float *)DMorphGetValues(atomic);\n"),
 "g4": ("static inline float *DMorphGetValues(const R1Atomic *atomic) {\n    return R1DMorphAtomicGetData(atomic)->m_values;\n}\n\n", "        values = DMorphGetValues(atomic);\n"),
}
REPL = {k: [(A, h + A), (VAL, v)] for k, (h, v) in G.items()}
