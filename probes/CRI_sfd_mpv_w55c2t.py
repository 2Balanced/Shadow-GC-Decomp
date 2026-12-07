SCORE = ["fn_803F42F4"]
A0 = "            if (fn_803D7224(p) & mask) {\n"
REPL = {
 "s32mask": [("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask);", "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, s32 mask);"), ("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {", "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, s32 mask) {")],
 "ne0": [(A0, "            if ((fn_803D7224(p) & mask) != 0) {\n")],
 "cast": [(A0, "            if ((s32)fn_803D7224(p) & mask) {\n")],
 "tl": [(A0, "            t = fn_803D7224(p);\n            if (t & mask) {\n"), ("    s32 nz;\n", "    u32 t;\n    s32 nz;\n")],
 "tl2": [(A0, "            t = fn_803D7224(p);\n            if (mask & t) {\n"), ("    s32 nz;\n", "    u32 t;\n    s32 nz;\n")],
}
