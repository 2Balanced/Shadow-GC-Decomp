"""Wave 49 (agent g2): fn_804210E4's body as an expanded inline function (its early return then
jumps to the inline's exit block), with two levels of inlining for the byte-swap helper inside."""
SCORE = ['fn_804210E4']
SRC = open('src/Game/MotionLib.cpp', encoding="utf-8").read()
a = SRC.index('#pragma opt_pointer_analysis on\nvoid fn_804210E4(u16 *dst, const u16 *src, int count) {')
b = SRC.index('#pragma opt_pointer_analysis reset\n', a) + len('#pragma opt_pointer_analysis reset\n')
TEXT = SRC[a:b]
BODY = """        u16 half[2];
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);
        SwapBytes16((u8 *)&half[1], (u8 *)&half[1], 1);
        dst[0] = half[1];
        dst[1] = half[0];
        src += 2;
        dst += 2;
"""
def inl(loop, nulls="    if (src == 0 || dst == 0) {\n        return;\n    }\n", depth="#pragma inline_depth(2)\n", pa=True, reset="#pragma inline_depth(1)\n"):
    p = "#pragma opt_pointer_analysis on\n" if pa else ""
    r = "#pragma opt_pointer_analysis reset\n" if pa else ""
    return (depth + p + "inline void SwapHalves(u16 *dst, const u16 *src, int count) {\n" + nulls + loop +
            "}\n\nvoid fn_804210E4(u16 *dst, const u16 *src, int count) {\n    SwapHalves(dst, src, count);\n}\n" + r + reset)
FOR = "    for (int i = 0; i < count; i++) {\n" + BODY + "    }\n"
DOWN = "    for (; count > 0; count--) {\n" + BODY + "    }\n"
REPL = {
    "base": [],
    "inl_for": [(TEXT, inl(FOR))],
    "inl_down": [(TEXT, inl(DOWN))],
    "inl_for_nopa": [(TEXT, inl(FOR, pa=False))],
    "inl_for_wrap": [(TEXT, inl("    if (src != 0 && dst != 0) {\n" + FOR.replace("\n    ", "\n        ").replace("    for", "        for", 1) + "    }\n", nulls=""))],
    "inl_for_d3": [(TEXT, inl(FOR, depth="#pragma inline_depth(3)\n"))],
}
REPL.update({
    "fw_for": [(TEXT, inl(FOR, reset=""))],
    "fw_down": [(TEXT, inl(DOWN, reset=""))],
    "fw_for_nopa": [(TEXT, inl(FOR, pa=False, reset=""))],
    "fw_wrap": [(TEXT, inl("    if (src != 0 && dst != 0) {\n" + FOR + "    }\n", nulls="", reset=""))],
})
