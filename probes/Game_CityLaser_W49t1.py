"""Wave 49 (t1, tools/schedtrace.py): SetState. The stack argument's store (stw r0,8(r1)) gets a
memory edge to the s_beamRadius load (latency 2), which keeps the load late; variants that read
the radius before the call or make it const."""
SCORE = ["SetState__9CityLaserFi"]
A = "static float s_beamRadius = DynamicFloat(10.0f);"
B = "static float s_beamLength = DynamicFloat(500.0f);"
CALL = """        m_collider = fn_800C7A84(fn_80021B08(), m_chara, 0x40000, 15, 0, AsVec3f(offset),
                                 AsVec3f(rotation), halfLength, s_beamRadius, 0);"""
REPL = {
    "constR": [(A, A.replace("static float", "static const float"))],
    "constRL": [(A, A.replace("static float", "static const float")), (B, B.replace("static float", "static const float"))],
    "localR": [(CALL, "        float radius = s_beamRadius;\n" + CALL.replace("s_beamRadius", "radius"))],
    "localR2": [("        float halfLength = 0.5f * s_beamLength;\n        Vector3 offset(0.0f, halfLength, 0.0f);",
                 "        float halfLength = 0.5f * s_beamLength;\n        float radius = s_beamRadius;\n        Vector3 offset(0.0f, halfLength, 0.0f);"),
                (CALL, CALL.replace("s_beamRadius", "radius"))],
}
