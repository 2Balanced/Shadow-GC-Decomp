"""Wave 42, RenderWare/RpHAnim.c: fn_80446780 (key frame stream size), li + mullw, round 2."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
def f(pre, body):
    return [(OLD, pre + "u32 fn_80446780(u32 *object) {" + NL + body + "}" + NL)]
REPL = {
    "base": [],
    "inl": f("static inline u32 R1Mul(u32 count, u32 size) {" + NL + "    return count * size;" + NL + "}" + NL, "    return R1Mul(object[1], 0x24);" + NL),
    "inl2": f("static inline u32 R1Mul(u32 size, u32 count) {" + NL + "    return size * count;" + NL + "}" + NL, "    return R1Mul(0x24, object[1]);" + NL),
    "ll": f("", "    return (u32)((long long)object[1] * 0x24);" + NL),
    "ull": f("", "    return (u32)((unsigned long long)object[1] * 0x24ULL);" + NL),
    "ll2": f("", "    long long n = object[1];" + NL + "    return (u32)(n * 0x24);" + NL),
    "dbl": f("", "    return (u32)(s32)((s32)object[1] * (s32)sizeof(u32[9]));" + NL),
}
