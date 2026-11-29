"""Wave 42, RenderWare/RpCollision.c: fn_80441188 (line query), the tree descent as for (;;) with
the node in a local."""
import os
SCORE = ["fn_80441188"]
NL = chr(10)
CUR = '                while (leaves.top->node->count == 0xFF) {\n                    R1CollSplit *split = &leaves.tree->splits[leaves.top->node->index];\n                    u32 axis = split->left.type & 0xC;\n                    float start = *(float *)((u8 *)&leaves.line.start + axis);\n                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);\n                    float p1 = leaves.top->t1 * delta + start;\n                    float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);\n                    float right = split->right.value - epsilon;\n                    float p0 = leaves.top->t0 * delta + start;\n                    float left = split->left.value + epsilon;\n                    if (delta > 0.0f) {\n                        if (right > p1) {\n                            leaves.top->node = &split->left;\n                        } else if (left < p0) {\n                            leaves.top->node = &split->right;\n                        } else {\n                            float recip = *(float *)((u8 *)&leaves.line.recip + axis);\n                            leaves.top++;\n                            leaves.top->node = &split->left;\n                            leaves.top->t0 = leaves.top[-1].t0;\n                            leaves.top->t1 = leaves.top[-1].t1;\n                            if (left < p1) leaves.top->t1 += recip * (left - p1);\n                            leaves.top[-1].node = &split->right;\n                            if (right > p0) leaves.top[-1].t0 += recip * (right - p0);\n                        }\n                    } else {\n                        if (left < p1) {\n                            leaves.top->node = &split->right;\n                        } else if (right > p0) {\n                            leaves.top->node = &split->left;\n                        } else {\n                            float recip = *(float *)((u8 *)&leaves.line.recip + axis);\n                            leaves.top++;\n                            leaves.top->node = &split->right;\n                            leaves.top->t0 = leaves.top[-1].t0;\n                            leaves.top->t1 = leaves.top[-1].t1;\n                            if (right > p1) leaves.top->t1 += recip * (right - p1);\n                            leaves.top[-1].node = &split->left;\n                            if (left < p0) leaves.top[-1].t0 += recip * (left - p0);\n                        }\n                    }\n                }\n                start = leaves.top->node->index;\n                count = leaves.top->node->count;\n'  # the source snapshot this table was written against
I = "                    "
ORDER = "sd1er0l"
A = {
 "d": "delta = *(float *)((u8 *)&leaves.line.delta + axis);",
 "s": "start = *(float *)((u8 *)&leaves.line.start + axis);",
 "e": "epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);",
 "1": "p1 = leaves.top->t1 * delta + start;",
 "0": "p0 = leaves.top->t0 * delta + start;",
 "r": "right = split->right.value - epsilon;",
 "l": "left = split->left.value + epsilon;",
}
VARS = "".join(I + "float " + A[c] + NL for c in ORDER)
HEAD = ("                while (leaves.top->node->count == 0xFF) {" + NL +
        "                    R1CollSplit *split = &leaves.tree->splits[leaves.top->node->index];" + NL +
        "                    u32 axis = split->left.type & 0xC;" + NL)
TAIL = ("                start = leaves.top->node->index;" + NL + "                count = leaves.top->node->count;" + NL)
def shape(decl, nodefirst, startcount_after):
    head = "                for (;;) {" + NL
    if nodefirst:
        head += I + "R1CollNode *node = leaves.top->node;" + NL + I + "R1CollSplit *split;" + NL
    else:
        head += I + "R1CollSplit *split;" + NL + I + "R1CollNode *node = leaves.top->node;" + NL
    head += I + "u32 axis;" + NL + I + decl + NL
    if startcount_after:
        head += I + "if (node->count != 0xFF) break;" + NL
    else:
        head += (I + "if (node->count != 0xFF) {" + NL + I + "    start = node->index;" + NL + I + "    count = node->count;" + NL +
                 I + "    break;" + NL + I + "}" + NL)
    head += I + "split = &leaves.tree->splits[node->index];" + NL + I + "axis = split->left.type & 0xC;" + NL
    body = CUR.replace(HEAD + VARS, head + "".join(I + A[c] + NL for c in ORDER))
    if startcount_after:
        body = body.replace(TAIL, "                start = leaves.top->node->index;" + NL + "                count = leaves.top->node->count;" + NL)
    else:
        body = body.replace(TAIL, "")
    return [(CUR, body)]
REPL = {"base": []}
for dn, decl in (("a", "float start, delta, p1, epsilon, right, p0, left;"), ("b", "float delta, start, epsilon, p1, p0, right, left;"),
                 ("c", "float p1, p0, right, left, start, delta, epsilon;")):
    for nf in (True, False):
        for sca in (False, True):
            REPL["for_%s_%d_%d" % (dn, nf, sca)] = shape(decl, nf, sca)
