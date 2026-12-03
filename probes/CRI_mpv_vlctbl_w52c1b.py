D = "void fn_803DD014(void) {\n    s32 i;\n    s32 j;\n    s16 c;\n    s16 *p;\n"
REPL = {}
for t in ("s16", "s8", "u8", "int", "long", "u16", "u32", "short", "char", "signed char"):
    REPL["i_" + t.replace(" ", "")] = [(D, D.replace("    s32 i;\n", "    %s i;\n" % t))]
for t in ("s32", "int", "u16", "short", "s8"):
    REPL["c_" + t] = [(D, D.replace("    s16 c;\n", "    %s c;\n" % t))]
SCORE = ["fn_803DD014"]
