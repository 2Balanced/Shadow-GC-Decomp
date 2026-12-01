"""Wave 49 (agent g2): SetState's firing collider call: the height and radius arguments."""
SCORE = ["SetState__9CityLaserFi"]
C = "AsVec3f(rotation), halfLength, s_beamRadius, 0);"
H = "        float halfLength = 0.5f * s_beamLength;\n"
REPL = {
    "base": [],
    "expr": [(C, "AsVec3f(rotation), 0.5f * s_beamLength, s_beamRadius, 0);")],
    "radius_local": [(H, H + "        float radius = s_beamRadius;\n"), (C, "AsVec3f(rotation), halfLength, radius, 0);")],
    "radius_after": [(C, "AsVec3f(rotation), halfLength, radius, 0);"), ("        Vector3 rotation(DegToRad(90.0f), 0.0f, 0.0f);\n", "        Vector3 rotation(DegToRad(90.0f), 0.0f, 0.0f);\n        float radius = s_beamRadius;\n")],
    "const_half": [(H, "        const float halfLength = 0.5f * s_beamLength;\n")],
    "half_copy": [(C, "AsVec3f(rotation), (float)halfLength, s_beamRadius, 0);")],
    "mgr_first": [("        m_collider = fn_800C7A84(fn_80021B08(), m_chara,", "        UnkColliderManager_80021B08 *manager = fn_80021B08();\n        m_collider = fn_800C7A84(manager, m_chara,")],
}
