# Wave 44: the box index setter (fn_8048E300): pos[0] in r10 ahead of the cell size (r11) and the
# second test's first difference straight into r0: the position's components and the size as
# locals in declaration orders, the tests' differences inline.
import itertools
SCORE = ["fn_8048E300"]
A = "    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n"
T1 = "".join("    a%d = (1 << level) + pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4)) + "    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {\n        return;\n    }\n"
T2 = "".join("    a%d = pos[%d] - box->col1[%d];\n" % (k, k, k) for k in range(4)) + "    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {\n        return;\n    }\n"
OLD = A + T1 + T2
def v(decl, pv, sv, t2):
    D = {"a": "    s32 a0, a1, a2, a3;\n", "p": "    s32 p0, p1, p2, p3;\n", "s": "    s32 size;\n"}
    t = "".join(D[k] for k in decl if (k != "p" or pv) and (k != "s" or sv)) + "\n    if (!node) {\n        return;\n    }\n"
    P = (lambda k: "p%d" % k) if pv else (lambda k: "pos[%d]" % k)
    S = "size" if sv else "(1 << level)"
    pre = ""
    if pv: pre += "".join("    p%d = pos[%d];\n" % (k, k) for k in range(4))
    if sv: pre += "    size = 1 << level;\n"
    if decl.index("s") < decl.index("p"): pre = "".join(reversed(pre.splitlines(True))) if False else pre
    t += pre + "".join("    a%d = %s + %s - box->col0[%d];\n" % (k, P(k), S, k) for k in range(4)) + "    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {\n        return;\n    }\n"
    if t2 == "var":
        t += "".join("    a%d = %s - box->col1[%d];\n" % (k, P(k), k) for k in range(4)) + "    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {\n        return;\n    }\n"
    else:
        t += "    if (" + " || ".join("%s - box->col1[%d] >= 0" % (P(k), k) for k in range(4)) + ") {\n        return;\n    }\n"
    return t
REPL = {}
for decl in itertools.permutations("aps"):
    for pv, sv, t2 in itertools.product((0, 1), (0, 1), ("var", "inl")):
        REPL["%s_p%d_s%d_%s" % ("".join(decl), pv, sv, t2)] = [(OLD, v("".join(decl), pv, sv, t2))]
