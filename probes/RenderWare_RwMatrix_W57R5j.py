"""Wave 57 (R5): per-axis block forms of the identity error (on H, R5IsIdentity kept):
L = x/y/z locals + named block squares, Q = a local for (c - 1) only + squares read through the
pointer, S = everything read through the pointer; P also as R5Dot. Sum: one return or accumulated."""
import itertools
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5g.py", encoding="utf-8").read().split("# GRID")[0])
AX = {"R": ("right->", "x", "rightError"), "U": ("matrix->up.", "y", "upError"), "A": ("matrix->at.", "z", "atError"), "P": ("matrix->pos.", None, "posError")}
def blockL(B, k, err):
    s = "    x = %sx;\n    y = %sy;\n    z = %sz;\n    {\n" % (B, B, B)
    terms = []
    for c in "xyz":
        if c == k:
            terms.append("(%s - 1.0f) * (%s - 1.0f)" % (c, c))
        else:
            s += "        f32 sq%s = %s * %s;\n" % (c, c, c)
            terms.append("sq" + c)
    return s + "\n        %s = %s;\n    }\n" % (err, " + ".join(terms))
def blockQ(B, k, err):
    if k is None:
        return blockS(B, k, err)
    s = "    %s = %s%s - 1.0f;\n" % (k, B, k)
    terms = []
    for c in "xyz":
        terms.append("%s * %s" % (c, c) if c == k else "%s%s * %s%s" % (B, c, B, c))
    return s + "    %s = %s;\n" % (err, " + ".join(terms))
def blockS(B, k, err):
    terms = []
    for c in "xyz":
        terms.append("(%s%s - 1.0f) * (%s%s - 1.0f)" % (B, c, B, c) if c == k else "%s%s * %s%s" % (B, c, B, c))
    return "    %s = %s;\n" % (err, " + ".join(terms))
def blockPS(B, k, err):
    s = "    {\n"
    for c in "xyz":
        s += "        f32 sq%s = %s%s * %s%s;\n" % (c, B, c, B, c)
    return s + "\n        %s = sqx + sqy + sqz;\n    }\n" % err
def blockD(B, k, err):
    return "    %s = R5Dot(&matrix->pos, &matrix->pos);\n" % err
F = {"L": blockL, "Q": blockQ, "S": blockS, "PS": blockPS, "D": blockD}
def mk(r, u, a, p, sm):
    d = "    const RwV3d *right = &matrix->right;\n    f32 x;\n    f32 y;\n    f32 z;\n    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n"
    if sm == "acc":
        d += "    f32 error;\n"
    s = d + "\n" + F[r](*AX["R"]) + F[u](*AX["U"]) + F[a](*AX["A"]) + F[p](*AX["P"])
    if sm == "ret":
        s += "    return rightError + upError + atError + posError;\n"
    else:
        s += "    error = rightError + upError;\n    error += atError;\n    error += posError;\n    return error;\n"
    return ident(s)
# JGRID
REPL = {}
for r, u, a, p, sm in itertools.product("LQS", "LQS", "LQS", ["L", "PS", "S", "D"], ["ret", "acc"]):
    REPL["j_%s%s%s%s_%s" % (r, u, a, p, sm)] = H + [(IDOLD, mk(r, u, a, p, sm))]
