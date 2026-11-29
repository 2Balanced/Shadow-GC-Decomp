"""Wave 42, RenderWare/RpHAnim.c: fn_80446780, the constant on the left."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
def f(body):
    return [(OLD, "u32 fn_80446780(u32 *object) {" + NL + body + "}" + NL)]
REPL = {
    "base": [],
    "left": f("    return 0x24 * object[1];" + NL),
    "sizeofl": f("    return sizeof(u32[9]) * object[1];" + NL),
    "sl": f("    return (s32)0x24 * (s32)object[1];" + NL),
    "ul": f("    return 0x24u * object[1];" + NL),
    "sh": f("    return (object[1] << 5) + (object[1] << 2);" + NL),
}
