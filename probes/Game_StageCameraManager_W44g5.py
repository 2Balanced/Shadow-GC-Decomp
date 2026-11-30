"""Wave 44 (g5): ChangeState's mode pointer (r26 in retail, r27 from GC/2.7), probed with the
colouring model of docs/research-notes.md "How GC/2.7 colours saved registers (wave 44)"."""
SCORE = ["ChangeState__23UnkStageCamera_801CBB30FiP13SetCameraAreaPQ29PJSCamera21ExternalCameraRequest"]
DECL = "    void ChangeState(int state, SetCameraArea *area, ExternalCameraRequest *request);"
F = "void UnkStageCamera_801CBB30::ChangeState(int state, SetCameraArea *area,\n                                          ExternalCameraRequest *request) {"
N = "SetCameraArea *UnkStageCamera_801CBB30::FindPriorityArea("
WRAP = ("void UnkStageCamera_801CBB30::ChangeState(int state, SetCameraArea *area,\n"
        "                                          ExternalCameraRequest *request) {\n"
        "    ChangeStateBody(state, area, request);\n}\n")
REPL = {
    "base": [],
    "body_inline": [
        (DECL, DECL + "\n    void ChangeStateBody(int state, SetCameraArea *area, ExternalCameraRequest *request);"),
        (F, "inline void UnkStageCamera_801CBB30::ChangeStateBody(int state, SetCameraArea *area,\n                                          ExternalCameraRequest *request) {"),
        (N, WRAP + N),
    ],
    "blend_first": [("        int blendKind;\n        const UnkCameraBlend_8000B2C0 *blend;", "        const UnkCameraBlend_8000B2C0 *blend;\n        int blendKind;")],
}

C2 = """        u32 flags = 0;
        SetCameraFlags &areaFlags = area->m_data->m_flags;
        if (areaFlags.Test(5)) {
            flags |= 1;
        }
        if (areaFlags.Test(7)) {
            flags |= 4;
        }
        if (areaFlags.Test(8)) {
            flags |= 8;
        }
        flags |= 2;
"""
HELP = """inline u32 AreaRequestFlags(const SetCameraFlags &areaFlags) {
    u32 flags = 0;
    if (fn_80014E34(&areaFlags.m_bits, 5)) {
        flags |= 1;
    }
    if (fn_80014E34(&areaFlags.m_bits, 7)) {
        flags |= 4;
    }
    if (fn_80014E34(&areaFlags.m_bits, 8)) {
        flags |= 8;
    }
    return flags;
}
"""
C1 = """        int blendKind;
        const UnkCameraBlend_8000B2C0 *blend;
        boost::shared_ptr<CameraMode> mode = m_slot.GetMode();
        u32 flags = m_slot.GetFlags() | 2;
"""
C1b = """        boost::shared_ptr<CameraMode> mode = m_slot.GetMode();
        u32 flags = m_slot.GetFlags() | 2;
        int blendKind;
        const UnkCameraBlend_8000B2C0 *blend;
"""
REPL.update({
    "A1": [(F, HELP + F), (C2, "        u32 flags = AreaRequestFlags(area->m_data->m_flags);\n        flags |= 2;\n")],
    "A2": [(F, HELP + F), (C2, "        u32 flags = AreaRequestFlags(area->m_data->m_flags);\n        flags |= 2;\n"), (C1, C1b)],
    "A3": [(F, HELP.replace("    return flags;", "    flags |= 2;\n    return flags;") + F), (C2, "        u32 flags = AreaRequestFlags(area->m_data->m_flags);\n"), (C1, C1b)],
    "A4": [(C1, C1b)],
})

def helper(sig, pre, obj):
    return ("inline u32 AreaRequestFlags(" + sig + ") {\n" + pre +
            "".join("    if (fn_80014E34(&%s, %d)) {\n        flags |= %d;\n    }\n" % (obj, b, v) for b, v in ((5, 1), (7, 4), (8, 8))) +
            "    return flags;\n}\n")
CALL = "        u32 flags = AreaRequestFlags(%s);\n        flags |= 2;\n"
REPL.update({
    "B1": [(F, helper("const SetCameraData *data", "    u32 flags = 0;\n    const SetCameraFlags &areaFlags = data->m_flags;\n", "areaFlags.m_bits") + F), (C2, CALL % "area->m_data"), (C1, C1b)],
    "B2": [(F, helper("SetCameraArea *area", "    u32 flags = 0;\n    const SetCameraFlags &areaFlags = area->m_data->m_flags;\n", "areaFlags.m_bits") + F), (C2, CALL % "area"), (C1, C1b)],
    "B3": [(F, helper("const SetCameraFlags &areaFlags", "    u32 flags = 0;\n    const u32 *bits = &areaFlags.m_bits;\n", "*bits") + F), (C2, CALL % "area->m_data->m_flags"), (C1, C1b)],
    "B4": [(F, helper("const SetCameraFlags *areaFlags", "    u32 flags = 0;\n", "areaFlags->m_bits") + F), (C2, CALL % "&area->m_data->m_flags"), (C1, C1b)],
    "B5": [(F, helper("u32 flags, const SetCameraFlags &areaFlags", "", "areaFlags.m_bits") + F), (C2, CALL % "0, area->m_data->m_flags"), (C1, C1b)],
    "B6": [(F, helper("const SetCameraFlags &areaFlags, u32 flags", "", "areaFlags.m_bits") + F), (C2, CALL % "area->m_data->m_flags, 0"), (C1, C1b)],
})
