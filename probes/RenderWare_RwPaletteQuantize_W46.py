"""Wave 46 (r1): fn_8048E300, the position's words against the cell size (retail r10/r11)."""
SCORE = ["fn_8048E300"]
A = """    a0 = (1 << level) + pos[0] - box->col0[0];
    a1 = (1 << level) + pos[1] - box->col0[1];
    a2 = (1 << level) + pos[2] - box->col0[2];
    a3 = (1 << level) + pos[3] - box->col0[3];
"""
REPL = {
 "posfirst": [(A, A.replace("(1 << level) + pos[0]", "pos[0] + (1 << level)").replace("(1 << level) + pos[1]", "pos[1] + (1 << level)").replace("(1 << level) + pos[2]", "pos[2] + (1 << level)").replace("(1 << level) + pos[3]", "pos[3] + (1 << level)"))],
 "p0first": [(A, A.replace("(1 << level) + pos[0]", "pos[0] + (1 << level)"))],
 "p123first": [(A, A.replace("(1 << level) + pos[1]", "pos[1] + (1 << level)").replace("(1 << level) + pos[2]", "pos[2] + (1 << level)").replace("(1 << level) + pos[3]", "pos[3] + (1 << level)"))],
 "sub": [(A, A.replace(" - box->col0[0]", "").replace(" - box->col0[1]", "").replace(" - box->col0[2]", "").replace(" - box->col0[3]", "").replace("a0 = ", "a0 = -box->col0[0] + ").replace("a1 = ", "a1 = -box->col0[1] + ").replace("a2 = ", "a2 = -box->col0[2] + ").replace("a3 = ", "a3 = -box->col0[3] + "))],
}
for k in list(REPL):
    pass
D = "    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n"
REPL = {}
for nm, decl in (("pre", "    s32 size;\n    s32 a0, a1, a2, a3;\n"), ("post", "    s32 a0, a1, a2, a3;\n    s32 size;\n")):
    for an, aa in (("cellfirst", "    a0 = size + pos[0] - box->col0[0];\n    a1 = size + pos[1] - box->col0[1];\n    a2 = size + pos[2] - box->col0[2];\n    a3 = size + pos[3] - box->col0[3];\n"),
                   ("p123", "    a0 = size + pos[0] - box->col0[0];\n    a1 = pos[1] + size - box->col0[1];\n    a2 = pos[2] + size - box->col0[2];\n    a3 = pos[3] + size - box->col0[3];\n"),
                   ("posall", "    a0 = pos[0] + size - box->col0[0];\n    a1 = pos[1] + size - box->col0[1];\n    a2 = pos[2] + size - box->col0[2];\n    a3 = pos[3] + size - box->col0[3];\n")):
        for where in ("before", "after"):
            d = decl + "\n" + ("    size = 1 << level;\n" if where == "before" else "") + "    if (!node) {\n        return;\n    }\n" + ("    size = 1 << level;\n" if where == "after" else "")
            REPL["%s_%s_%s" % (nm, an, where)] = [(D, d), (A, aa)]
