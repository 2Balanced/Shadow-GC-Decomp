"""Wave 53 (agent G4): fn_8043CA7C's set-up block: the region's byte 6 in a local of its own (renumbering it below byte 5)."""
SCORE = ["fn_8043CA7C"]
C = "    curve = first + r[5] * 0x80;\n"
V = "    if (velocity < r[6]) {\n        velocity = r[6];\n    }\n"
D = "    int curveIndex;\n"
REPL = {"base": []}
REPL["a"] = [(D, D + "    int lo;\n"), (C, "    lo = r[6];\n" + C), (V, "    if (velocity < lo) {\n        velocity = lo;\n    }\n")]
REPL["a2"] = [(D, D + "    int lo;\n"), (C, C + "    lo = r[6];\n"), (V, "    if (velocity < lo) {\n        velocity = lo;\n    }\n")]
REPL["a3"] = [("    u8 *sample;\n", "    u8 *sample;\n    int lo;\n"), (C, "    lo = r[6];\n" + C), (V, "    if (velocity < lo) {\n        velocity = lo;\n    }\n")]
REPL["b"] = [(V, "    {\n        int lo = r[6];\n        if (velocity < lo) {\n            velocity = lo;\n        }\n    }\n")]
REPL["c"] = [(D, D + "    int lo;\n"), ("    player = voice->m_group->m_owner;\n", "    player = voice->m_group->m_owner;\n    lo = r[6];\n"), (V, "    if (velocity < lo) {\n        velocity = lo;\n    }\n")]
REPL["d"] = [(D, D + "    int lo;\n"), ("    channel = voice->m_group->m_channel;\n", "    channel = voice->m_group->m_channel;\n    lo = r[6];\n"), (V, "    if (velocity < lo) {\n        velocity = lo;\n    }\n")]
REPL["e"] = [(D, D + "    u8 *cr;\n"), (C, "    cr = first;\n    curve = cr + r[5] * 0x80;\n")]
REPL["f"] = [(C, ""), ("    channel = voice->m_group->m_channel;\n", "    channel = voice->m_group->m_channel;\n" + C)]
REPL["g"] = [(C, ""), ("    sample = (u8 *)table", C + "    sample = (u8 *)table")]
