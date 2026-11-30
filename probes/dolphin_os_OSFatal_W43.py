"""Wave 43: ScreenReport - retail colours xfb with the other parameters (r26) and the line pointer
late (r19); this source gives the pointer r30 next to xpos and xfb r17. Probed: the line start
formed from a copy of xfb, from a parameter stepped in place, and other spellings of the two
updates of the pointer."""
SCORE = ["ScreenReport"]
START = "    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n"
STEP = "        ptr += width * 2;\n"
REPL = {
    "base": [],
    "copy_then_add": [(START, "    ptr = (u8 *)xfb;\n    ptr += (y * xfbW + x) * 2;\n")],
    "index_form": [(START, "    ptr = &((u8 *)xfb)[(y * xfbW + x) * 2];\n")],
    "shift_form": [(START, "    ptr = (u8 *)xfb + ((x + y * xfbW) << 1);\n")],
    "x_first": [(START, "    ptr = (u8 *)xfb + (x + y * xfbW) * 2;\n")],
    "step_sum": [(STEP, "        ptr = ptr + width * 2;\n")],
    "step_twice": [(STEP, "        ptr += width;\n        ptr += width;\n")],
    "step_after_x": [(STEP + "        xpos += width;\n", "        xpos += width;\n        ptr += width * 2;\n")],
    "u8_xfb_param": [("static void ScreenReport(void *xfb,", "static void ScreenReport(u8 *xfb,"), (START, "    ptr = xfb + (y * xfbW + x) * 2;\n")],
}

# Round 2: retail keeps the clear loop's row index in r5 (volatile) where this source gives it r18:
# the clear loop with a counter and index of its own.
CLR = """        for (i = 0; i < 24; ++i) {
            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
        }
"""
DECL = "    u32 i;\n    s32 xpos;\n    u8 *ptr;\n    u32 j;\n    u32 k;\n    u32 texel;\n    s32 width;\n    u32 n;\n"
REPL = {
    "clr_l": [(DECL, DECL + "    u32 l;\n"), (CLR, CLR.replace("j = 24", "l = 24").replace("image[j", "image[l"))],
    "clr_l_first": [(DECL, "    u32 l;\n" + DECL), (CLR, CLR.replace("j = 24", "l = 24").replace("image[j", "image[l"))],
    "clr_m_l": [(DECL, DECL + "    u32 m;\n    u32 l;\n"), (CLR, CLR.replace("for (i = 0; i < 24; ++i)", "for (m = 0; m < 24; ++m)").replace("j = 24 * (i / 8) + (i % 8)", "l = 24 * (m / 8) + (m % 8)").replace("image[j", "image[l"))],
    "clr_m_j": [(DECL, DECL + "    u32 m;\n"), (CLR, CLR.replace("for (i = 0; i < 24; ++i)", "for (m = 0; m < 24; ++m)").replace("j = 24 * (i / 8) + (i % 8)", "j = 24 * (m / 8) + (m % 8)"))],
}

# Round 3: the register keyword on xfb, on the pointer, on the parameters.
SIG = "static void ScreenReport(void *xfb, u16 xfbW, u16 xfbH, GXColor yuv, s32 x, s32 y, s32 leading,\n"
REPL = {
    "reg_xfb": [(SIG, SIG.replace("void *xfb", "register void *xfb"))],
    "reg_ptr": [("    u8 *ptr;\n    u32 j;\n", "    register u8 *ptr;\n    u32 j;\n")],
    "reg_params": [(SIG, SIG.replace("void *xfb", "register void *xfb").replace("s32 x,", "register s32 x,").replace("s32 y,", "register s32 y,").replace("s32 leading", "register s32 leading"))],
    "reg_xpos_i": [("    u32 i;\n    s32 xpos;\n", "    register u32 i;\n    register s32 xpos;\n")],
}
