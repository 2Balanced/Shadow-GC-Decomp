"""Wave 59 (R3): fn_804754F4's chord-test declarations in orders built from the colouring
constraints retail's registers put on our graph (first declared = coloured first): bx, by before
ax/ay/blen, then x0, y0, tolerance, x1 last (build/t/forced.py)."""
import itertools
SCORE = ["fn_804754F4"]
OLD = """        f32 x1;
        f32 bx;
        f32 by;
        f32 blen;
        f32 ax;
        f32 ay;
        f32 dot;
        f32 y0 = p[0].y;
        RwBool flat;
        f32 tolerance = lbl_805E1950.flatDepth;
        f32 y1 = p[1].y;
        f32 x0 = p[0].x;
        x1 = p[1].x;
"""
ASSIGN = """        y0 = p[0].y;
        tolerance = lbl_805E1950.flatDepth;
        y1 = p[1].y;
        x0 = p[0].x;
        x1 = p[1].x;
"""


def decl(order):
    return "".join("        %s %s;\n" % ("RwBool" if v == "flat" else "f32", v) for v in order)


REPL = {}
head_opts = [["bx", "by", "blen", "ax", "ay", "dot"], ["bx", "by", "ax", "ay", "blen", "dot"],
             ["by", "bx", "ax", "ay", "blen", "dot"], ["bx", "by", "ax", "blen", "ay", "dot"],
             ["dot", "bx", "by", "ax", "ay", "blen"], ["bx", "by", "dot", "ax", "ay", "blen"]]
for hi, head in enumerate(head_opts):
    for y1pos in ("first", "mid", "last"):
        tail = ["x0", "y0", "tolerance", "x1"]
        order = list(head)
        if y1pos == "first":
            order = ["y1"] + order + tail
        elif y1pos == "mid":
            order = order + ["y1"] + tail
        else:
            order = order + tail[:3] + ["y1", "x1"]
        order.insert(order.index("x0"), "flat")
        REPL["h%d_y1%s" % (hi, y1pos)] = [(OLD, decl(order) + ASSIGN)]
# x1 needs four neighbours below it (its degree is 35) to be pushed in the first pass; ay and dot
# below it, y1 low (degree 38, coloured first).
for name, order in {
    "k1": ["bx", "by", "ax", "blen", "x0", "y0", "tolerance", "x1", "ay", "dot", "flat", "y1"],
    "k2": ["bx", "by", "ax", "blen", "x0", "y0", "tolerance", "x1", "dot", "ay", "flat", "y1"],
    "k3": ["by", "bx", "ax", "blen", "x0", "y0", "tolerance", "x1", "ay", "dot", "flat", "y1"],
    "k4": ["bx", "by", "ax", "blen", "x0", "y0", "tolerance", "x1", "ay", "dot", "y1", "flat"],
    "k5": ["bx", "by", "ax", "x0", "y0", "tolerance", "x1", "blen", "ay", "dot", "flat", "y1"],
    "k6": ["bx", "by", "ax", "ay", "x0", "y0", "tolerance", "x1", "blen", "dot", "flat", "y1"],
}.items():
    REPL[name] = [(OLD, decl(order) + ASSIGN)]
