"""Wave 42, RenderWare/RpHAnim.c: fn_80446780, the size from const data the back end folds."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
def f(pre, body):
    return [(OLD, pre + "u32 fn_80446780(u32 *object) {" + NL + body + "}" + NL)]
REPL = {
    "base": [],
    "sarr": f("static const u32 s_sizes[1] = {0x24};" + NL, "    return object[1] * s_sizes[0];" + NL),
    "sarr_l": f("static const u32 s_sizes[1] = {0x24};" + NL, "    return s_sizes[0] * object[1];" + NL),
    "garr": f("const u32 s_sizes[1] = {0x24};" + NL, "    return object[1] * s_sizes[0];" + NL),
    "gvar": f("const u32 s_size = 0x24;" + NL, "    return object[1] * s_size;" + NL),
    "gvar_l": f("const u32 s_size = 0x24;" + NL, "    return s_size * object[1];" + NL),
    "sstruct_l": f("static const struct { u32 size; } s_info = {0x24};" + NL, "    return s_info.size * object[1];" + NL),
    "sarr2": f("static const u32 s_sizes[2] = {0x24, 0};" + NL, "    return s_sizes[0] * object[1];" + NL),
}
