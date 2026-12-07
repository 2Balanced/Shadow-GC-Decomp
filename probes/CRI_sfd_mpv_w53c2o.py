import itertools
SCORE = ["fn_803F7368"]
START = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n    u8 buf[4];\n    u8 tmp3[8];\n    u8 tmp4[8];\n"
DECL = ["    u32 c;\n", "    u32 t;\n", "    u8 *pos;\n", "    s32 n1;\n", "    s32 n2;\n", "    s32 lim;\n", "    u8 *p;\n", "    s32 i;\n"]
OLD = START + "".join(DECL)
REPL = {}
import random
random.seed(5)
perms = list(itertools.permutations(range(8)))
random.shuffle(perms)
for pm in perms[:60]:
    REPL["d" + "".join(map(str, pm))] = [(OLD, START + "".join(DECL[j] for j in pm))]
