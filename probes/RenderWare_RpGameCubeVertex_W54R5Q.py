"""Wave 54 (R5): fn_80466194 registers - colsim: the result (v90) needs one more interference
neighbour so it is pushed after the parameters and coloured first (retail r31)."""
SCORE = ["fn_80466194"]
OLD = "    u32 *result = rwAlloc(headerBytes + total * 4);\n"
REPL = {
 "macro": [(OLD, "    u32 *result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);\n")],
 "id": [(OLD, "    u32 *result = rwId(rwAlloc(headerBytes + total * 4));\n"),
        ("u32 *fn_80466194(", "static inline u32 *rwId(u32 *p) { return p; }\n\nu32 *fn_80466194(")],
 "idm": [(OLD, "    u32 *result = rwId((u32 *)RwMalloc(headerBytes + total * 4, 0x3050D));\n"),
        ("u32 *fn_80466194(", "static inline u32 *rwId(u32 *p) { return p; }\n\nu32 *fn_80466194(")],
 "asg": [(OLD, "    u32 *result;\n"), ("    u32 offset;\n    u32 i;\n    if (result == NULL)", "    u32 offset;\n    u32 i;\n    result = rwAlloc(headerBytes + total * 4);\n    if (result == NULL)")],
 "asgm": [(OLD, "    u32 *result;\n"), ("    u32 offset;\n    u32 i;\n    if (result == NULL)", "    u32 offset;\n    u32 i;\n    result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);\n    if (result == NULL)")],
 "rlast": [(OLD, ""), ("    u32 offset;\n    u32 i;\n    if (result == NULL)", "    u32 offset;\n    u32 i;\n    u32 *result = rwAlloc(headerBytes + total * 4);\n    if (result == NULL)")],
 "rfirst": [(OLD, ""), ("    u32 total = streams * vertices;\n", "    u32 *result;\n    u32 total = streams * vertices;\n"),
            ("    u32 offset;\n    u32 i;\n    if (result == NULL)", "    u32 offset;\n    u32 i;\n    result = rwAlloc(headerBytes + total * 4);\n    if (result == NULL)")],
 "alloc2": [(OLD, "    u32 *result = rwAlloc2(headerBytes + total * 4);\n"),
        ("u32 *fn_80466194(", "static inline u32 *rwAlloc2(u32 size) {\n    u32 *p = (u32 *)RwMalloc(size, 0x3050D);\n    return p;\n}\n\nu32 *fn_80466194(")],
}
