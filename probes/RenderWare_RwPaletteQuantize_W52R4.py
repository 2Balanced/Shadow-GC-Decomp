"""Wave 52 (R4): fn_8048E300, operand order of the box's far corner (retail adds the cell size
to each position word: add rD,pos,size)."""
SCORE = ["fn_8048E300"]
O = """    a0 = (1 << level) + pos[0] - box->col0[0];
    a1 = (1 << level) + pos[1] - box->col0[1];
    a2 = (1 << level) + pos[2] - box->col0[2];
    a3 = (1 << level) + pos[3] - box->col0[3];
"""
def f(t):
    return "".join("    a%d = %s;\n" % (k, t.replace("K", str(k))) for k in range(4))
REPL = {
    "cur": [],
    "pos_first": [(O, f("pos[K] + (1 << level) - box->col0[K]"))],
    "pos_first_p": [(O, f("(pos[K] + (1 << level)) - box->col0[K]"))],
    "sub_first": [(O, f("pos[K] - box->col0[K] + (1 << level)"))],
    "size_var": [("    s32 a0, a1, a2, a3;\n", "    s32 a0, a1, a2, a3;\n    s32 size;\n"), (O, "    size = 1 << level;\n" + f("pos[K] + size - box->col0[K]"))],
    "size_var2": [("    s32 a0, a1, a2, a3;\n", "    s32 size;\n    s32 a0, a1, a2, a3;\n"), (O, "    size = 1 << level;\n" + f("pos[K] + size - box->col0[K]"))],
    "size_var3": [("    s32 a0, a1, a2, a3;\n", "    s32 a0, a1, a2, a3;\n    s32 size;\n"), (O, "    size = 1 << level;\n" + f("size + pos[K] - box->col0[K]"))],
    "size_var4": [("    s32 a0, a1, a2, a3;\n", "    s32 size;\n    s32 a0, a1, a2, a3;\n"), (O, "    size = 1 << level;\n" + f("size + pos[K] - box->col0[K]"))],
}
