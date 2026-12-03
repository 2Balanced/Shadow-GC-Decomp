"""Wave 51 (R1): fn_8044F9E4: the stream count's loop bound in a local / the loop counted down."""
SCORE = ["fn_8044F9E4"]
L = "    if (flags & 0x84) {\n        for (i = 0; i < geometry->numTexCoordSets; i++) {\n            n++;\n        }\n    }\n    return n;\n"
REPL = {
 "cnt": [(L, "    if (flags & 0x84) {\n        s32 count = geometry->numTexCoordSets;\n        for (i = 0; i < count; i++) {\n            n++;\n        }\n    }\n    return n;\n")],
 "cnt2": [("    u32 n = 1;\n    s32 i;\n\n", "    u32 n = 1;\n    s32 i;\n    s32 count = geometry->numTexCoordSets;\n\n"), (L, L.replace("i < geometry->numTexCoordSets", "i < count"))],
 "cnt3": [("    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n\n", "    s32 count = geometry->numTexCoordSets;\n    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n\n"), (L, L.replace("i < geometry->numTexCoordSets", "i < count"))],
}
