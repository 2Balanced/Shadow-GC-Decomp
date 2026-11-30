"""Wave 43, RenderWare/RpDMorphGeometry: fn_80442C24, the allocator's declared parameter types
(they steer the argument scheduling)."""
SCORE = ["fn_80442C24"]
A = """static inline void *rwAlloc(u32 size, u32 tag) {
    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, tag);
}"""
V = {}
for a in ["s32", "u32", "int", "unsigned long"]:
    for b in ["s32", "u32", "int", "unsigned long"]:
        if (a, b) == ("u32", "u32"):
            continue
        V[(a + "_" + b).replace(" ", "")] = """static inline void *rwAlloc(u32 size, u32 tag) {
    return ((void *(*)(%s, %s))*(u32 *)(lbl_805F15B4 + 0x108))(size, tag);
}""" % (a, b)
V["param_s32"] = """static inline void *rwAlloc(s32 size, u32 tag) {
    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, tag);
}"""
V["tag_s32"] = """static inline void *rwAlloc(u32 size, s32 tag) {
    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, tag);
}"""
REPL = {k: [(A, v)] for k, v in V.items()}
