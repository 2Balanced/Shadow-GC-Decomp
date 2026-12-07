SCORE = ["fn_803FCA38"]
D = """    s32 num;
    s32 rate;
    s32 n;
    s32 st;

    switch (kind) {
    case 2:
"""
E = """        fn_803F1338(&st);
        break;
    }
}
"""
REPL = {
 "e1": [(D, D.replace("    case 2:\n", "    case 1:\n        break;\n    case 2:\n"))],
 "e2": [(D, D.replace("    case 2:\n", "    case 0:\n        break;\n    case 2:\n"))],
 "e3": [(D, D.replace("    case 2:\n", "    case 0:\n    case 1:\n        break;\n    case 2:\n"))],
 "e4": [(D, D.replace("    s32 st;\n", "    s32 st;\n    s32 st2;\n"))],
 "e5": [(D, D.replace("    s32 num;\n", "    s32 st2;\n    s32 num;\n"))],
 "e6": [(D, D.replace("    case 2:\n", "    case 1:\n    case 2:\n"))],
 "e7": [(D, D.replace("    case 2:\n", "    case 3:\n        break;\n    case 2:\n"))],
}
for k in list(REPL):
    if k in ("e1", "e2", "e3", "e7"):
        REPL[k + "s"] = REPL[k] + [(D.replace("    case 2:\n", ""), D.replace("    case 2:\n", "").replace("    s32 st;\n", "    s32 st;\n    s32 st2;\n"))]
