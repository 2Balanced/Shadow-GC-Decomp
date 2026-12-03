D = "void fn_803DD014(void) {\n    s32 i;\n    s32 j;\n    s16 c;\n    s16 *p;\n"
REPL = {}
for ti in ("s32", "u32", "u16", "u8", "s16"):
    for tc in ("s32", "u32", "int"):
        for tj in ("s32", "u32"):
            REPL["%s_%s_%s" % (ti, tc, tj)] = [(D, "void fn_803DD014(void) {\n    %s i;\n    %s j;\n    %s c;\n    s16 *p;\n" % (ti, tj, tc))]
SCORE = ["fn_803DD014"]
