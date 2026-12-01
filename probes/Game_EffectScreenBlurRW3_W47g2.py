"""Wave 47 (g2): Draw's uv set-up. The allocator replay says the common subexpression
screen->height (v42) wants the lowest index (a local), which leaves width/height/screen->width."""
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
NL = chr(10)
U = ("    RwV2d_8042DA00 u = {(0.5f + x) / (u32)screen->width, (0.5f + (x + width)) / (u32)screen->width};" + NL +
     "    RwV2d_8042DA00 v = {(0.5f + y) / (u32)screen->height," + NL +
     "                        (0.5f + (y + height)) / (u32)screen->height};" + NL)
SC = "    RwRaster_8042DA00 *screen = frameBuffer->parent;" + NL
def r(pre, uv):
    return [(SC + U, SC + pre + uv)]
UH = U.replace("(u32)screen->height", "sh")
UW = U.replace("(u32)screen->width", "sw")
UB = UH.replace("(u32)screen->width", "sw")
REPL = {
    "sh": r("    u32 sh = screen->height;" + NL, UH),
    "sh_s": r("    s32 sh = screen->height;" + NL, UH.replace("/ sh", "/ (u32)sh")),
    "sw_sh": r("    u32 sw = screen->width;" + NL + "    u32 sh = screen->height;" + NL, UB),
    "sh_sw": r("    u32 sh = screen->height;" + NL + "    u32 sw = screen->width;" + NL, UB),
    "sw": r("    u32 sw = screen->width;" + NL, UW),
}
