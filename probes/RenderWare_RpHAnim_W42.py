"""Wave 42, RenderWare/RpHAnim.c: fn_80446780 (key frame stream size), li + mullw."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
REPL = {
    "base": [],
    "sconst": [(OLD, "static const u32 s_keyFrameSize = 0x24;" + NL + "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * s_keyFrameSize;" + NL + "}" + NL)],
    "sconst_s": [(OLD, "static const s32 s_keyFrameSize = 0x24;" + NL + "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * s_keyFrameSize;" + NL + "}" + NL)],
    "struct": [(OLD, "static const struct { u32 a; u32 size; } s_info = {0, 0x24};" + NL + "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * s_info.size;" + NL + "}" + NL)],
    "local": [(OLD, "u32 fn_80446780(u32 *object) {" + NL + "    u32 size = 0x24;" + NL + "    return object[1] * size;" + NL + "}" + NL)],
    "localc": [(OLD, "u32 fn_80446780(u32 *object) {" + NL + "    const u32 size = 0x24;" + NL + "    return size * object[1];" + NL + "}" + NL)],
    "s16": [(OLD, "u32 fn_80446780(u32 *object) {" + NL + "    return (s32)object[1] * (s16)0x24;" + NL + "}" + NL)],
    "volatile_s": [(OLD, "static u32 s_keyFrameSize = 0x24;" + NL + "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * s_keyFrameSize;" + NL + "}" + NL)],
}
