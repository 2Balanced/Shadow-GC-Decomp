"""Wave 43, round 5: StretchCallback from round 4's best (2 rows: retail loads the yaw straight into
f28 and adds the lean to it there; GC/2.7 loads it into f4 and adds into f28)."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SIG = [("param", r"^mr\s+(r\d+),r3$"), ("index", r"^subfe\s+(r\d+),r0,r4$")]
F = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
I = "    int index = param->m_id == 0x1774 ? 0 : 1;\n"
C = "    BkChaos *chaos = static_cast<BkChaos *>(param->m_data);\n"
P0 = "#pragma opt_propagation off\n"
HELP = ("static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {\n    return static_cast<BkChaos *>(param->m_data);\n}\n"
        "static inline float Lean(float scale, u32 index) {\n    return (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n}\n"
        "static inline float AddLean(float yaw, float scale, u32 index) {\n    return yaw + (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n}\n")
BASE = [(F, P0 + HELP + F), (I, "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n"), (C, "    BkChaos *chaos = ChaosOf(param);\n")]
Y = ("        pitch = angles.x;\n        yaw = angles.y;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"
     "        yaw += delta;\n")


def v(new):
    return BASE + [(Y, new)]


REPL = {
    "angles_add": v("        angles.y += Lean(scale, index);\n        pitch = angles.x;\n        yaw = angles.y;\n"),
    "yaw_plus": v("        pitch = angles.x;\n        yaw = angles.y;\n        yaw = yaw + Lean(scale, index);\n"),
    "lean_first": v("        pitch = angles.x;\n        yaw = Lean(scale, index) + angles.y;\n"),
    "addlean": v("        pitch = angles.x;\n        yaw = AddLean(angles.y, scale, index);\n"),
    "addlean_yaw": v("        pitch = angles.x;\n        yaw = angles.y;\n        yaw = AddLean(yaw, scale, index);\n"),
    "yaw_first_lean": v("        yaw = angles.y;\n        pitch = angles.x;\n        yaw += Lean(scale, index);\n"),
    "yaw_first_addlean": v("        yaw = AddLean(angles.y, scale, index);\n        pitch = angles.x;\n"),
}
