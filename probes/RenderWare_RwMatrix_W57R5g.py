"""Wave 57 (R5): fn_8047E990 identity-error shape grid on H (R5Dot after fn_8047E298, lengths as
R5Dot(v, v)): framework x right access x square naming x error locals x pos form x (c - 1) form."""
import itertools
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5e.py", encoding="utf-8").read().split("REPL = {}")[0])

def axis(B, k, sq, sub, assign):
    s = "    x = %sx;\n    y = %sy;\n    z = %sz;\n" % (B, B, B)
    if k and sub == "as":
        s += "    %s -= 1.0f;\n" % k
    terms = []
    pre = ""
    for c in "xyz":
        if c == k:
            terms.append("%s * %s" % (c, c) if sub == "as" else "(%s - 1.0f) * (%s - 1.0f)" % (c, c))
        elif sq == "none":
            terms.append("%s * %s" % (c, c))
        else:
            terms.append("sq%s" % c)
            pre += ("        f32 sq%s = %s * %s;\n" if sq == "blk" else "    sq%s = %s * %s;\n") % (c, c, c)
    e = " + ".join(terms)
    if sq == "blk" and pre:
        return s + "    {\n" + pre + "\n    " + assign(e).replace("\n", "\n    ").rstrip(" ") + "    }\n"
    return s + pre + assign(e)

def body(rp, sq, err, pos, sub):
    d = "    const RwV3d *right = &matrix->right;\n" if rp == "ptr" else ""
    d += "    f32 x;\n    f32 y;\n    f32 z;\n"
    if sq == "fn":
        d += "    f32 sqx;\n    f32 sqy;\n    f32 sqz;\n"
    d += "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n" if err == "four" else "    f32 error;\n"
    names = ["rightError", "upError", "atError", "posError"]
    st = [0]
    def mk(i):
        if err == "four":
            return lambda e: "    %s = %s;\n" % (names[i], e)
        return lambda e: ("    error = %s;\n" if i == 0 else "    error += %s;\n") % e
    rb = "right->" if rp == "ptr" else "matrix->right."
    s = d + "\n" + axis(rb, "x", sq, sub, mk(0)) + axis("matrix->up.", "y", sq, sub, mk(1)) + axis("matrix->at.", "z", sq, sub, mk(2))
    if pos == "dot":
        s += mk(3)("R5Dot(&matrix->pos, &matrix->pos)")
    else:
        s += axis("matrix->pos.", None, sq if pos == "sq" else "none", sub, mk(3))
    s += "    return rightError + upError + atError + posError;\n" if err == "four" else "    return error;\n"
    return ident(s)

# GRID
REPL = {}
for fw, rp, sq, err, pos, sub in itertools.product(["F1", "F2", "F3"], ["ptr", "mat"], ["blk", "fn", "none"],
                                                   ["four", "acc"], ["sq", "dot", "plain"], ["ex", "as"]):
    if pos == "sq" and sq == "none":
        continue
    REPL["g_%s_%s_%s_%s_%s_%s" % (fw, rp, sq, err, pos, sub)] = H + [(IDOLD, body(rp, sq, err, pos, sub))] + FL[fw]
