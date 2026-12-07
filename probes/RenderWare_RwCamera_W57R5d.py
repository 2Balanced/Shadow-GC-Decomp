"""Wave 57 (R5): fn_804842C8's head with the scaled axes as common subexpressions (no rightX..upZ
locals): an unconstrained colouring search (build/t/camperm.py) reaches retail's registers only
with those products numbered among the back end's temporaries."""
SCORE = ["fn_804842C8"]
s = open("src/RenderWare/RwCamera.c", encoding="utf-8").read()
f0 = s.index("void fn_804842C8(")
d0 = s.index("    f32 offsetX;\n", f0); d1 = s.index("    RwV3d edge;\n", d0)
h0 = s.index("    rightX = ltm->right.x * camera->viewWindow.x;\n", f0)
h1 = s.index("\n    for (i = 0; i < 4; i++) {\n", h0)
DECLS, HEAD = s[d0:d1], s[h0:h1]
RX = {"X": "x", "Y": "y", "Z": "z"}
def rgt(c): return "ltm->right.%s * camera->viewWindow.x" % c
def upp(c): return "ltm->up.%s * camera->viewWindow.y" % c
def head(right2, up2, decl_order):
    L = []
    for c in "xyz":
        L.append("    temp.%s = ltm->at.%s + %s;\n" % (c, c, rgt(c)))
    for c in "xyz":
        L.append("    temp.%s = temp.%s + %s;\n" % (c, c, upp(c)))
    for c in "xyz":
        L.append("    offset%s = ltm->right.%s * -camera->viewOffset.x;\n" % (c.upper(), c))
    for c in "xyz":
        L.append("    offset%s += ltm->up.%s * camera->viewOffset.y;\n" % (c.upper(), c))
    L.append("    corners[0] = temp;\n")
    if right2 == "var":
        for c in "xyz":
            L.append("    right2%s = 2.0f * (%s);\n" % (c.upper(), rgt(c)))
        for c in "xyz":
            L.append("    temp.%s = temp.%s - right2%s;\n" % (c, c, c.upper()))
    else:
        for c in "xyz":
            L.append("    temp.%s = temp.%s - 2.0f * (%s);\n" % (c, c, rgt(c)))
    L.append("    corners[1] = temp;\n")
    for c in "xyz":
        L.append("    temp.%s = temp.%s - 2.0f * (%s);\n" % (c, c, upp(c)))
    L.append("    corners[2] = temp;\n")
    for c in "xyz":
        if right2 == "var":
            L.append("    temp.%s = temp.%s + right2%s;\n" % (c, c, c.upper()))
        else:
            L.append("    temp.%s = temp.%s + 2.0f * (%s);\n" % (c, c, rgt(c)))
    L.append("    corners[3] = temp;\n")
    decls = "".join("    f32 %s;\n" % n for n in decl_order)
    return [(DECLS, decls), (HEAD, "".join(L))]
REPL = {
 "e_var": head("var", "expr", ["offsetX", "offsetY", "offsetZ", "right2X", "right2Y", "right2Z"]),
 "e_var2": head("var", "expr", ["right2X", "right2Y", "right2Z", "offsetX", "offsetY", "offsetZ"]),
 "e_expr": head("expr", "expr", ["offsetX", "offsetY", "offsetZ"]),
}
