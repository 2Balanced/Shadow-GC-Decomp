"""Wave 55 (R3): fn_8047E990: square declaration orders and load orders in the identity inline."""
import itertools
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("static inline f32 R5IdentityError")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
def blk(base, loads, sqs, expr, err):
    s = "".join("    %s = %s%s;\n" % (c, base, c) for c in loads)
    s += "    {\n" + "".join("        f32 sq%s = %s * %s;\n" % (c, c, c) for c in sqs) + "\n        %s = %s;\n    }\n" % (err, expr)
    return s
HEAD = OLD[:OLD.index("    x = matrix->up.x;")]
TAIL = OLD[OLD.index("    {\n        f32 sqx = matrix->pos.x"):]
REPL = {}
for us in ("xz", "zx"):
    for ats in ("xy", "yx"):
        for rs in ("yz", "zy"):
            for rl in ("xyz", "zyx", "yzx", "xzy"):
                for ul in ("xyz", "yxz"):
                    body = blk("matrix->up.", ul, us, "sqx + (y - 1.0f) * (y - 1.0f) + sqz", "upError")
                    body += blk("matrix->at.", "xyz", ats, "sqx + sqy + (z - 1.0f) * (z - 1.0f)", "atError")
                    body += blk("right->", rl, rs, "(x - 1.0f) * (x - 1.0f) + sqy + sqz", "rightError")
                    REPL["u%s_a%s_r%s_%s_%s" % (us, ats, rs, rl, ul)] = [(OLD, HEAD + body + TAIL)]
