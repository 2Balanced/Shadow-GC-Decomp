"""Wave 43, round 6: StretchCallback (2 rows: the yaw's load). The angles bound to a reference to the
returned value, or copied, or read through an inline function that sets the two angles."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SIG = [("param", r"^mr\s+(r\d+),r3$"), ("index", r"^subfe\s+(r\d+),r0,r4$")]
F = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
I = "    int index = param->m_id == 0x1774 ? 0 : 1;\n"
C = "    BkChaos *chaos = static_cast<BkChaos *>(param->m_data);\n"
P0 = "#pragma opt_propagation off\n"
HELP = ("static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {\n    return static_cast<BkChaos *>(param->m_data);\n}\n"
        "static inline float Lean(float scale, u32 index) {\n    return (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n}\n"
        "static inline void SetAngles(float *pitch, float *yaw, const Vec2f &angles) {\n    *pitch = angles.x;\n    *yaw = angles.y;\n}\n")
BASE = [(F, P0 + HELP + F), (I, "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n"), (C, "    BkChaos *chaos = ChaosOf(param);\n")]
A = "        Vec2f angles = fn_8040F760(&direction);\n"
Y = ("        pitch = angles.x;\n        yaw = angles.y;\n        float delta = (1.0f - scale) * (index ? 0.0012f : -0.0012f);\n"
     "        yaw += delta;\n")
YL = "        pitch = angles.x;\n        yaw = angles.y;\n        yaw += Lean(scale, index);\n"
REPL = {
    "ref": BASE + [(A, "        const Vec2f &angles = fn_8040F760(&direction);\n"), (Y, YL)],
    "ctor": BASE + [(A, "        Vec2f angles(fn_8040F760(&direction));\n"), (Y, YL)],
    "setangles": BASE + [(Y, "        SetAngles(&pitch, &yaw, angles);\n        yaw += Lean(scale, index);\n")],
    "ref_setangles": BASE + [(A, "        const Vec2f &angles = fn_8040F760(&direction);\n"),
                             (Y, "        SetAngles(&pitch, &yaw, angles);\n        yaw += Lean(scale, index);\n")],
    "direct": BASE + [(A + Y, "        pitch = fn_8040F760(&direction).x;\n" + "        yaw = fn_8040F760(&direction).y;\n        yaw += Lean(scale, index);\n")],
}
