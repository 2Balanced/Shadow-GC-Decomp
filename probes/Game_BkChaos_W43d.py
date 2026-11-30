"""Wave 43, round 4: StretchCallback from round 3's best (propagation off, the u32 ternary index,
the chaos through an inline function: 3 rows, retail loads the yaw straight into f28 and adds the
lean to it): the yaw update spelled other ways."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SIG = [("param", r"^mr\s+(r\d+),r3$"), ("index", r"^subfe\s+(r\d+),r0,r4$")]
F = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
I = "    int index = param->m_id == 0x1774 ? 0 : 1;\n"
C = "    BkChaos *chaos = static_cast<BkChaos *>(param->m_data);\n"
P0 = "#pragma opt_propagation off\n"
HELP = ("static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {\n    return static_cast<BkChaos *>(param->m_data);\n}\n"
        "static inline float Lean(float scale, u32 index) {\n    return (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n}\n")
BASE = [(F, P0 + HELP + F), (I, "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n"), (C, "    BkChaos *chaos = ChaosOf(param);\n")]
Y = ("        pitch = angles.x;\n        yaw = angles.y;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"
     "        yaw += delta;\n")


def v(new):
    return BASE + [(Y, new)]


REPL = {
    "base": BASE,
    "nodelta": v("        pitch = angles.x;\n        yaw = angles.y;\n        yaw += (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"),
    "sum": v("        pitch = angles.x;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n        yaw = angles.y + delta;\n"),
    "delta_first": v("        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n        pitch = angles.x;\n"
                     "        yaw = angles.y;\n        yaw += delta;\n"),
    "yaw_first": v("        yaw = angles.y;\n        pitch = angles.x;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"
                   "        yaw += delta;\n"),
    "lean_inline": v("        pitch = angles.x;\n        yaw = angles.y;\n        yaw += Lean(scale, index);\n"),
    "lean_inline_sum": v("        pitch = angles.x;\n        yaw = angles.y + Lean(scale, index);\n"),
    "delta_named_first": v("        pitch = angles.x;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"
                           "        yaw = angles.y;\n        yaw += delta;\n"),
    "factor": v("        pitch = angles.x;\n        yaw = angles.y;\n        float factor = index ? 0.0012f : -0.0012f;\n"
                "        yaw += (1.0f - scale) * factor;\n"),
}
