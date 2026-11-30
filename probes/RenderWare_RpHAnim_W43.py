"""Wave 43, RenderWare/RpHAnim: fn_80446780, the key frame size kept out of constant propagation
(a value made by an increment is materialized with li but not substituted into its uses)."""
SCORE = ["fn_80446780"]
B = """u32 fn_80446780(u32 *object) {
    return object[1] * 0x24;
}
"""
V = {
 "a": """u32 fn_80446780(u32 *object) {
    u32 size = 0;
    size += 0x24;
    return object[1] * size;
}
""",
 "b": """u32 fn_80446780(u32 *object) {
    u32 size = 0;
    size += 0x24;
    return size * object[1];
}
""",
 "c": """u32 fn_80446780(u32 *object) {
    u32 size = 0x23;
    size++;
    return size * object[1];
}
""",
 "d": """u32 fn_80446780(u32 *object) {
    u32 size = 0;
    size += 0x24 * object[1];
    return size;
}
""",
 "e": """u32 fn_80446780(u32 *object) {
    u32 size;
    size = 0x24;
    size *= object[1];
    return size;
}
""",
}
REPL = {k: [(B, v)] for k, v in V.items()}
