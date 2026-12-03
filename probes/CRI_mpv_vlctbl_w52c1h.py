import itertools
D = "void fn_803DD014(void) {\n    s32 i;\n    s32 j;\n    s16 c;\n    s16 *p;\n"
REPL = {}
for tc in ("s16", "s32"):
    for perm in itertools.permutations(["i", "j", "c", "p"]):
        decl = {"i": "    s32 i;\n", "j": "    s32 j;\n", "c": "    %s c;\n" % tc, "p": "    s16 *p;\n"}
        REPL[tc + "".join(perm)] = [(D, "void fn_803DD014(void) {\n" + "".join(decl[x] for x in perm))]
SCORE = ["fn_803DD014"]
