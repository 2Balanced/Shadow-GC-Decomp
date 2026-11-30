"""Wave 43: fn_80470C54 (the bitmap font's show function), first draft. Retail computes each shaded
vertex colour as four products then four sums (no fmadds), and copies the flat colour byte by byte
with the four loads ahead of the stores."""
SCORE = ["fn_80470C54"]

BS = chr(92)


def macro(name, args, lines):
    """A #define with continuation lines, as the source spells it."""
    head = "#define %s(%s)" % (name, args)
    out = [head.ljust(51) + BS]
    out.append("    do {".ljust(51) + BS)
    for l in lines:
        out.append(("        " + l).ljust(51) + BS)
    out.append("    } while (0)")
    return "\n".join(out) + "\n"


CUR = macro("FONTSHADE", "out, base, d, t", [
    "RwRGBAReal delta;", "RwRGBAReal col;",
    "delta.red = (d).red * (t);", "delta.green = (d).green * (t);",
    "delta.blue = (d).blue * (t);", "delta.alpha = (d).alpha * (t);",
    "col.red = (base).red + delta.red;", "col.green = (base).green + delta.green;",
    "col.blue = (base).blue + delta.blue;", "col.alpha = (base).alpha + delta.alpha;",
    "(out).red = (u8)col.red;", "(out).green = (u8)col.green;",
    "(out).blue = (u8)col.blue;", "(out).alpha = (u8)col.alpha;"])

C = ["red", "green", "blue", "alpha"]


def shade(decl, scale, add, conv):
    return macro("FONTSHADE", "out, base, d, t", decl + scale + add + conv)


SCALE1 = ["col.%s = (d).%s * (t);" % (c, c) for c in C]
ADD_BC = ["col.%s = (base).%s + col.%s;" % (c, c, c) for c in C]
ADD_CB = ["col.%s = col.%s + (base).%s;" % (c, c, c) for c in C]
ADD_PE = ["col.%s += (base).%s;" % (c, c) for c in C]
CONV = ["(out).%s = (u8)col.%s;" % (c, c) for c in C]
CONV_I = ["(out).%s = (u8)(RwInt32)col.%s;" % (c, c) for c in C]
SCALE_TD = ["delta.%s = (t) * (d).%s;" % (c, c) for c in C]
ADD_D = ["col.%s = (base).%s + delta.%s;" % (c, c, c) for c in C]
ADD_DB = ["col.%s = delta.%s + (base).%s;" % (c, c, c) for c in C]
D2 = ["RwRGBAReal delta;", "RwRGBAReal col;"]
D1 = ["RwRGBAReal col;"]
SCALE_D = ["delta.%s = (d).%s * (t);" % (c, c) for c in C]

REPL = {
    "cur": [],
    "one_bc": [(CUR, shade(D1, SCALE1, ADD_BC, CONV))],
    "one_cb": [(CUR, shade(D1, SCALE1, ADD_CB, CONV))],
    "one_pe": [(CUR, shade(D1, SCALE1, ADD_PE, CONV))],
    "two_td": [(CUR, shade(D2, SCALE_TD, ADD_D, CONV))],
    "two_db": [(CUR, shade(D2, SCALE_D, ADD_DB, CONV))],
    "two_int": [(CUR, shade(D2, SCALE_D, ADD_D, CONV_I))],
    "one_bc_int": [(CUR, shade(D1, SCALE1, ADD_BC, CONV_I))],
    # interleaved per component: products and sums per channel
    "chan": [(CUR, macro("FONTSHADE", "out, base, d, t", ["RwRGBAReal delta;", "RwRGBAReal col;"] +
                         sum([["delta.%s = (d).%s * (t);" % (c, c), "col.%s = (base).%s + delta.%s;" % (c, c, c)] for c in C], []) + CONV))],
}
