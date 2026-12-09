"""Wave 60 (agent G4): EffectShimmerRW3::vf_0x10 (Draw), wave 59 source (152 rows, 10 blind).
Forms that might keep `distance` (the sqrt result) in a node of its own instead of the call
result's back-end temporary (copy propagation folds a float local into it unless a use is a move,
or a use is reached by a second definition or by a path without the copy).

Rows as measured (see the end of the file for the alloctrace verdicts):
"""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

DIST = ("                    distance = fn_8000FEE4(m_points[offset].x * m_points[offset].x +\n"
        "                                           m_points[offset].y * m_points[offset].y);\n")
DRAWANCH = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
IF0 = ("                        amplitude = m_amplitude.x * std::sin(distance * freq + phase);\n"
       "                        ended = false;\n")
ELSE0 = ("                        float t = (m_phaseX - distance * m_cycle.x / m_waveLength.x) / m_cycle.x;\n")
DIV = ("                    if (distance > 0.0001f) {\n"
       "                        amplitude /= distance;\n"
       "                    } else {\n"
       "                        amplitude = 0.0f;\n"
       "                    }\n")
SAMEF = "static inline float SameF(float x) {\n    return x;\n}\n\n"

REPL = {
    # the sum first into distance, then the root over it
    "sum2": [(DIST, "                    distance = m_points[offset].x * m_points[offset].x +\n"
                    "                               m_points[offset].y * m_points[offset].y;\n"
                    "                    distance = fn_8000FEE4(distance);\n")],
    # a self-copy on one path: the later uses are reached by two definitions
    "self_if": [(IF0, IF0 + "                        distance = distance;\n")],
    "self_else": [(ELSE0, "                        distance = distance;\n" + ELSE0)],
    "self_both": [(IF0, IF0 + "                        distance = distance;\n"),
                  (ELSE0, "                        distance = distance;\n" + ELSE0)],
    "self_after": [(DIV, "                    distance = distance;\n" + DIV)],
    # the same through an identity inline
    "same_if": [(DRAWANCH, SAMEF + DRAWANCH),
                (IF0, IF0 + "                        distance = SameF(distance);\n")],
    "same_def": [(DRAWANCH, SAMEF + DRAWANCH),
                 (DIST, DIST.replace("distance = fn_8000FEE4(", "distance = SameF(fn_8000FEE4(").replace(".y);\n", ".y));\n"))],
    "same_def_np": [(DRAWANCH, SAMEF + "#pragma opt_propagation off\n" + DRAWANCH),
                    (DIST, DIST.replace("distance = fn_8000FEE4(", "distance = SameF(fn_8000FEE4(").replace(".y);\n", ".y));\n"))],
    # distance passed as is to an inline that does the arithmetic
    "inl_div": [(DRAWANCH, "static inline float Attenuate(float a, float d) {\n"
                           "    if (d > 0.0001f) {\n        a /= d;\n    } else {\n        a = 0.0f;\n    }\n"
                           "    return a;\n}\n\n" + DRAWANCH),
                (DIV, "                    amplitude = Attenuate(amplitude, distance);\n")],
    "inl_sin": [(DRAWANCH, "static inline float Ripple(float d, float f, float p) {\n"
                           "    return std::sin(d * f + p);\n}\n\n" + DRAWANCH),
                (IF0, "                        amplitude = m_amplitude.x * Ripple(distance, freq, phase);\n"
                      "                        ended = false;\n")],
    "inl_sin_w": [(DRAWANCH, "static inline float Ripple(float d, float f, float p) {\n"
                             "    d = d * f + p;\n    return std::sin(d);\n}\n\n" + DRAWANCH),
                  (IF0, "                        amplitude = m_amplitude.x * Ripple(distance, freq, phase);\n"
                        "                        ended = false;\n")],
    # an inline-asm copy (moves the inline assembler makes are not propagated)
    "asm_fmr": [(DIST, "                    {\n"
                       "                        float root = fn_8000FEE4(m_points[offset].x * m_points[offset].x +\n"
                       "                                                 m_points[offset].y * m_points[offset].y);\n"
                       "                        asm { fmr distance, root }\n"
                       "                    }\n")],
}

# Results (Draw rows, register-blind rows, instructions; wave-59 source = 152/10/914; these tables
# are relative to the wave-59 source):
#   sum2, self_if, self_else, self_after, same_if, same_def, inl_sin, inl_sin_w: 152 (distance
#   still merged into the call-result copy); self_both 153 (node kept, as a later web);
#   same_def_np 239 (915); inl_div 144 (915); asm_fmr: build fails (an asm operand must be a
#   register variable).
