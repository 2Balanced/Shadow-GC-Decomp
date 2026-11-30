# Wave 44: the box index setter (fn_8048E300): the cell's upper bound as pos + (1 << level)
# (retail adds the position first), with the cell size in a variable or not.
SCORE = ["fn_8048E300"]
OLD = "".join("    a%d = (1 << level) + pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4))
REPL = {
 "ps": [(OLD, "".join("    a%d = pos[%d] + (1 << level) - box->col0[%d];\n" % (k, k, k) for k in range(4)))],
 "var": [(OLD, "    size = 1 << level;\n" + "".join("    a%d = pos[%d] + size - box->col0[%d];\n" % (k, k, k) for k in range(4))), ("    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n    a0 = (1 << level) + pos[0]", "    s32 a0, a1, a2, a3;\n    s32 size;\n\n    if (!node) {\n        return;\n    }\n    a0 = (1 << level) + pos[0]")],
 "var2": [(OLD, "    size = 1 << level;\n" + "".join("    a%d = size + pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4))), ("    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n    a0 = (1 << level) + pos[0]", "    s32 size;\n    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n    a0 = (1 << level) + pos[0]")],
 "paren": [(OLD, "".join("    a%d = (pos[%d] + (1 << level)) - box->col0[%d];\n" % (k, k, k) for k in range(4)))],
}
