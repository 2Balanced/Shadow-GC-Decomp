SCORE = ["fn_803FCA38"]
D = """    s32 num;
    s32 rate;
    s32 n;
    s32 st;

    switch (kind) {
    case 2:
"""
import itertools
REPL = {}
decl = ["    s32 num;\n", "    s32 rate;\n", "    s32 n;\n", "    s32 st;\n", "    s32 st2;\n"]
for p in itertools.permutations(range(5)):
    REPL["p" + "".join(map(str, p))] = [(D, "".join(decl[i] for i in p) + "\n    switch (kind) {\n    case 1:\n        break;\n    case 2:\n")]
for p in itertools.permutations(range(4)):
    REPL["q" + "".join(map(str, p))] = [(D, "".join(decl[i] for i in p) + "\n    switch (kind) {\n    case 1:\n        break;\n    case 2:\n")]
