"""Wave 54 (C3): fn_803B90A4 with hi/lo locals: declaration place, block scope, separate names."""
SCORE = ["fn_803B90A4"]
D = "    s32 hi;\n    s32 lo;\n"
P0 = "    u8 *p;\n"
A1 = "                hi = p[1];\n                lo = p[0];\n                *nch = (lo & 0xFF) | ((u16)hi << 8);\n"
A2 = "                hi = p[7];\n                lo = p[6];\n                *nbits = (lo & 0xFF) | ((u16)hi << 8);\n"
REPL = {
 "first": [(D, ""), (P0, D + P0)],
 "lofirst": [(D, "    s32 hi;\n"), (P0, "    s32 lo;\n" + P0)],
 "hifirst": [(D, "    s32 lo;\n"), (P0, "    s32 hi;\n" + P0)],
 "swap": [(D, "    s32 lo;\n    s32 hi;\n")],
 "blk": [(D, ""), (A1, "                {\n                    s32 hi;\n                    s32 lo;\n" + A1 + "                }\n"),
         (A2, "                {\n                    s32 hi;\n                    s32 lo;\n" + A2 + "                }\n")],
 "blk1": [(A1, "                {\n                    s32 hi;\n                    s32 lo;\n" + A1 + "                }\n")],
 "sep": [(D, D + "    s32 hi2;\n    s32 lo2;\n"), (A2, A2.replace("hi", "hi2").replace("lo ", "lo2 ").replace("(lo2 &", "(lo2 &").replace("(lo &", "(lo2 &"))],
 "sepf": [(D, ""), (P0, "    s32 hi2;\n    s32 lo2;\n" + D + P0), (A2, A2.replace("hi", "hi2").replace("lo =", "lo2 =").replace("(lo &", "(lo2 &"))],
}
LOX = {
 "l1": "(((s8 *)p)[%d] & 0xFF)",
 "l2": "((s32)((s8 *)p)[%d] & 0xFF)",
 "l3": "(u8)((s8 *)p)[%d]",
 "l4": "((u32)((s8 *)p)[%d] & 0xFF)",
 "l5": "(p[%d] & 0xFF)",
 "l6": "((s16)p[%d] & 0xFF)",
 "l7": "((s32)(s16)p[%d] & 0xFF)",
}
for k, v in LOX.items():
    for o in ["a", "b"]:
        def mk(h, l, d, v=v, o=o):
            lx = v % l
            e = "%s | ((u16)hi << 8)" % lx if o == "a" else "((u16)hi << 8) | %s" % lx
            return "                hi = p[%d];\n                *%s = %s;\n" % (h, d, e)
        REPL["x%s%s" % (k, o)] = [(D, "    s32 hi;\n"), (A1, mk(1, 0, "nch")), (A2, mk(7, 6, "nbits"))]
