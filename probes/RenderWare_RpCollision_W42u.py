"""Wave 42, RenderWare/RpCollision.c: fn_80441188 (line query), the tree descent: loop shape and
the order of the axis values."""
import os
SCORE = ["fn_80441188"]
NL = chr(10)
CUR = '                while (leaves.top->node->count == 0xFF) {\n                    R1CollSplit *split = &leaves.tree->splits[leaves.top->node->index];\n                    u32 axis = split->left.type & 0xC;\n                    float start = *(float *)((u8 *)&leaves.line.start + axis);\n                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);\n                    float p1 = leaves.top->t1 * delta + start;\n                    float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);\n                    float right = split->right.value - epsilon;\n                    float p0 = leaves.top->t0 * delta + start;\n                    float left = split->left.value + epsilon;\n                    if (delta > 0.0f) {\n                        if (right > p1) {\n                            leaves.top->node = &split->left;\n                        } else if (left < p0) {\n                            leaves.top->node = &split->right;\n                        } else {\n                            float recip = *(float *)((u8 *)&leaves.line.recip + axis);\n                            leaves.top++;\n                            leaves.top->node = &split->left;\n                            leaves.top->t0 = leaves.top[-1].t0;\n                            leaves.top->t1 = leaves.top[-1].t1;\n                            if (left < p1) leaves.top->t1 += recip * (left - p1);\n                            leaves.top[-1].node = &split->right;\n                            if (right > p0) leaves.top[-1].t0 += recip * (right - p0);\n                        }\n                    } else {\n                        if (left < p1) {\n                            leaves.top->node = &split->right;\n                        } else if (right > p0) {\n                            leaves.top->node = &split->left;\n                        } else {\n                            float recip = *(float *)((u8 *)&leaves.line.recip + axis);\n                            leaves.top++;\n                            leaves.top->node = &split->right;\n                            leaves.top->t0 = leaves.top[-1].t0;\n                            leaves.top->t1 = leaves.top[-1].t1;\n                            if (right > p1) leaves.top->t1 += recip * (right - p1);\n                            leaves.top[-1].node = &split->left;\n                            if (left < p0) leaves.top[-1].t0 += recip * (left - p0);\n                        }\n                    }\n                }\n                start = leaves.top->node->index;\n                count = leaves.top->node->count;\n'  # the source snapshot this table was written against
I = "                    "
L = {
 "d": "float delta = *(float *)((u8 *)&leaves.line.delta + axis);",
 "s": "float start = *(float *)((u8 *)&leaves.line.start + axis);",
 "e": "float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);",
 "1": "float p1 = leaves.top->t1 * delta + start;",
 "0": "float p0 = leaves.top->t0 * delta + start;",
 "r": "float right = split->right.value - epsilon;",
 "l": "float left = split->left.value + epsilon;",
}
VARS = "".join(I + L[c] + NL for c in "dse10rl")
HEAD = ("                while (leaves.top->node->count == 0xFF) {" + NL +
        "                    R1CollSplit *split = &leaves.tree->splits[leaves.top->node->index];" + NL)
HEAD_B = ("                for (;;) {" + NL +
          "                    R1CollNode *node = leaves.top->node;" + NL +
          "                    R1CollSplit *split;" + NL +
          "                    u32 axis;" + NL)
TAIL = ("                start = leaves.top->node->index;" + NL + "                count = leaves.top->node->count;" + NL)
def shape(order, loop):
    body = CUR.replace(VARS, "".join(I + L[c] + NL for c in order))
    if loop == "for":
        body = body.replace(HEAD + "                    u32 axis = split->left.type & 0xC;" + NL,
                            HEAD_B + "                    if (node->count != 0xFF) {" + NL +
                            "                        start = node->index;" + NL + "                        count = node->count;" + NL +
                            "                        break;" + NL + "                    }" + NL +
                            "                    split = &leaves.tree->splits[node->index];" + NL +
                            "                    axis = split->left.type & 0xC;" + NL)
        body = body.replace(TAIL, "")
    return [(CUR, body)]
REPL = {"base": []}
for o in ["dse10rl", "sd1er0l", "esd10rl", "esd1r0l", "sde10rl", "esdrl10", "sd10erl"]:
    for loop in ("while", "for"):
        REPL[loop + "_" + o] = shape(o, loop)
