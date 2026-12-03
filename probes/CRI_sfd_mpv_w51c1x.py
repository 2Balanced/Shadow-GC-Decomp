import itertools
SCORE = ["fn_803F47F4"]
OLD = """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        }
"""
C2 = "        case 2:\n            f = 1;\n            break;\n"
C3 = "        case 3:\n            f = 1;\n            break;\n"
C4 = "        case 4:\n            break;\n"
REPL = {}
for lo in ["0", "1"]:
    for hi in ["5", "6", "7", "8"]:
        for k in range(3):
            if k == 0:
                body = "        case %s:\n        default:\n            break;\n" % lo + C2 + C3 + C4 + "        case %s:\n            break;\n" % hi
            elif k == 1:
                body = "        case %s:\n            break;\n" % lo + C2 + C3 + C4 + "        case %s:\n        default:\n            break;\n" % hi
            else:
                body = "        case %s:\n            break;\n" % lo + C2 + C3 + C4 + "        case %s:\n            break;\n" % hi
            REPL["l%sh%sk%d" % (lo, hi, k)] = [(OLD, "        switch (hn->work->x074) {\n" + body + "        }\n")]
