"""Wave 43, round 2 of fn_80470C54: the flat colour copy (retail loads the four bytes before it
stores them) and the shading factor of each vertex (retail numbers it f7, f4, f7, f7)."""
import os

SCORE = ["fn_80470C54"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("#define FONTFLAT")
_b = _src.index("/* Shows `string` with a bitmap font")
FLAT = _src[_a:_b]
_c = _src.index("#define FONTSHADE")
SHADE = _src[_c:_a]


def macro(name, args, lines):
    out = [("#define %s(%s)" % (name, args)).ljust(51) + BS, "    do {".ljust(51) + BS]
    out += [("        " + l).ljust(51) + BS for l in lines]
    out.append("    } while (0)")
    return "\n".join(out) + "\n"


C = ["red", "green", "blue", "alpha"]
SH = {"r": "red", "g": "green", "b": "blue", "a": "alpha"}


def flat_locals(order_decl, order_store):
    decl = ["RwUInt8 %s = (in).%s;" % (c, SH[c]) for c in order_decl]
    st = ["(out).%s = %s;" % (SH[c], c) for c in order_store]
    return macro("FONTFLAT", "out, in", decl + st)


REPL = {"cur": []}
for od in ["rgba", "gbar", "abgr", "argb"]:
    REPL["flat_" + od] = [(FLAT, flat_locals(od, "rgba") + "\n")]
REPL["flat_copy"] = [(FLAT, macro("FONTFLAT", "out, in", ["RwRGBA c = (in);", "(out).red = c.red;",
                                                         "(out).green = c.green;", "(out).blue = c.blue;",
                                                         "(out).alpha = c.alpha;"]) + "\n")]
REPL["flat_ptr"] = [(FLAT, macro("FONTFLAT", "out, in", ["const RwRGBA *c = &(in);", "(out).red = c->red;",
                                                        "(out).green = c->green;", "(out).blue = c->blue;",
                                                        "(out).alpha = c->alpha;"]) + "\n")]
REPL["flat_memcpy"] = [(FLAT, macro("FONTFLAT", "out, in", ["memcpy(&(out), &(in), sizeof(RwRGBA));"]) + "\n")]
REPL["flat_int"] = [(FLAT, macro("FONTFLAT", "out, in", ["RwInt32 r = (in).red, g = (in).green, b = (in).blue, a = (in).alpha;",
                                                        "(out).red = r;", "(out).green = g;",
                                                        "(out).blue = b;", "(out).alpha = a;"]) + "\n")]
# the shading factor: a local of the macro, or no variable at all
REPL["t_local"] = [(SHADE, SHADE.replace("RwRGBAReal col;", "RwRGBAReal col;" + " " * 8 + BS + "\n        f32 tt = (t);").replace("* (t);", "* tt;"))]
