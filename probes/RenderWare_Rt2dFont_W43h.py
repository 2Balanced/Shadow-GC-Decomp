"""Wave 43, round 8 of fn_80470C54: the right edge's shading (retail computes the alpha product
second there) with its own component orders."""
import os
import itertools

SCORE = ["fn_80470C54"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("static void FontCopyRGBA")
_c = _src.index("#define FONTSHADE")
SHADE = _src[_c:_a]
CH = {"r": "red", "g": "green", "b": "blue", "a": "alpha"}


def macro(name, scale, add, conv="rgba"):
    lines = ["RwRGBAReal col;"]
    lines += ["col.%s = (d).%s * (t);" % (CH[c], CH[c]) for c in scale]
    lines += ["col.%s = (base).%s + col.%s;" % (CH[c], CH[c], CH[c]) for c in add]
    lines += ["(out).%s = (u8)(RwInt32)col.%s;" % (CH[c], CH[c]) for c in conv]
    out = [("#define %s(out, base, d, t)" % name).ljust(51) + BS, "    do {".ljust(51) + BS]
    out += [("        " + l).ljust(51) + BS for l in lines]
    out.append("    } while (0)")
    return "\n".join(out) + "\n"


def right(scale, add, conv="rgba"):
    pairs = [(SHADE, SHADE + macro("FONTSHADE2", scale, add, conv))]
    for v, b, d in [(2, 2, 3), (3, 0, 1)]:
        old = "FONTSHADE(vert[%d].color, brush->v[%d].color, brush->v[%d].color, t);" % (v, b, d)
        pairs.append((old, old.replace("FONTSHADE(", "FONTSHADE2(")))
    return pairs


def left(scale, add, conv="rgba"):
    pairs = [(SHADE, SHADE + macro("FONTSHADE2", scale, add, conv))]
    old = "FONTSHADE(vert[1].color, brush->v[0].color, brush->v[1].color, t);"
    pairs.append((old, old.replace("FONTSHADE(", "FONTSHADE2(")))
    return pairs


REPL = {"cur": []}
for s in ["ragb", "rgab", "argb", "agbr", "abgr", "rabg"]:
    REPL["R_s_" + s] = right(s, "rgba")
    REPL["R_sa_" + s] = right(s, s)
for s in ["ragb", "rgab", "abgr", "agbr"]:
    REPL["L1_s_" + s] = left(s, "rgba")
    REPL["L1_sa_" + s] = left(s, s)
