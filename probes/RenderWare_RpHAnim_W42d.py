"""Wave 42, RenderWare/RpHAnim.c: fn_80446780 (key frame stream size), sizes the back end folds."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
T = "typedef struct R1KF { void *prev; float q[4]; float t[3]; float time; } R1KF;" + NL
def f(pre, body):
    return [(OLD, pre + "u32 fn_80446780(u32 *object) {" + NL + body + "}" + NL)]
REPL = {
    "base": [],
    "nullidx": f(T, "    return object[1] * (u32)&((R1KF *)0)[1];" + NL),
    "ptrdiff": f(T, "    R1KF *k = (R1KF *)0;" + NL + "    return object[1] * ((u8 *)(k + 1) - (u8 *)k);" + NL),
    "offsetof": f(T, "    return object[1] * (u32)&((R1KF *)0)->time + object[1] * 4;" + NL),
    "nullidx2": f(T, "    return (u32)&((R1KF *)0)[object[1]];" + NL),
    "nullidx3": f(T, "    return (u32)((R1KF *)0 + object[1]);" + NL),
}
