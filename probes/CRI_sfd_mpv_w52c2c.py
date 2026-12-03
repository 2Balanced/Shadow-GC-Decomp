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
V = {
"a": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            f = 0;
            break;
        }
""",
"b": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
        case 0:
        default:
            break;
        }
""",
"c": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 0:
        default:
            break;
        case 4:
            break;
        }
""",
"d": """        switch (hn->work->x074) {
        case 4:
            break;
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        }
""",
"e": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        default:
            break;
        }
""",
"f": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            ;
        }
""",
"g": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        case 0:
        default:
            break;
        }
""",
"h": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        case 1:
            break;
        }
""",
"i": """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        case 5:
            break;
        }
""",
"j": """        switch (hn->work->x074) {
        case 1:
            break;
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            break;
        }
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
C23 = """        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
"""
END = "        }\n"
W = {
"k": C23 + "        case 4:\n            break;\n        case 5:\n        default:\n            break;\n" + END,
"l": C23 + "        case 4:\n        case 5:\n            break;\n" + END,
"m": C23 + "        case 4:\n            break;\n        case 5:\n            f = 0;\n            break;\n" + END,
"n": C23 + "        case 4:\n            f = 0;\n            break;\n        case 5:\n            f = 0;\n            break;\n" + END,
"o": C23 + "        case 0:\n        default:\n            break;\n        case 4:\n            break;\n        case 5:\n            break;\n" + END,
"p": C23 + "        case 4:\n            break;\n        case 5:\n            break;\n        case 0:\n        default:\n            break;\n" + END,
"q": C23 + "        case 4:\n            break;\n        case 5:\n            break;\n        default:\n            break;\n" + END,
"r": C23 + "        case 4:\n        case 0:\n            break;\n" + END,
"s": C23 + "        case 4:\n            break;\n        case 0:\n            break;\n" + END,
}
for k, v in W.items():
    REPL[k] = [(OLD, v)]
SW = "        switch (hn->work->x074) {\n"
B2 = "        case 2:\n            f = 1;\n            break;\n"
B3 = "        case 3:\n            f = 1;\n            break;\n"
B4 = "        case 4:\n            break;\n"
X = {
"t": SW + B2 + B4 + B3 + END,
"u": SW + B4 + B2 + B3 + END,
"v": SW + B2 + "        case 4:\n            break;\n        case 3:\n            f = 1;\n" + END,
"w": SW + "        case 3:\n            f = 1;\n            break;\n" + B4 + B2 + END,
"x": SW + B3 + B2 + B4 + END,
"y": SW + B2 + B3 + "        case 4:\n            break;\n        default:\n            f = 0;\n            break;\n" + END,
"z": SW + B2 + B3 + "        case 4:\n            break;\n        default:\n            f = 0;\n" + END,
}
for k, v in X.items():
    REPL[k] = [(OLD, v)]
Y = {
"g1": SW + B2 + B3 + "        case 4:\n            goto sw_done;\n" + END + "    sw_done:\n",
"g2": SW + B2 + B3 + "        case 4:\n            f = f;\n            break;\n" + END,
"g3": SW + B2 + B3 + "        case 4:\n            f += 0;\n            break;\n" + END,
"g4": SW + B2 + B3 + "        case 4:\n            f &= 1;\n            break;\n" + END,
}
for k, v in Y.items():
    REPL[k] = [(OLD, v)]
Z = {
"d1": SW + B2 + B3 + "        case 4:\n        case 5:\n            used = 0;\n            break;\n" + END,
"d2": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n        case 5:\n            used = 0;\n            break;\n" + END,
"d3": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n" + END,
"d4": SW + B2 + B3 + "        case 4:\n            res = 0;\n            break;\n        case 5:\n            res = 0;\n            break;\n" + END,
}
for k, v in Z.items():
    REPL[k] = [(OLD, v)]
FN = "s32 fn_803F47F4(SfdMpvHn *hn, void *sj) {\n"
PRE = "#pragma opt_dead_assignments off\n#pragma opt_propagation off\n"
POST_OLD = "s32 fn_803F4D04("
POST = "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n"
import re as _re
def prag(sw):
    return [(OLD, sw), (FN, PRE + FN)]
P = {
"p1": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n" + END,
"p2": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n        case 5:\n            used = 0;\n            break;\n" + END,
"p3": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n        case 5:\n        default:\n            break;\n" + END,
"p4": SW + B2 + B3 + "        case 4:\n            used = 0;\n            break;\n        case 0:\n        default:\n            break;\n" + END,
"p5": SW + B2 + B3 + "        case 4:\n            break;\n" + END,
}
for k, v in P.items():
    REPL[k] = prag(v)
NXT = "s32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out) {\n"
for k, v in P.items():
    REPL[k] = prag(v) + [(NXT, POST + NXT)]
