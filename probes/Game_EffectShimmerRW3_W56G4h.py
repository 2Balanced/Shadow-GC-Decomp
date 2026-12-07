"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw), case 1's distance: retail keeps the local's
node (between freq and limit), ours merges it into the call-result copy. Forms of the call and the
local (applied to a base source given by the evaluation script)."""
D0 = ("                    float distance = fn_8000FEE4(m_points[offset].x * m_points[offset].x +\n"
      "                                                 m_points[offset].y * m_points[offset].y);\n")
ARG = "m_points[offset].x * m_points[offset].x +\n                                                 m_points[offset].y * m_points[offset].y"
REPL = {
    "base": [],
    "const": [(D0, D0.replace("float distance", "const float distance"))],
    "split": [(D0, "                    float distance;\n                    distance = fn_8000FEE4(" + ARG + ");\n")],
    "cast": [(D0, D0.replace("= fn_8000FEE4(", "= static_cast<float>(fn_8000FEE4(").replace(");\n", "));\n"))],
    "reg": [(D0, D0.replace("float distance", "register float distance"))],
    "inl": [("extern \"C\" {\n", "extern \"C\" {\nfloat fn_8000FEE4(float x);\n}\nstatic inline float SqrtF(float x) {\n    return fn_8000FEE4(x);\n}\nextern \"C\" {\n"),
            (D0, D0.replace("fn_8000FEE4(", "SqrtF("))],
    "decltop": [(D0, "                    distance = fn_8000FEE4(" + ARG + ");\n"),
                ("        float limit = (s32)field_0x13C;\n", "        float limit = (s32)field_0x13C;\n        float distance;\n")],
}
HEAD = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
TAIL = "        fn_804854B4(camera);\n    }\n}\n"
IDI = ("extern \"C\" {\n", "static inline float KeepF(float x) {\n    return x;\n}\nextern \"C\" {\n")


def prag(*names):
    return [(HEAD, "#pragma pool_data on\n" + "".join("#pragma %s\n" % n for n in names) + "void EffectShimmerRW3::vf_0x10() {")]


REPL.update({
    "idinl": [IDI, (D0, D0.replace("= fn_8000FEE4(", "= KeepF(fn_8000FEE4(").replace(");\n", "));\n"))],
    "prop_lt": prag("opt_propagation off", "opt_lifetimes off"),
    "lt": prag("opt_lifetimes off"),
})
AMP = ("                    if (distance > 0.0001f) {\n"
       "                        amplitude /= distance;\n"
       "                    } else {\n"
       "                        amplitude = 0.0f;\n"
       "                    }\n")
AMP2 = ("                    if (distance > 0.0001f) {\n"
        "                        distance = amplitude / distance;\n"
        "                    } else {\n"
        "                        distance = 0.0f;\n"
        "                    }\n")
USE_X = "(scale * (amplitude * m_points[offset].x))"
USE_Y = "(scale * (amplitude * m_points[offset].y))"
REPL.update({
    "reuse": [(AMP, AMP2), (USE_X, USE_X.replace("amplitude", "distance")), (USE_Y, USE_Y.replace("amplitude", "distance"))],
})
