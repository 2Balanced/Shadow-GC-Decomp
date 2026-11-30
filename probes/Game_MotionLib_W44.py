"""Wave 44: fn_804210E4. Retail's hoisted r1+10 sits in a block of its own at the end of the
function, entered by the null test's bne and leaving with a b to the loop guard: the loop entry
edge was split, so the guard block was the bne's own target (no block between the test and the
loop)."""
SCORE = ['fn_804210E4']
SRC = open('src/Game/MotionLib.cpp', encoding="utf-8").read()
a = SRC.index('void fn_804210E4(u16 *dst, const u16 *src, int count) {')
b = SRC.index('#pragma opt_pointer_analysis reset', a)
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
HEAD = "void fn_804210E4(u16 *dst, const u16 *src, int count) {\n"
NULLS = "    if (src == 0 || dst == 0) {\n        return;\n    }\n"
REPL = {"base": []}
def v(name, text):
    REPL[name] = [(TEXT, text)]
v("for_noinit_down", HEAD + NULLS + "    for (; count > 0; count--) {\n" + BODY + "    }\n}\n")
v("while_down", HEAD + NULLS + "    while (count > 0) {\n" + BODY + "        count--;\n    }\n}\n")
v("while_postdec", HEAD + NULLS + "    while (count-- > 0) {\n" + BODY + "    }\n}\n")
v("for_noinit_i", HEAD + "    int i = 0;\n" + NULLS + "    for (; i < count; i++) {\n" + BODY + "    }\n}\n")
v("for_i_first", HEAD + "    int i;\n" + NULLS + "    for (i = 0; i < count; i++) {\n" + BODY + "    }\n}\n")
v("if_wrap_down", HEAD + "    if (src != 0 && dst != 0) {\n        for (; count > 0; count--) {\n" + BODY + "        }\n    }\n}\n")
v("do_guard", HEAD + NULLS + "    if (count > 0) {\n        do {\n" + BODY + "        } while (--count > 0);\n    }\n}\n")
v("goto_form", HEAD + "    if (src == 0) goto done;\n    if (dst != 0) goto loop;\n    goto done;\nloop:\n    for (; count > 0; count--) {\n" + BODY + "    }\ndone:;\n}\n")
v("goto_form_i", HEAD + "    int i;\n    if (src == 0) goto done;\n    if (dst != 0) goto loop;\n    goto done;\nloop:\n    for (i = 0; i < count; i++) {\n" + BODY + "    }\ndone:;\n}\n")
# the helper called through the non-inline-looking nested inline of the whole function
# top-tested loops: the header then has the back edge as a second predecessor
v("forever_break", HEAD + NULLS + "    for (;;) {\n        if (count <= 0) {\n            break;\n        }\n" + BODY + "        count--;\n    }\n}\n")
v("forever_break_i", HEAD + NULLS + "    for (int i = 0;; i++) {\n        if (i >= count) {\n            break;\n        }\n" + BODY + "    }\n}\n")
v("goto_loop", HEAD + NULLS + "loop:\n    if (count > 0) {\n" + BODY + "        count--;\n        goto loop;\n    }\n}\n")
v("goto_loop_i", HEAD + NULLS + "    int i = 0;\nloop:\n    if (i < count) {\n" + BODY + "        i++;\n        goto loop;\n    }\n}\n")
v("forever_return", HEAD + NULLS + "    for (;;) {\n        if (count <= 0) {\n            return;\n        }\n" + BODY + "        count--;\n    }\n}\n")
v("while1_break_pre", HEAD + NULLS + "    while (1) {\n        if (!(count > 0)) break;\n" + BODY + "        --count;\n    }\n}\n")
# optimize for speed around the function (the unroller's remainder loops have such tail blocks)
PA = "#pragma opt_pointer_analysis on\n"
REPL["speed"] = [(PA + TEXT, "#pragma optimize_for_size off\n" + PA + TEXT + "#pragma optimize_for_size reset\n")]
REPL["speed_nopa"] = [(PA + TEXT + "#pragma opt_pointer_analysis reset\n", "#pragma optimize_for_size off\n" + TEXT + "#pragma optimize_for_size reset\n")]
REPL["nopa"] = [(PA + TEXT + "#pragma opt_pointer_analysis reset\n", TEXT)]
REPL["speed_helper"] = [("/* Swaps the two bytes of each of count 16-bit values (the bytes are declared high first", "#pragma optimize_for_size off\n/* Swaps the two bytes of each of count 16-bit values (the bytes are declared high first"), (PA + TEXT + "#pragma opt_pointer_analysis reset\n", TEXT + "#pragma optimize_for_size reset\n")]
