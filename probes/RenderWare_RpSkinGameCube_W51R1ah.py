"""Wave 51 (R1): fn_8044F9E4: the stream count's counter and bound as block locals."""
SCORE = ["fn_8044F9E4"]
L = "    if (flags & 0x84) {\n        s32 count = geometry->numTexCoordSets;\n        for (i = 0; i < count; i++) {\n            n++;\n        }\n    }\n"
D = "    u32 n = 1;\n    s32 i;\n\n"
REPL = {
 "a": [(D, "    u32 n = 1;\n\n"), (L, "    if (flags & 0x84) {\n        s32 count = geometry->numTexCoordSets;\n        s32 i;\n\n        for (i = 0; i < count; i++) {\n            n++;\n        }\n    }\n")],
 "b": [(D, "    u32 n = 1;\n\n"), (L, "    if (flags & 0x84) {\n        s32 i;\n        s32 count = geometry->numTexCoordSets;\n\n        for (i = 0; i < count; i++) {\n            n++;\n        }\n    }\n")],
 "c": [(L, "    if (flags & 0x84) {\n        s32 count;\n\n        i = 0;\n        count = geometry->numTexCoordSets;\n        for (; i < count; i++) {\n            n++;\n        }\n    }\n")],
 "d": [(D, "    s32 i;\n    u32 n = 1;\n\n")],
 "e": [("    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n\n    if (flags & 0x10) {\n        n++;", "    s32 i;\n    u32 flags = geometry->flags;\n    u32 n = 1;\n\n    if (flags & 0x10) {\n        n++;")],
}
