"""Wave 43, round 3 of fn_80470C54: the shading factor (retail colours it f7, f4, f7, f7 in the four
vertices) and the flat copy's scratch registers (retail: green r6, blue r5, alpha r3)."""
import os

SCORE = ["fn_80470C54"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("#define FONTFLAT")
_b = _src.index("/* Shows `string` with a bitmap font")
FLAT = _src[_a:_b]


def macro(name, args, lines):
    out = [("#define %s(%s)" % (name, args)).ljust(51) + BS, "    do {".ljust(51) + BS]
    out += [("        " + l).ljust(51) + BS for l in lines]
    out.append("    } while (0)")
    return "\n".join(out) + "\n"


SH = {"r": "red", "g": "green", "b": "blue", "a": "alpha"}


def flat(order_decl, order_store):
    decl = ["RwUInt8 c%s = (in).%s;" % (c, SH[c]) for c in order_decl]
    st = ["(out).%s = c%s;" % (SH[c], c) for c in order_store]
    return macro("FONTFLAT", "out, in", decl + st) + "\n"


V = [("pos * recip", 0, 2, 3), ("pos * recip", 1, 0, 1), ("(pos + g->width) * recip", 2, 2, 3),
     ("(pos + g->width) * recip", 3, 0, 1)]


def call(i):
    t, v, b, d = V[i]
    return ("                    t = %s;\n                    FONTSHADE(vert[%d].color, brush->v[%d].color, "
            "brush->v[%d].color, t);\n" % (t, v, b, d))


def call_expr(i, expr=None):
    t, v, b, d = V[i]
    return ("                    FONTSHADE(vert[%d].color, brush->v[%d].color, brush->v[%d].color, %s);\n"
            % (v, b, d, expr or t))


def call_local(i, name):
    t, v, b, d = V[i]
    return ("                    f32 %s = %s;\n\n                    FONTSHADE(vert[%d].color, brush->v[%d].color, "
            "brush->v[%d].color, %s);\n" % (name, t, v, b, d, name))


REPL = {"cur": []}
for so in ["rgba", "abgr", "gbar", "bgar", "argb", "garb"]:
    for do in ["rgba", "abgr"]:
        REPL["flat_%s_%s" % (do, so)] = [(FLAT, flat(do, so))]
REPL["t_expr"] = [(call(i), call_expr(i)) for i in range(4)]
REPL["t_locals"] = [(call(i), call_local(i, "t%d" % i)) for i in range(4)]
REPL["t_local_tt"] = [(call(i), call_local(i, "tt")) for i in range(4)]
REPL["t_expr_rev"] = [(call(i), call_expr(i, ["recip * pos", "recip * pos", "recip * (pos + g->width)",
                                              "recip * (pos + g->width)"][i])) for i in range(4)]
